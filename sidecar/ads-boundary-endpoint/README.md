# 四维 AdS 边界自由能端点不等式的判据

*An endpoint criterion for the boundary free energy inequality in AdS4*

| Document · 文稿 | 中文 | English |
| --- | --- | --- |
| Article · 论文 | [PDF，18 页](output/pdf/paper-zh.pdf) · [TeX](paper-zh.tex) | [PDF, 20 pages](output/pdf/paper-en.pdf) · [TeX](paper-en.tex) |
| Significance · 重要性说明 | [PDF，1 页](output/pdf/significance-zh.pdf) · [TeX](significance-zh.tex) | [PDF, 1 page](output/pdf/significance-en.pdf) · [TeX](significance-en.tex) |

## Result · 结论

**条件端点定理。** 体理论与半径固定，取紫外到红外的边界流。原有输入是零锥相对熵普适项的端点差 $\mathcal Q\le0$。在同一切割实现这一输入并满足文中列明的角向缝合、生成元响应、截断面估计和单侧矩条件时，定理 6.2 给出

$$
\Delta F =
\operatorname{FP}_{\epsilon\downarrow0}
\operatorname{Ren}_{a\downarrow0}
\left[-\log\left|\frac{Z_{\mathrm{UV}}(a,\epsilon)}{Z_{\mathrm{IR}}(a,\epsilon)}\right|\right]
\ \ge -\mathcal Q\ge 0 .
$$

双侧检验成立时两种降幅相等。一般区域态的红外极限与完整响应尚未由原题的光滑球面条件推出。本文没有独立证明熵不可逆性，也不主张沿流球面函数单调。

**Conditional endpoint theorem.** Theorem 6.2 uses the entropic ordering and the additional regional hypotheses stated above. The two-sided moment test yields equality of the drops. The unrestricted comparison for the entire problem class remains unproved here. The scalar determinant ordering is prior work. The spectral identity in Theorem 7.1 uses a precisely specified trace on the complete wedge.

* [证明对应与形式化状态 · Proof map and verification status](mapping.md). No Lean compilation or Comparator acceptance is claimed.
* [文献与版本核对 · Literature and version comparison](comparison.md). The question is restated in §1. Access to the original problem repository is unnecessary.
* [归属与许可 · Attribution and permission](NOTICE.md). This copy is for anonymous review.
* [交付文件校验值 · File checksums](SHA256SUMS). Check these before rebuilding.

## Reading guide · 阅读入口

| Location | Question |
| --- | --- |
| [§2 中文](zh/cut.tex) · [English](en/cut.tex), (2.6) | 为什么同一切割下还剩两个差额？ Which two differences remain after the trace identity? |
| [§3 中文](zh/energy.tex) · [English](en/energy.tex), (3.3) | 为何不要求应力按幂律收敛？ Why is an endpoint limit enough for the bulk integral? |
| [§4 中文](zh/wall.tex) · [English](en/wall.tex), (4.5) | 外表面上可能留下什么常数？ Which finite surface term could remain? |
| [§5 中文](zh/improvement.tex) · [English](en/improvement.tex), (5.3)–(5.5) | 曲率改进项如何分配到视界与外表面？ How does the improvement enter the two surfaces? |
| [§6 中文](zh/criterion.tex) · [English](en/criterion.tex), (6.2)–(6.4) | 单侧条件能推出什么？ What does the one-sided test prove? |
| [§7 中文](zh/scalar.tex) · [English](en/scalar.tex), (7.4)–(7.5), [附录](zh/spectrum.tex) · [Appendix](en/spectrum.tex) | 为什么热谱熵差不等于自由能降幅的负值？ Which energy term accounts for the difference? |

## Reproduction · 独立复现

Run from this directory. No parent repository, Git history or network connection is required for typesetting once dependencies are installed. Use a separate copy for rebuilding if the delivered PDF hashes must be preserved.

在本目录执行。先核交付校验值。不同排版环境可能生成不同的 PDF 字节或页数，宜在独立副本中复编。共享的 [排版定义](style.tex) 与 [文献表](reference.tex) 已包含在内，无须运行书目处理器。

```sh
shasum -a 256 -c SHA256SUMS
uv run --no-project python -B script/check.py
./build.sh
uv run --no-project python -B script/check.py --logs
```

* The four main files specify XeLaTeX. The [build entry](build.sh) runs `latexmk` for each document separately. To build one, use `./build.sh <document>` with `paper-zh`, `paper-en`, `significance-zh` or `significance-en`. Temporary products are written to `.aux/`. The final files go to `output/pdf/`.
* The review copies used TeX Live 2025 and latexmk 4.87, with STIX Two Text and Math, Libertinus Sans, Latin Modern Mono, Fandol and `xeCJK`. The layout uses the installed theorem package when available and otherwise uses standard `amsthm`. The optional package is unnecessary for a clean build.
* A separate clean copy was rebuilt with an empty user TeX tree and `latexmk -norc` using the standard theorem branch. All four files passed the same checks. The English and Chinese articles have 70 matching labels, 18 shared references and the same theorem numbers across both builds.
* [The check](script/check.py) uses Python 3.10 or later and Poppler’s `pdfinfo`, `pdffonts` and `pdftotext`. Replace `uv run --no-project python -B` by `python3 -B` on an installation without `uv`. The `--source-only` option needs no PDF tools.
* 在空用户 TeX 树、无个人配置的独立副本中，四个入口均已复编通过。检查程序按节对照陈列公式及次序、行内公式及重数、定理环境、标签、引用和文献键。`--logs` 另核本次编译日志、实际编号及交付 PDF 与本次产物的一致性。程序也检查 PDF 标题、作者栏、嵌入字体与外链。它不能代替对证明和翻译的审阅。

The optional [numerical example](script/example.py) uses `mpmath` 1.3.0, specified in its inline package metadata. The first run may fetch that package. With the dependency installed it can also be run with `python3 -B script/example.py`.

```sh
uv run script/example.py
```

五个质量参数处分别核对预解式迹、横向谱卷积和热积分，并另验径向投影及扇区权重。取 $L=1$ 作数值检验。所有数值均为辅助检验，解析论证见正文和附录。

For $\nu=3/4$, the expected alternate-minus-standard values are approximately $0.04233681795421$ for free energy, $-0.11136595340906$ for spectral entropy and $-0.06902913545485$ for energy. They obey $S=E-F$. The numerical tolerance is $10^{-25}\max(1,|x|,|y|)$ per comparison with 42 decimal digits of working precision.
