"""Check parallel TeX, compiled references, PDF metadata and external links."""

import argparse
import os
import re
import subprocess
from collections import Counter
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
LANGUAGES = ("en", "zh")
DOCUMENTS = ("paper", "significance")
DISPLAY = r"\\begin\{equation\*?\}.*?\\end\{equation\*?\}"
INLINE = r"(?<!\\)\$(.*?)(?<!\\)\$"
LABEL = r"\\label\{([^{}]+)\}"
REF = r"\\(?:eqref|ref)\{([^{}]+)\}"
CITE = r"\\cite(?:\[[^\]]+\])?\{([^{}]+)\}"
ITEM = r"\\bibitem\{([^{}]+)\}"
INPUT = r"\\input\{([^{}]+)\}"
HOSTS = {"arxiv.org", "doi.org", "www.mat.univie.ac.at"}
BAD_LOG = re.compile(
    r"(^!|LaTeX Error|Package \S+ Error|Warning:|Overfull |Underfull |"
    r"Missing character|Undefined control sequence|multiply defined|"
    r"Rerun to get|computation overflow)", re.MULTILINE | re.IGNORECASE
)
LOCAL = re.compile(r"(?:/(?:Users|home|private|tmp)/[^/\s]+/|file:/{2,3}|[A-Z]:\\Users\\|mailto:)", re.I)


def require(condition, context):
    if not condition:
        raise ValueError(context)


def read(relative):
    return (ROOT / relative).read_text(encoding="utf-8")


def matches(pattern, text):
    return re.findall(pattern, text, re.DOTALL)


def compare(a, b, context):
    if a != b:
        if isinstance(a, Counter):
            raise ValueError(f"{context} differs. English only {a-b}, Chinese only {b-a}")
        raise ValueError(f"{context} differs. English {a}, Chinese {b}")


def tex_check():
    sources = [ROOT / x for x in ("en", "zh")]
    file_sets = [{p.name for p in root.glob("*.tex")} for root in sources]
    compare(*file_sets, "chapter list")
    includes = set()
    for document in DOCUMENTS:
        inputs = []
        for lang in LANGUAGES:
            entries = matches(INPUT, read(f"{document}-{lang}.tex"))
            inputs.append([part.removeprefix(lang + "/") for part in entries])
            includes.update(part.split("/")[-1] + ".tex" for part in entries if "/" in part)
        compare(*inputs, f"{document} order")
    require(file_sets[0] == includes, "Found a missing or unused chapter")
    labels, refs, citations = [], [], []
    display_count = inline_count = 0
    for name in sorted(file_sets[0]):
        pair = [read(f"{lang}/{name}") for lang in LANGUAGES]
        for source in pair:
            require(not LOCAL.search(source), f"Non-portable link or path in {name}")
        for pattern in (DISPLAY, LABEL, r"\\begin\{([^{}]+)\}"):
            compare(*(matches(pattern, x) for x in pair), f"{name} {pattern}")
        for pattern in (INLINE, REF, CITE, r"\\href\{([^{}]+)\}"):
            compare(*(Counter(matches(pattern, x)) for x in pair), f"{name} {pattern}")
        source = pair[0]
        labels.extend(matches(LABEL, source))
        refs.extend(matches(REF, source))
        citations.extend(matches(CITE, source))
        display_count += len(matches(DISPLAY, source))
        inline_count += len(matches(INLINE, source))
    bib = read("reference.tex")
    keys = matches(ITEM, bib)
    require(len(labels) == len(set(labels)), "Duplicate label")
    require(set(refs) <= set(labels), f"Unknown label {set(refs)-set(labels)}")
    require(len(keys) == len(set(keys)), "Duplicate bibliography key")
    require(set(citations) == set(keys), f"Citation mismatch {set(citations)^set(keys)}")
    for p in ROOT.glob("*.tex"):
        require(not LOCAL.search(p.read_text()), f"Non-portable link or path in {p.name}")
    print(f"Parallel sources agree on {len(includes)} parts, {display_count} displays, "
          f"{inline_count} inline expressions, {len(labels)} labels and {len(keys)} references.")
    return set(labels), {key: str(i) for i, key in enumerate(keys, 1)}


def run(*command):
    return subprocess.run(
        command, check=True, capture_output=True, text=True, encoding="utf-8",
        env={**os.environ, "LC_ALL": "C", "TZ": "UTC"},
    ).stdout


