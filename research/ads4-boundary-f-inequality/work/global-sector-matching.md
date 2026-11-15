# Global sector matching

Status: a topological replica-matching statement is established under explicit transparent-cut sewing assumptions. A finite-gauge example identifies the additional limit/algebra issue needed for the general entropic proof. No counterexample to the fixed proposition has been found. Recorded 2026-11-15.

## Target and distinction

The [fixed proposition](../input/101-ads4-boundary-f-inequality.md) retains all topological factors and inherits endpoint measure, vacuum, global-sector, and sewing conventions from the ultraviolet system. A unique \(S^2\) vacuum does not force \(Z(S^3)=1\). It also does not by itself specify the algebra assigned to a disk or the edge degrees of freedom introduced when that disk is cut out.

This note distinguishes two statements:

* The sphere normalization of a topological sector reappears in the universal replica factor when the same transparent sewing is used.
* The relative-entropy construction for an arbitrary massive AdS boundary flow uses that same sewing, observable algebra, and order of limits.

The first has a direct topological derivation. The second still needs an argument for the full admissible class.

## Transparent replica sewing

Suppose an endpoint contains a unitary three-dimensional topological sector with inherited sphere amplitude

\[
q_B=Z_{\mathrm{top},B}(S^3)\ne0.
\]

Assume its disk replica construction glues the cut copies by the identity interface, sums the inherited sectors, fills the entangling collar with the same transparent cap, and inserts no additional line or surface defect. The \(n\)-fold cyclic cover of \(S^3\) branched over the unknotted entangling circle is again \(S^3\). Topological invariance therefore gives

\[
Z_{\mathrm{top},B}(S^3_n)=q_B.
\]

Normalizing each density matrix divides by the original norm \(q_B\). Thus the universal topological factor in the replica moment is

\[
\mathcal R_{n,B}^{\mathrm{top}}
=\frac{Z_{\mathrm{top},B}(S^3_n)}{Z_{\mathrm{top},B}(S^3)^n}
=q_B^{1-n}.
\]

Taking the real logarithm, with any framing phase discarded consistently with the target observable,

\[
S_{\mathrm{top},B}
=-\left.\partial_n\log|\mathcal R_{n,B}^{\mathrm{top}}|\right|_{n=1}
=\log|q_B|
=-F_{\mathrm{top},B}.
\]

The functional form follows from the elementary gluing factor, rather than an arbitrary interpolation of integer replica values. A UV-regulated implementation is still needed to identify this universal factor with the corresponding contribution to a positive density-matrix entropy.

Consequently, for two endpoints treated with this same construction,

\[
S_{\mathrm{top},\mathrm{IR}}-S_{\mathrm{top},\mathrm{UV}}
=F_{\mathrm{top},\mathrm{UV}}-F_{\mathrm{top},\mathrm{IR}}.
\]

This establishes matching, not a sign inequality: topology alone does not establish which pairs are connected by an admissible relevant boundary flow.

