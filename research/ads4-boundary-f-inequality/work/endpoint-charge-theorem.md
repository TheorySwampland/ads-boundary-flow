# Endpoint charge theorem

Research synthesis, 2026-11-15. The entry was reread in full. This note treats **generic fixed-bulk AdS entropic endpoint irreversibility as the accepted baseline**, as directed by the authoritative problem. It does not attempt another proof of QNEC, normal-state approximation, or the infrared endpoint statement already contained in that baseline.

## Statement

Use one ultraviolet regional construction, with its canonical angular cut, gauge projection, measure and sewing, throughout an admissible boundary flow. Let \(\mathcal F_{\rm ent}(B)\) be the endpoint charge ordered by the accepted generic-AdS entropic theorem, including its complete modular-energy correction. Then

\[
\boxed{
\mathcal F_{\rm ent}(B_{\rm UV})-
\mathcal F_{\rm ent}(B_{\rm IR})
=F(B_{\rm UV})-F(B_{\rm IR}).
}
\]

Consequently the accepted endpoint ordering proves the proposed inequality for this inherited construction. The comparison does not identify entropy alone with minus free energy.

This is a physics proof using the standard local-QFT and regulator meaning of the accepted baseline. The new ingredient is the endpoint identification. It does not claim an independent axiomatic construction of every ultraviolet-complete QFT or a stronger baseline theorem for arbitrary independently chosen regional algebras. The derivation remains subject to independent review.

## Accepted input

The local [Casini–Salazar Landea–Torroba source](../input/arxiv-2303.16935v2/source/draftv9.tex), Section 5.3, obtains the ordering of the three-dimensional endpoint charge from the universal relative-entropy term. Section 7 explicitly extends irreversibility of universal relative-entropy terms to generic fixed-bulk QFTs in AdS using nonexpanding causal horizons. Its generic-AdS paragraph does not compute the round partition-function charge. That computation is the task here.

The accepted statement is endpoint irreversibility, not merely the differential inequality \(D''(R)\geq0\). In particular, its endpoint charge is the fixed-point entropy contribution together with the complete modular-energy contribution, in the regional construction used along the flow. Requiring another infrared entropy-convergence theorem after accepting that endpoint statement would repeat part of the baseline. If only a bare differential inequality were accepted instead, the scope would be different and the older convergence discussion would again apply.

## One cut and one trace

At finite proper-length and radial regulators, cut the Euclidean hyperbolic ball along its angular slice. Keep the cut degrees of freedom and all gauge projectors inherited from the ultraviolet theory. Do not replace their Hilbert space or trace by an independently defined strict infrared algebra.

The angular path integral prepares an unnormalized positive operator \(T_B\). Local angular evolution and sewing give

\[
T_B=e^{-K_B^{\rm un}},\qquad
Z_B=\operatorname{Tr}_{\rm UV}T_B,\qquad
\rho_B=T_B/Z_B.
\]

The angular period \(2\pi\) is included in \(K_B^{\rm un}\). The same smooth ball is recovered on taking the trace. These statements use the original cut and gluing measure; normalizing a hemisphere separately would change them.

The finite-regulator entropy identity is algebraic:

\[
\boxed{S_B=\langle K_B^{\rm un}\rangle+\log Z_B
=E_B-F_B.}
\]

It is a trace identity at a smooth angular period, not a claim that a derivative of a singular conical action computes the same entropy. Renormalization and finite-part extraction are linear, so its relative version survives the prescribed order of regulator removal when all three terms are treated in this common construction.

## Energy correction

The energy appearing here is the complete canonical angular generator. Its decomposition can be obtained from the regulated joint source Ward identity; it does not require the theory to have a scalar Lagrangian. Localize an infinitesimal angular-time reparametrization in an outer collar. Its coefficient of the time derivative of the reparametrization is the canonical generator. Evaluating the same variation through the bulk metric response gives the stress integral; integrations by parts give the horizon and outer surface distributions. Normal derivatives of metric variations are retained as responses to mixed normal metric jets. Thus the two ways of evaluating one variation produce

\[
K_B^{\rm un}=K_{T,B}+Q_{\mathcal H,B}+K_{\partial,B}
+K_{\rm cut},
\]

where \(K_{\rm cut}\) denotes any fixed cut/sector weight in the chosen trace convention. This is the regulated Noether Ward identity, rather than a choice to replace the canonical generator by a convenient stress tensor. The scalar calculation makes the surface cancellation explicit, while the source-response derivation applies to the full local joint QFT. A local effective-action expression is one representation of this identity, not an extra assumption that all dynamics are Gaussian or perturbative.

