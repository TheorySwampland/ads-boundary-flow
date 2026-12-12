#!/bin/sh
# Build each PDF independently. Only the finished PDF is copied to output/pdf.
set -eu
cd "$(dirname "$0")"
export TZ=UTC SOURCE_DATE_EPOCH=1797033600 FORCE_SOURCE_DATE=1
mkdir -p .aux output/pdf

compile_document() {
    if [ -n "${TEX_LOCK:-}" ]; then
        lockf -k "$TEX_LOCK" nice -n 12 latexmk "$@"
    else
        latexmk "$@"
    fi
}

if [ "$#" -eq 0 ]; then
    set -- paper-en paper-zh significance-en significance-zh
fi
for document in "$@"; do
    case "$document" in
        paper-en|paper-zh|significance-en|significance-zh) ;;
        *) printf '%s\n' "Unknown document $document" >&2; exit 2 ;;
    esac
    compile_document -xelatex -outdir=.aux -interaction=nonstopmode -halt-on-error \
        -file-line-error "$document.tex"
    test -s ".aux/$document.pdf"
    cp ".aux/$document.pdf" "output/pdf/$document.pdf"
done
