# Attribution and permission · 归属与许可

## Review copy · 审阅稿

This directory is prepared for private, anonymous scholarly review. It includes both versions of the article and significance note, their typesetting sources, numerical examples, and a source map. No public distribution licence is granted here. Authorship, a public licence and any release of source material from the underlying research remain separate decisions for the rights holder.

本材料供匿名学术审阅。包含双语论文、双语重要性说明、排版源码、数值检验及证明对应表。本说明未指定公开分发许可。署名、公开许可、底稿或相关源码的对外发布另由权利人决定。

The starting mathematical manuscript and the scope of the reformulation are identified in [the proof map](mapping.md). Problem 101 is identified by title and version. Its hypotheses have been restated in the articles. No private source repository, external manuscript, author TeX source, Lean module, certificate, font program or TeX package is bundled as a separate dependency. Published work is attributed in [the bibliography](reference.tex) and the [literature comparison](comparison.md). Citing external work does not grant rights to redistribute it.

原有数学稿、问题版本与改写范围见[证明对应表](mapping.md)。文中自行陈述假设并保留原问题归属。材料未附上游题面原件、外部论文原文、他人 TeX 源文件、Lean 模块或证书。外部来源的再分发仍须遵守各自许可。

## Typesetting · 排版

Only font subsets embedded by the typesetter accompany the documents. Font programs are installed separately with the TeX distribution.

* [STIX Two](https://ctan.org/pkg/stix2-otf) and [Libertinus](https://ctan.org/pkg/libertinus-fonts) use the SIL Open Font License. See the [OFL guidance on documents](https://openfontlicense.org/ofl-faq/).
* [Fandol](https://ctan.org/pkg/fandol) is distributed under GPL version 3 with the font exception for document embedding.
* [Latin Modern](https://ctan.org/pkg/lm) uses the GUST Font License.
* The optional theorem package is used only if installed. The fallback uses `amsthm`. The numerical check calls [mpmath](https://mpmath.org/) 1.3.0 as an external BSD-licensed dependency. Its code is not copied into this directory.

PDF 仅含排版时嵌入的字体子集，不单独附送字体文件或本机宏包。标准 TeX 环境可使用 `amsthm` 分支编译。数值脚本只调用外部依赖。核对材料无需私有仓权限。