On the round static cutoff all mixed normal metric jets are isotropic. Angular time reparametrization holds them fixed, identifying \(K_{\partial,B}\) with the complete surface metric-response energy. Isotropy turns that energy into one third of the integrated surface trace. The relative smooth boundary Weyl Ward identity sets its finite part to zero. The only additional terms in the normal-displacement version of that Ward identity are bending responses: the variation of each mixed normal jet starts at \(\epsilon^2\). With the \(\epsilon^{-3}\) measure, a finite term would require a dimension-one boundary scalar. In the endpoint boundary spectrum it is a nonidentity primary, whose sphere one-point function vanishes. Polynomial identity contributions have even defining-function powers and cannot produce the required weight one. Tangential derivative terms vanish in the integrated identity. Static time-face and outer-joint changes are paired state/sewing changes and do not supply another angular energy.

The local calculations in [entropic-bridge.md](entropic-bridge.md) and [canonical-boundary-charge.md](canonical-boundary-charge.md) therefore identify the finite local part:

\[
e_B^{\rm loc}=-V_4c_B+Q_B,
\qquad V_4=\frac{4\pi^2L^4}{3},
\qquad \langle T^\mu{}_\nu\rangle_B=c_B\delta^\mu{}_\nu.
\]

Here \(Q_B\) includes all canonical horizon terms, including those from actual boundary fields. The complete energy is \(e_B=e_B^{\rm loc}+k_B\), where \(k_B\) is the expectation of any fixed cut/sector weight represented in \(K_{\rm cut}\). Such an expectation need not be endpoint independent. It is retained, and the block calculation below shows how it cancels the matching entropy term. Equivalently, the weight may be put into one fixed weighted trace at both endpoints. All fixed curvature couplings and stress improvements remain in the Ward response. Their horizon distributions occur in both the endpoint angular energy and the null modular correction, so they cancel in the final comparison. No endpoint-dependent stress improvement or vacuum-energy subtraction is used.

The null comparison has precisely the corresponding endpoint correction. Its bulk part obeys the exact identity

\[
(1-R\partial_R)\Delta K_{\rm bulk}(R)
=-\frac{V_4}{R}\int_0^R dz\,[f(z)-f_{\rm UV}],
\]

whose endpoint limit is \(-V_4(c_{\rm IR}-c_{\rm UV})\). Local horizon terms have the same endpoint extraction, as shown in [infrared-locality.md](infrared-locality.md). These calculations identify the energy correction used by the endpoint theorem; they are not an additional theorem about a nonlocal entropy remainder.

Therefore, up to one common ultraviolet normalization constant,

\[
\mathcal F_{\rm ent}(B)=e_B-s_B,
\]

where \(s_B\) is the endpoint entropy contribution in the inherited construction. Any fixed cut-sector contribution is retained in both the complete energy and the entropy. Applying the trace identity gives

\[
\mathcal F_{\rm ent}(B)=F_B+C_{\rm UV}.
\]

Subtracting the two endpoints removes \(C_{\rm UV}\). In the differential convention of the route notes, this is equivalently

\[
\lim_{R\to\infty}(1-R\partial_R)D(R)
=F_{\rm IR}-F_{\rm UV}.
\]

The accepted endpoint theorem gives the nonpositivity of this difference.

## Gauge and correlated global sector

The same-cut requirement is substantive, but it does not require a factorization into a dynamical theory and a topological theory. At a fixed gauge-invariant ultraviolet regulator, the usual canonical cut has a sector decomposition

\[
\rho_{\rm ext}
=\bigoplus_\alpha p_\alpha\,ho_\alpha\otimes
\frac{\mathbf1_{d_\alpha}}{d_\alpha}.
\]

The label \(\alpha\) can specify a correlated collection of boundary charges. The density matrix \(\rho_\alpha\) contains all coupled matter and gauge dynamics. The multiplicities \(d_\alpha\) are fixed by the cut representation and gauge projection; they are not reset at the infrared endpoint.

For two physical states with sector weights \(p_\alpha\), \(q_\alpha\), direct blockwise calculation gives

\[
\boxed{
D(\rho_{\rm ext}\Vert\sigma_{\rm ext})
=\sum_\alpha p_\alpha\log\frac{p_\alpha}{q_\alpha}
+\sum_\alpha p_\alpha D(\rho_\alpha\Vert\sigma_\alpha).
}
\]

This is exactly the relative entropy of the gauge-invariant block algebra. The fixed maximally mixed edge multiplicity cancels. Equivalently,

\[
S_{\rm ext}=S_{\rm block}+\sum_\alpha p_\alpha\log d_\alpha,
\]