def verify_pdf(stem, document, lang):
    pdf = ROOT / "output" / "pdf" / f"{stem}.pdf"
    require(pdf.is_file() and not pdf.is_symlink(), f"Missing local PDF {stem}")
    info = run("pdfinfo", str(pdf))
    meta = run("pdfinfo", "-meta", str(pdf))
    fields = dict(re.findall(r"^([^:\n]+):[ \t]*(.*)$", info, re.M))
    main = read(stem + ".tex")
    for key in ("Title", "Subject"):
        expected = matches(r"\\newcommand\{\\PDF" + key + r"\}\{([^{}]+)\}", main)
        require(len(expected) == 1 and fields.get(key) == expected[0], f"{stem} {key} mismatch")
    require(not fields.get("Author", "").strip(), f"PDF author field set in {stem}")
    require(fields.get("Creator") == "XeLaTeX", f"Unexpected PDF creator in {stem}")
    require(not meta.strip(), f"Unexpected metadata stream in {stem}")
    require(fields.get("JavaScript") == "no", f"Unexpected PDF script in {stem}")
    require(fields.get("Encrypted") == "no", f"Encrypted PDF {stem}")
    fonts = run("pdffonts", str(pdf)).splitlines()[2:]
    require(fonts and all(line.split()[-5] == "yes" for line in fonts), f"Unembedded font in {stem}")
    text = run("pdftotext", str(pdf), "-")
    require("\ufffd" not in text and not LOCAL.search(info + text), f"PDF text or path issue in {stem}")
    require("0.04234" in text and "0.11137" in text if document == "significance"
            else "0.04233682" in text and "0.11136595" in text, f"Scalar numbers missing in {stem}")
    if document == "paper":
        expected = ("Conditional endpoint inequality", "Scalar spectral identity") if lang == "en" else (
            "条件端点不等式", "标量谱恒等式")
        compact = re.sub(r"\s+", "", text)
        for term in expected:
            require(re.sub(r"\s+", "", term) in compact, f"{stem} could not extract {term}")
    source = read("reference.tex") if document == "paper" else read(lang + "/significance.tex")
    links = set(matches(r"\\href\{([^{}]+)\}", source))
    links.update("https://arxiv.org/abs/" + key for key in matches(r"\\Arxiv\{([^{}]+)\}", source))
    for link in links:
        parts = urlparse(link)
        require(parts.scheme == "https" and parts.netloc in HOSTS, f"Review URL {link}")
    got = {line.split()[-1] for line in run("pdfinfo", "-url", str(pdf)).splitlines()[1:] if line.strip()}
    require(got == links, f"{stem} unexpected or missing URLs {got ^ links}")
    print(f"{stem} passed, {fields['Pages']} page(s), {len(links)} distinct external links.")


def verify_run(stem, labels, citations):
    log = read(f".aux/{stem}.log")
    failures = [line for line in log.splitlines() if BAD_LOG.search(line)]
    require(not failures, f"{stem} log issue {failures}")
    require("Output written on" in log, f"No complete TeX run for {stem}")
    built = ROOT / ".aux" / f"{stem}.pdf"
    delivered = ROOT / "output" / "pdf" / f"{stem}.pdf"
    require(built.read_bytes() == delivered.read_bytes(), f"{stem} output differs from build")
    if stem.startswith("paper"):
        aux = read(f".aux/{stem}.aux")
        numbering = dict(re.findall(r"^\\newlabel\{([^}]+)\}\{\{([^}]+)\}", aux, re.M))
        bib = dict(re.findall(r"^\\bibcite\{([^}]+)\}\{([^}]+)\}", aux, re.M))
        require(labels <= set(numbering), f"{stem} missing label in auxiliary file")
        require(bib == citations, f"{stem} changed citation numbering")
        return {key: numbering[key] for key in labels}
    return {}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--logs", action="store_true", help="also compare the local build and logs")
    parser.add_argument("--source-only", action="store_true", help="check the TeX sources alone")
    options = parser.parse_args()
    labels, citations = tex_check()
    if options.source_only:
        return
    for document in DOCUMENTS:
        numbering = []
        for lang in LANGUAGES:
            stem = document + "-" + lang
            verify_pdf(stem, document, lang)
            if options.logs:
                numbering.append(verify_run(stem, labels, citations))
        if options.logs:
            compare(*numbering, document + " numbering")
    if options.logs:
        print("The final logs are clean and cross-reference numbers agree.")


if __name__ == "__main__":
    main()
