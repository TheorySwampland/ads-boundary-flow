# Claim and evidence · 结论与依据

## Reading the result · 结论口径

The question is problem 101, *Massive-bulk AdS4 boundary F inequality*, in the Theoretical Physics Research Atlas, version `a722fedb9ed234a86b93970e30ffcc32a6a0c9f5`.
The problem text has Git object `c83c4a2ecebad06f41585bdcbd2441d2674b187d`.
Its substantive wording is unchanged from version `c239c9dc470205da00724fa3d3b5600855714993`. The article restates the hypotheses. No access to that repository is needed.

**Theorem 6.2 is conditional.** It uses the entropic ordering $\mathcal Q\le0$. It also specifies the regional realization of this input, open angular sewing, the response of the generators, control of the regulator surfaces and a test with moments of order $1+t$. The local calculations establish the energy equality under those response conditions. The moment bound has to be established for the full cut states. The smooth endpoint data alone have not supplied it. The scalar identity is an independent calculation for a specified thermal trace. No counterexample to the general problem is claimed.

**定理 6.2 是条件端点不等式。** 原题接受的熵端点排序为 $\mathcal Q\le0$。将它用于本文的区域构造，还需共同的开角缝合、完整的生成元响应、调节面的控制及 $1+t$ 阶迹矩检验。局域计算在所列响应条件下证得能量匹配。完整切割态须另验矩的估计，尚未由光滑端点条件一概推出。标量谱恒等式独立计算了指定的热迹。没有据此否定或证明全类猜想。

**Sign check.** In the article, $[X]=X_{\mathrm{IR}}-X_{\mathrm{UV}}$, while $\Delta F=-[F]$. With $\mathcal{D}X=2X(R)-X(2R)$, the finite-cut identity is

$
\Delta F+\mathcal{D}D=k_R+b_R'(0).
$

The left side has ordered limit $\Delta F+\mathcal{Q}$. A finite surface discrepancy enters $k_R$ with the null charge first. A deficit of the regional entropy change relative to the angular change enters $b_R'(0)$ positively. Under the energy conditions, $k_R$ tends to zero. Then $b_R'(0)$ has an ordered limit, and only a nonnegative lower bound on this limit is needed for the stated inequality. In the absence of separate limits, only the combined identity is used.

**符号核对。** 方括号表示红外减紫外，自由能降幅取反。先比较同一紫外模生成元的两个期望，再扣去两端角向能量之差，所得是 $k_R$。熵项的方向恰好相反，角向熵差减去两半径抽取的区域熵差等于 $b_R'(0)$。定理的局域条件使前者趋零，矩条件只需使后者的极限非负。若各项不能分别取极限，则只能使用组合恒等式。

## Provenance · 版本

The mathematical starting point is the manuscript *Boundary free energy inequality* and its supporting derivations, revision `b38f4039355b664e14c8ad4c2687880e6c3a895c`. The source tree for that unit has Git object `67897973d18beec086c0d6d25a1e4a50f310ff96`. The following identifiers are for provenance. None is a build dependency.

| Evidence | Fixed identifier | Use |
| --- | --- | --- |
| Original proof, `output/proof.md` | SHA-256 `770366d0c22141b7634e7691a3642efc9173fae92739ae3496084065b75614a1` | Equations (1)–(5) and their qualification below |
| Supporting report, `output/report.md` | SHA-256 `c1fa45dcecf78b9fa2557534ee9dbf8be0aae498c96af4bf02afc34749e374c4` | Scalar comparison and scope |
| Foundation assessment, 12 December 2026 | SHA-256 `24d0f9db169005645e78a07eec2cde3f7695b3dcfab7c4ed291f39093f1e3bee` | Regulated average, finite-matrix overlap and missing definition of the general relative functional |
| Scope record, 12 December 2026 | SHA-256 `165b10f29063a245cea815ab9008219ce53b890d111db1dc9ff9141157925da2` | Partial. The free scalar family and the equal-mass positive semidefinite quadratic reduction have known endpoint signs. The general comparison is not established here. |
| Angular interval check, working note | SHA-256 `406698a2fe98cc00387146ae060a926bfe64794482d6f278c96bdbb9edfdc4ca` | The elementary semigroup derivative in the remark in §4.2 follows directly there from fixed-cut sewing. No conjectural identification of a general source response is imported. |
| Formal statement inventory | `7ef5dba19eafb45ca622c236980032d7e76ab6a7`, problem 0101, tree `5c40ed48012cb90775e59530f7120b5d4c24b9aa` | Status and retirement of the scalar integral exercise |

原稿记录了肯定的物理论证。更新后的范围记录只确认自由标量正双迹流和等质量多标量半正定二次耦合的端点符号。原稿式 (1) 的熵贡献与式 (3) 的角向熵用同一个记号。若未证明两者在同一调节与区域极限下相符，就不能进行末段代换。本稿用式 (2.6) 分开保留能量差和熵差。固定来源中的文件名及行号只为追溯，完整证明均在本目录内。

## Proof map · 证明对应

The two editions share the following numbering. Source locations in the third column are within the fixed mathematical manuscript above. Additional arguments are proved in the articles. The exact scalar determinant and the sign of its double-trace flow are prior work.