The standard Chern–Simons surgery computation implements this argument explicitly; see [Dong–Fradkin–Leigh–Nowling, §2.2, equations 24–26](https://arxiv.org/html/0802.3231). Its disk constant is \(-\log\mathcal D\), with sphere amplitude \(1/\mathcal D\), where \(\mathcal D\) is the total quantum dimension.

## Relative topological boundary

The argument also has a version that does not require the boundary sector to exist as an autonomous three-dimensional theory. Suppose a fixed topological four-dimensional bulk and its topological boundary condition \(B\) define a joint amplitude

\[
q_B=Z_{\mathrm{joint}}(B^4;B).
\]

The replica branch locus is the standard properly embedded disk whose boundary is the entangling unknot. Its cyclic branched cover is again a four-ball. An explicit local model is

\[
\pi_n:(w,z)\longmapsto(w^n,z),\qquad
X_n=\{(w,z)\in\mathbb C^2:|w|^{2n}+|z|^2\le1\}.
\]

The domain \(X_n\) is a smooth star-shaped four-ball; the branch disk is \(w=0\), and the boundary branch locus is an unknot. Thus the covered manifold together with its physical boundary condition is the same topological pair. The ball and sphere have unique spin structures, so fixed spin data do not create an extra choice in this example. Possible framing phases do not change the real logarithm.

With transparent inherited sewing, the joint amplitude again gives \(\mathcal R_n^{\mathrm{top}}=q_B^{1-n}\). A fixed bulk normalization, including a topological Euler contribution, shifts both endpoint values in the same way and cancels from their difference.

This statement applies to a joint topological sector, or to a topological factor that separates from the dynamical sector at an endpoint. It does not assert factorization of every interacting bulk–boundary theory into such pieces. If topological lines and dynamical fields remain inseparably coupled, the full replica functional must be treated before any proposed factorization.

## Finite gauge example

For untwisted finite-group gauge theory on a connected closed three-manifold,

\[
Z_G(M)=\frac{|\operatorname{Hom}(\pi_1M,G)|}{|G|}.
\]

The denominator is the automorphism weight of the gauge-field groupoid. In particular,

\[
Z_G(S^3)=|G|^{-1},\qquad
Z_G(S^2\times S^1)=1.
\]

The second equality is \(\operatorname{Tr}_{\mathcal H(S^2)}1\), so the sphere vacuum is unique, whereas \(F_G(S^3)=\log|G|\). These normalization and sewing identities are given in [Dijkgraaf–Witten, §6.2, equations 6.8–6.13](https://www.ias.edu/sites/default/files/sns/%5B126%5DCommMathPhys129-1990.pdf).

For an untwisted \(\mathbb Z_N\) lattice realization, let a disk cut meet \(L\) boundary variables. In the electric-cut construction, the boundary fluxes obey one constraint,

\[
q_i\in\mathbb Z_N,\qquad \sum_{i=1}^Lq_i=0.
\]

There are \(N^{L-1}\) allowed configurations. The flat gauge vacuum gives a uniform Schmidt spectrum on these configurations, so

\[
\operatorname{Tr}\rho_A^n
=N^{(L-1)(1-n)}
=\underbrace{N^{-L(n-1)}}_{\text{edge factor}}
\underbrace{N^{n-1}}_{\text{topological factor}},
\]

and

\[
S_A=L\log N-\log N.
\]

The topological factor is exactly \(Z_G(S^3)^{1-n}\). For \(n>1\), this factor alone is greater than one, so it cannot be the trace of a power of a normalized positive density matrix. This simple positivity check explains why the strict topological theory cannot replace the UV-regulated regional construction: its omitted edge factor is essential even though the constant remaining after that factor is removed is universal.

## Algebra obstruction

For the same topological \(\mathbb Z_2\) lattice state, a different choice of regional observable algebra can remove the entropy carried by electric-flux sectors. [Casini–Huerta–Rosabal, §5.2, equations 60–65](https://arxiv.org/html/1312.1183) find

\[
S_{\mathrm{electric}}=(L-1)\log2,
\qquad
S_{\mathrm{magnetic}}=S_{\mathrm{trivial\ center}}=0.
\]

Their topological subtraction consequently differs between those choices. The global state and closed-manifold normalization have not changed; the observable algebra associated with the region has changed. Their continuum discussion distinguishes this strict lattice topological example from an inherited continuum UV completion. The broader algebra-to-replica-cut correspondence is developed in [Lin–Radičević, sections 6 and 8](https://arxiv.org/abs/1808.05939).

This is not an admissible negative-\(\Delta F\) trajectory. It identifies an obstruction to an inference: knowing the endpoint local correlators, its unique sphere vacuum, and its closed sphere amplitude does not show that an independently chosen regional algebra computes the entropy with that amplitude's topological constant.

If the inherited sewing convention is specified on entangling cuts as well, replacing the electric cut by the magnetic prescription is a change of the construction and cannot be made midway through a proof. Where the proposition only supplies closed-manifold or ordinary bordism data, constructing the corresponding regional algebra and collar remains part of the proof, rather than a permitted normalization adjustment.

## Finite gauging along a flow

There is a useful exact check for genuine matter flows. Let a three-dimensional theory have an anomaly-free finite global group \(G\), and gauge it with the inherited finite-gauge measure. On \(S^3\), only the trivial flat bundle contributes, so at every value of a \(G\)-invariant matter coupling,

\[
Z_{T/G}(S^3)=\frac{Z_T(S^3)}{|G|},\qquad
F_{T/G}=F_T+\log|G|.
\]

Thus when both endpoints retain the same unbroken gauging, the entire \(\log|G|\) shift cancels in the relative finite part. It cannot be independently discarded at the ultraviolet endpoint or appended at the infrared endpoint.

If the matter system enters a conventional symmetry-breaking phase \(G\to H\), there are \(|G|/|H|\) equivalent matter vacua before gauging. The inherited sphere integral sums them, and division by \(|G|\) leaves

\[
Z_{\mathrm{IR},G}=\frac{|G|/|H|}{|G|}=\frac1{|H|},
\]

up to local massive subtractions and any additional retained sectors. This is precisely the residual \(H\) topological gauge factor. Relative to an invariant ultraviolet matter CFT, the group contribution to the free-energy drop is \(\log(|G|/|H|)\ge0\), in addition to its matter contribution. Gauging identifies the equivalent Higgs vacua; the resulting residual finite gauge theory has a unique sphere vacuum.

This calculation does not prove monotonicity for arbitrary bulk-coupled flows or establish any particular critical realization. It shows explicitly how inherited normalization prevents a spurious global-sector counterexample in a broad ordinary finite-gauging construction.

## Common annulus subtraction

There is a known way to preserve the relative topological contribution without assigning an intrinsic mutual-information charge separately to each endpoint. [Casini–Huerta–Myers–Yale, §5, equations 5.1–5.2 in the PDF](https://arxiv.org/pdf/1506.06195) keep the annular width fixed at a UV scale while changing the circle radius along the flow. Assuming separable local and topological contributions, their relation can be written in sphere-free-energy normalization as

\[
\widetilde F_{\mathrm{UV}}=F_{\mathrm{UV,local}},\qquad
\widetilde F_{\mathrm{IR}}
=F_{\mathrm{IR,local}}+F_{\mathrm{IR,top}}-F_{\mathrm{UV,top}}.
\]

Equivalently, both endpoints have the same subtraction,

\[
\widetilde F_B=F_B-F_{\mathrm{UV,top}},\qquad
\widetilde F_{\mathrm{UV}}-\widetilde F_{\mathrm{IR}}
=F_{\mathrm{UV}}-F_{\mathrm{IR}}.
\]

The strip probes the ultraviolet topological sector at both endpoints. Thus ultraviolet memory in an individual infrared entropic charge need not obstruct the relative inequality. Replacing the strip subtraction separately by each endpoint's own topological sector would lose precisely the required difference. Combined with transparent replica sewing, this supplies a positive matching route for separable topological sectors. Extending the annular argument to the full nonautonomous AdS bulk–boundary system remains a distinct step.

## Gauge completion caution

[Casini–Huerta–Magán–Pontello, arXiv:1911.00529](https://arxiv.org/abs/1911.00529) show that superselection sectors can distinguish the logarithmic entropy coefficient of free Maxwell theory from that of Maxwell theory coupled to heavy electric and magnetic charges, even though those charges decouple from ordinary low-energy correlators. Their correction also appears in the sphere partition functional.

This supplies a concrete reason to retain the fixed proposition's endpoint-functional identification. The strictly charge-free Maxwell theory cannot silently replace the inherited infrared completion when their global or sphere data differ. The example is not a fixed-bulk AdS boundary counterexample: changing the charged bulk completion violates the fixed-bulk comparison, and the observable there is a four-dimensional logarithm. Its implication here is methodological: decoupling of separated-point correlators does not prove the required entropic or sphere endpoint matching. Item 4 rules out dropping the inherited global completion, but a proof must still carry it through the regional algebra and limit.

## Remaining requirement

Transparent replica sewing matches every retained topological sphere factor with its entropic constant, including relative topological boundary theories for a fixed topological bulk. The finite-gauge calculation makes the matching visible at a microscopic cut and explains why the edge contribution must survive until the universal term is extracted.

For the general AdS proposition, the outstanding requirement is to show that the entropic theorem's regulated regional algebra, cut sewing, and limiting procedure recover this same topological factor, or leave only an identical subtraction at both endpoints, when it emerges or remains coupled along the flow. The common-annulus argument shows that absolute endpoint matching is stronger than necessary for the relative statement. Taking the strict infrared theory's ordinary local algebra first can erase the factor; taking a large region in the inherited ultraviolet construction can retain it. The supplied endpoint-functional identification forbids dropping the factor from \(F\), but does not by itself establish the required relative entropy-limit relation.

This locates a concrete global-sector matching problem rather than a sign violation. A satisfactory general proof must use the inherited regional construction or establish its equivalence, and cannot replace that step by a statement that topological sectors have no local stress tensor.