while the reference modular energy acquires the same \(\log d_\alpha\) operator. Its change cancels the entropy change identically. This calculation applies before taking any large-region or continuum limit. Direct-integral versions follow by retaining the regulator until the sector integrals are defined.

Thus the accepted entropic theorem for the inherited physical algebra can be evaluated using its canonical angular edge extension: the relative entropy is unchanged. Emergent constraints, Higgsing, or inseparable matter/topological correlations change \(p_\alpha\) and \(\rho_\alpha\), not the ultraviolet trace. The same reasoning applies to fixed global blocks without gauge edge multiplicity. An anomaly which requires bulk inflow must be treated in the joint bulk–boundary system specified in the question, rather than by an anomalous boundary theory alone.

More generally, a fixed positive central weight \(W\) can be moved between trace and angular operator without changing any quantity being compared. If \(\tau'(A)=\tau(WA)\) and \(T'_B=W^{-1}T_B\), then \(Z'_B=Z_B\), \(K_B'=K_B+\log W\), and

\[
S_{\tau'}(\rho'_B)=S_\tau(\rho_B)+\langle\log W\rangle_B,
\qquad E'_B=E_B+\langle\log W\rangle_B.
\]

Both \(E_B-S_B\) and relative entropy are unchanged, even if the expectation of \(\log W\) varies between endpoints. This explicitly handles correlated central sewing weights; they need not be a state-independent number or a separate topological tensor factor. What is forbidden is selecting a different \(W_B\) independently at each endpoint while failing to transform the inherited state and angular operator with it.

For a theory without a chosen gauge presentation, the canonical ultraviolet cut is the starting regional construction; no later decomposition into gauge or topological pieces is needed for the trace identity. The block calculation explains why the familiar gauge extension does not introduce a new compatibility hypothesis or alter the accepted relative-entropy inequality.

## Why the strict topological example is different

The earlier [global-sector note](global-sector-matching.md) correctly warned that a strict topological disk algebra can lose the sphere normalization. For example, replacing an inherited finite-gauge cut by the one-dimensional algebra \(\mathbb C\) makes every normalized state trivial, although \(Z(S^3)=1/|G|\). One may then put \(\log|G|\) into a scalar angular Hamiltonian or put \(1/|G|\) into a weighted trace. Neither operation recovers the relative entropy lost by deleting the ultraviolet cut sectors.

That is a change of regional algebra, not an obstruction to the construction above. Keeping the ultraviolet gauge cut instead retains the constraint among its edge labels and yields the familiar constant \(-\log|G|\) after the local perimeter term is removed. There is no need to assume an independent topological factor: the same label probabilities can remain coupled to the matter state.

Likewise, an endpoint-dependent scalar rescaling of \(T_B\) would leave \(\rho_B\) unchanged while shifting \(F_B\). The input explicitly forbids such a rescaling. A scalar measure convention inherited once from the ultraviolet theory contributes only the common \(C_{\rm UV}\). Physical emergent sector weights remain in the density operator and its sewing; they are not independent endpoint constants. An allowed Euclidean framing/contact phase can be evaluated in the reflection sewing frame and then restored: it changes neither the positive density operator nor the real logarithm \(-\log|Z|\) in the question.

## Logical scope

The endpoint identification has three dependencies:

1. The accepted generic-AdS **endpoint** irreversibility theorem is used for the full inherited regional system.
2. Canonical angular sewing uses the same ultraviolet cut, trace, constraints and measure at both endpoints, as required by the endpoint-functional and sewing conventions. Its gauge edge extension preserves the relevant relative entropy exactly.
3. Local canonical/source Ward identities identify the energy correction, including horizon, outer and bending terms. They are evaluated in the common local regulator and retain the fixed physical improvements.

Within the standard physical use of a local ultraviolet regulator, items 2 and 3 are the construction and endpoint comparison, rather than extra infrared convergence hypotheses. The common cut is legitimate in the full joint theory, and the gauge-block/central-weight identities establish its relative-entropy compatibility rather than assuming that a strict infrared algebra has the same entropy. No residual endpoint-dependent central normalization is left: it would either be a forbidden measure change or an omitted physical state/sector contribution. Demanding a new axiomatic lattice construction for every abstract QFT would go beyond the baseline being accepted here.

If “accepted baseline” were instead restricted to an unspecified smaller regional algebra, or only to \(D''\geq0\) before endpoint identification, the required additional hypothesis would be precise: that its endpoint charge agrees with the complete inherited angular-cut charge up to one common ultraviolet constant. One could not replace that hypothesis by the trace identity alone. Under the endpoint interpretation adopted at the start of this note, the canonical construction and the gauge relative-entropy identity supply that compatibility, and the proposed relative partition-function inequality follows.