| Claim | Article | Basis and scope |
| --- | --- | --- |
| Prescribed sign, endpoint class and order of limits | [§1 English](en/endpoint.tex) · [中文](zh/endpoint.tex), (1.2)–(1.6) | Fixed proposition, original proof 5–25, Casini–Salazar Landea–Torroba §§5.3 and 7. Uses relative entropy with one UV generator. The sign convention is explicit. |
| Counterterm cancellation and two-radius extraction | Lemmas 1.1 and 1.2 | The counterterm audit and `work/entropic-uv.md` 38–65. The positive average (1.7) avoids differentiating an uncontrolled remainder. |
| Common cut and fixed sector weights | [§2 English](en/cut.tex) · [中文](zh/cut.tex), (2.1)–(2.4) | Original proof 27–56 and 106–127, `work/endpoint-charge-theorem.md` 27–49 and 103–153. The Gibbs and block identities apply before limits. The classical relative entropy remains. |
| Exact discrepancy | Theorem 2.2, (2.5)–(2.6) | Separates the energy and moment terms. Their sum measures the error in identifying the two endpoint drops. The centrally adjusted log moment preserves the trace convention even when sector probabilities vary. |
| Bulk charge and horizon | [§3 English](en/energy.tex) · [中文](zh/energy.tex), Lemmas 3.1 and 3.2 | Original proof 58–92, `work/entropic-bridge.md` 43–172, `work/entropic-uv.md` 66–109 and `work/infrared-locality.md` 9–75. No power-law rate is used. The local horizon expansion is specified. |
| Outer surface, motion and finite layers | [§4 English](en/wall.tex) · [中文](zh/wall.tex), Statements 4.1 and 4.2 | `work/canonical-boundary-charge.md` 101–195 and original proof 84–104. The finite-wall identities and residual (4.5) keep the endpoint stress profile and the projected tangential flux explicit. Periodic variations alone miss an additive constant. The boundary-layer profile illustrates a failure of pointwise convergence to control an integral. No such QFT is postulated. |
| Action with curvature completion | [§5 English](en/improvement.tex) · [中文](zh/improvement.tex), Statement 5.1 | `work/scalar-boundary-charge.md` 5–250. The Legendre transform includes the outer completion, an inner horizon charge and possible circle response. The quantum Ward prescription remains a condition. |
| Regional limit and sign | [§6 English](en/criterion.tex) · [中文](zh/criterion.tex), Lemma 6.1 and Theorem 6.2 | The remaining issue in `work/infrared-locality.md` 112–130 and `work/endpoint-matching.md` 60–71. The one-sided condition (6.2) is a sufficient test on log moments and their second derivatives. It uses no assumed equality between the entropic charge and the partition function. |
| Topological factor | §6.3, (6.5) | `work/global-sector-matching.md` 16–136. Transparent gluing and a finite electric cut illustrate the constant. Neither the integer replicas alone nor an unrelated regional algebra determine the entropy limit. |
| Free scalar | [§7 English](en/scalar.tex) · [中文](zh/scalar.tex), (7.1)–(7.5) | `work/gaussian-route.md` 9–59, 106–121 and `work/scalar-entropy-diagnostic.md` 236–290. Equation (7.1) uses the published determinant. The propagator and horizon computation fixes the separate energy correction. Equation (7.5) is the direct orthogonal reduction for identical independent scalars with a positive semidefinite quadratic perturbation. |
| Spectral evaluation | [Appendix A English](en/spectrum.tex) · [中文](zh/spectrum.tex), Lemmas A.1–A.3 | `work/scalar-entropy-diagnostic.md` 25–214. The appendix supplies the positive resolvent and heat-kernel argument, controls the correlated cutoff by integrability, and evaluates the Fourier finite part by recurrence. The spatial trace is localized on the full wedge. A domain-changing wall would require another comparison. |

**关键分界。** 引理 3.1 的精确体积分和引理 3.2 的局域视界极限不涉及一般非局域熵。命题 4.1、4.2 只覆盖所写的源响应，命题 5.1 在具体作用量中核对改进项。定理 2.2 保留误差项，定理 6.2 由单侧矩估计推出符号，双侧估计才推出完整相等。定理 7.1 的谱处方与改变定义域的有限墙须区分。附录给出独立解析求值。

## Formal verification · 形式化状态

| Level | Record for this article |
| --- | --- |
| Mathematical derivation · 纸面推导 | The equations and conditional theorem are proved in the two articles. The generic-AdS entropic ordering is a physical input. |
| Lean source · 形式化源码 | No formalization of this article or the general regulated comparison is supplied. The general problem is recorded as `Blocked` in the fixed statement inventory. |
| Compiled · 已编译 | No Lean build is claimed for any result of this article. A retired scalar integral challenge presupposed the published determinant and did not specify two sewn endpoint amplitudes. It is not used as verification. |
| Comparator acceptance · 原声明验收 | No accepted Comparator result is claimed for problem 101, the conditional theorem, or the scalar spectral identity. No Lean build or kernel replay was performed. |

The following public results were inspected at source level only. They give comparisons for finite matrices.

* [PaperLib, Gibbs](https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/PaperLib/InformationTheory/QuantumEntropy/Gibbs.lean#L790-L797) gives the finite Gibbs identity corresponding to (2.2) at unit temperature parameter. [Tau Ceti, Gibbs](https://github.com/TauCetiProject/TauCeti/blob/e0c9948c9a026d0ec4127fb1b9869c43aac2c83c/TauCeti/Analysis/Matrix/Entropy/Gibbs.lean#L97-L105) gives the sign convention with $H=-K$.
* [PaperLib, block entropy](https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/PaperLib/InformationTheory/QuantumEntropy/BlockDiagonal.lean#L284-L292) and [tensoring with a maximally mixed state](https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/PaperLib/InformationTheory/QuantumEntropy/DataProcessing.lean#L380-L390) are related to finite components of Lemma 2.1. They do not furnish the common continuum regional algebra, source responses or ordered limits required in §6.

以上仅对照公开源码。外部矩阵引理和已撤下的标量积分题均不计作本文已编译或获验收的结果。没有为本文运行 Lean、Comparator 或内核重放。
