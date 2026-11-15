# Canonical boundary charge

Research derivation, 2026-11-15. This batch advances the outer-charge question left in [entropic-bridge.md](entropic-bridge.md). The entry was reread in full before resuming. The scalar calculation was delegated as a distinct constructive calculation and is recorded in [scalar-boundary-charge.md](scalar-boundary-charge.md).

## Result

For a bulk scalar with arbitrary fixed curvature coupling, a variationally completed boundary action, and local dynamical boundary scalars, the canonical outer angular charge equals the full surface metric-response charge **before** taking the regulator limit. The missing pieces in a naive comparison are a bulk improvement superpotential and the \(\xi K\phi^2\) variational completion; these combine into the same surface tensor. Intrinsic curvature couplings of actual boundary fields contribute an additional horizon-circle term, which must be assigned to the horizon charge.

The mixed displacement/Weyl Ward identity then determines the finite outer energy. For the scalar class the canonical-to-response identification is now derived, rather than assumed. A local generalization can be formulated using the induced metric and mixed normal metric jets as regulator data. It isolates possible bending corrections as dimension-one boundary-operator one-point functions; these vanish at a conformal endpoint. No concrete nonzero outer-charge obstruction was found.

The general local-action derivation below does not determine the full entropy of a gauge/global-sector algebra. That is a separate endpoint-matching issue, not an unidentified scalar boundary energy.

## Minimal coupled system

Start with a first-derivative bulk scalar and a boundary scalar coupled through an arbitrary local potential. In Lorentzian signature,

\[
S=-\frac12\int_M\sqrt{-g}\,[(\nabla\phi)^2+m^2\phi^2]
-\int_{\mathcal M}\sqrt{-h}\left[\frac12h^{ab}\partial_a\chi\partial_b\chi+U(\phi,\chi)\right].
\]

The boundary field \(\chi\) need not form an independent conserved three-dimensional system. The coupling \(U\) permits energy exchange with \(\phi\). The boundary equation for a varied bulk boundary value is

\[
n\cdot\nabla\phi+U_\phi=0.
\]

On a static slice with lapse \(N\), let \(C\) be its intersection with the timelike outer boundary. Direct Legendre transformation gives

\[
H_b=\int_C N\sqrt s\left[
\frac{\dot\chi^2}{2N^2}+\frac12(D_C\chi)^2+U\right].
\]

The surface response tensor is

\[
t_{ab}=\partial_a\chi\partial_b\chi-h_{ab}\left[\frac12(D\chi)^2+U\right],
\]

so

\[
H_b=\int_C N\sqrt s\,t_{uu},\qquad u=N^{-1}\partial_t.
\]

The coupling potential enters both expressions identically. This elementary identity already excludes a separate finite energy hidden in a coupled boundary potential.

## Nonminimal scalar completion

For the action

\[
S=-\frac12\int_M\sqrt{-g}\,[(\nabla\phi)^2+m_0^2\phi^2+\xi R\phi^2]
-\int_{\mathcal M}\sqrt{-h}\,[\xi K\phi^2+\mathcal L_b],
\]

write \(F=\phi^2\), let \(k\) be the trace of the extrinsic curvature of \(C\) inside a spatial slice, and let \(K\) be the trace for the timelike outer boundary. Static geometry gives

\[
K=k+\frac{n\cdot DN}{N}.
\]

The detailed derivation in [scalar-boundary-charge.md](scalar-boundary-charge.md) gives

\[
H_{\rm bulk,can}-\int_\Sigma N\sqrt\gamma\,T_{uu}
=\xi\int_{\partial\Sigma}\sqrt s\,(Nn\cdot DF-Fn\cdot DN).
\]

Adding the explicit boundary Hamiltonian \(\xi\int_C N\sqrt s KF+H_b\), the lapse-normal-derivative terms cancel:

\[
H_{\rm outer}=H_b+\xi\int_C N\sqrt s\,(kF+n\cdot DF).
\]

The full surface response of the bulk curvature term plus its boundary completion is

\[
t_{ab}=t^b_{ab}+\xi\left[F(K_{ab}-Kh_{ab})-h_{ab}n\cdot\nabla F\right].
\]

Its \(uu\) contraction is exactly the preceding integrand, proving

\[
\boxed{H_{\rm outer}=\int_C N\sqrt s\,t_{uu}.}
\]

At the inner angular horizon, the outward spatial normal points toward the excised tube, so \(N\to0\), \(n\cdot DN\to-1\). The same bulk superpotential gives the modular charge \(2\pi\xi\int_{\mathcal H}\phi^2\). An intrinsic boundary coupling \(\xi_bR[h]\chi^2/2\) similarly gives \(2\pi\xi_b\int_{C\cap\mathcal H}\chi^2\). These belong to the horizon term; treating either as an unexplained outer energy would misidentify the charge.

On the round cutoff, the bulk-scalar part is explicitly

\[
\langle2\pi H_{{\rm outer},\xi}\rangle_B
=4\pi^2\xi L^2\langle\phi^2\rangle_B(C_c^3-C_c),
\qquad C_c=\epsilon^{-1}+\epsilon/4.
\]

It has no finite defining-function term. The physical curvature coupling has stayed fixed throughout this calculation.

## Displacement identity and finite trace

The necessary Ward identity follows from variation of the same regulated action, not from an assumed conserved boundary stress tensor. For the minimally coupled example, displacing the boundary by \(\eta n\) changes the bulk integration domain and the pulled-back bulk field. The Robin equation converts the field variation into the normal kinetic term. The result, in a Euclidean stress convention with \(\delta I=-\frac12\int T^{\mu\nu}\delta g_{\mu\nu}\), is

\[
\delta_X I=-\int_{\mathcal M}\sqrt h\,\eta
\left[T_{nn}+K_{ab}t^{ab}\right].
\]

The same formula follows directly from the diffeomorphism variation of an action with a differentiable metric response: integrate the bulk stress variation by parts, use the field equations and boundary equations, and keep the induced variation \(\delta h_{ab}=2\eta K_{ab}\). For the \(\xi R\phi^2\) model, the \(\xi K\phi^2\) completion is precisely what makes this response the full tensor displayed above. Applying the identity to the renormalized functional includes the local measure/contact contributions in the same response, rather than changing the charge independently.

On the round cutoff,

\[
K_{ab}=k_0h_{ab},\qquad k_0=L^{-1}\coth\rho_c,
\qquad \langle t^a{}_b\rangle=p(\epsilon)\delta^a_b.
\]

Here \(k_0\) is distinct from the two-dimensional trace \(k=2k_0\) used above. Angular integration gives the exact relation

\[
2\pi\int_C N\sqrt s\,p
=\int_{S^3_\epsilon}\sqrt h\,p
=\frac13\int_{S^3_\epsilon}\sqrt h\,t^a{}_a.
\]

The Lorentzian energy has the corresponding overall Wick-rotation sign, irrelevant for vanishing. A constant change of boundary conformal representative is an asymptotic normal displacement \(\eta=L\sigma\). Endpoint Weyl invariance therefore controls the finite part of the integrated trace. The invariant bulk term \(\langle T_{nn}\rangle=c_B\) has no finite contribution on the cutoff: its area factor is \(\epsilon^{-3}\) times an even series. The same is true of its local geometric subtractions. In the relative endpoint Ward identity these statements use the common bulk action and subtraction, without shifting \(c_B\) separately.

For the scalar model, after the local endpoint subtractions, the real relative finite trace and hence the real relative outer energy vanish. This is the required use of the mixed Ward identity: the canonical charge is already identified with its full surface response. The expectation of the boundary Lagrangian alone need not vanish.

## Mixed metric jet and bending term

A general finite-derivative boundary action may depend on extrinsic curvature or normal metric derivatives which have not been canceled by a Dirichlet-type variational completion. They should be retained as regulator sources, rather than suppressed in the variation. A convenient set consists of

\[
h_{ab},\qquad J_0{}^a{}_b=K^a{}_b,
\qquad J_j{}^a{}_b=(\nabla_n)^jK^a{}_b,\quad j\geq1,
\]

with additional local curvature tensors included if needed. Define the full surface tensor \(\mathfrak t_{ab}\) by varying \(h_{ab}\) at fixed **mixed** jets. The surface variation then has the form

\[
\delta I\big|_{\mathcal M}
=-\frac12\int\sqrt h\,\mathfrak t^{ab}\delta h_{ab}
+\sum_j\int\sqrt h\,\mathcal D_j{}^b{}_a\,\delta J_j{}^a{}_b
+\text{field equation and tangential boundary terms}.
\]

Using a tensor defined at fixed \(K_{ab}\) instead would omit the conversion from \(\delta K_{ab}\) to \(\delta K^a{}_b\). That conversion is part of the surface energy response, not a discretionary improvement.

At a round static cutoff, every background \(J_j\) is proportional to the identity and has no angular dependence. An angular time reparametrization \(t\mapsto t+\eta(t)\) changes the lapse while leaving every mixed \(J_j\) fixed: the tensor-index terms in its Lie derivative cancel. Comparing the coefficient of \(\dot\eta\) in the canonical and source variations of the **same** action therefore identifies the stationary outer charge with

\[
\langle H_{\rm outer}\rangle
=\int_C N\sqrt s\,\langle\mathfrak t_{uu}\rangle,
\]

after moving any boundary-of-\(C\) improvement term to the horizon. This argument can be performed in an outer collar, with the time reparametrization switched off on its inner edge. The inner collar superpotential is then exactly the one included in the bulk stress-to-canonical decomposition. It does not create a new outer observable.

The normal displacement Ward identity now includes the bending moments. For \(J_0\),

\[
\delta_n K^a{}_b
=-D^aD_b\eta-\eta\left[(K^2)^a{}_b+R^a{}_{nbn}\right].
\]

At constant \(\eta\) on the round hyperbolic cutoff this is

\[
\delta_n K^a{}_b
=\eta\,k_0'\delta^a_b,
\qquad k_0'=L^{-2}-k_0^2
=-\frac1{L^2\sinh^2\rho_c}=O(\epsilon^2).
\]

Every higher mixed jet has the same even expansion, and its displacement variation starts at \(O(\epsilon^2)\). Thus the explicit possible difference between the Weyl trace and the canonical trace is

\[
\operatorname{FP}\sum_j\int_{S^3_\epsilon}\sqrt h\,
\langle\mathcal D_j\rangle\,\partial_nJ_j,
\]

plus tangential derivatives of \(\eta\), which do not enter the integrated constant-Weyl relation. This is a concrete potential term, rather than an unspecified boundary correction.

For local finite-derivative couplings its finite part is absent at an invariant endpoint. A boundary operator of dimension \(\Delta\) contributes \(\epsilon^\Delta\) to the boundary expansion of the moment. Since \(\sqrt h\sim\epsilon^{-3}\) and \(\partial_nJ_j\sim\epsilon^{2+2n}\), a finite term requires \(\Delta=1-2n\). Unitarity leaves only a dimension-one scalar for \(n=0\); the identity has dimension zero and gives odd, nonconstant powers. A nontrivial scalar of dimension one is a conformal primary in a unitary three-dimensional theory: scalar descendants raise dimension by at least two. Its one-point function on the conformal sphere vanishes by endpoint conformal invariance. Polynomial curvature mixing with the identity cannot have Weyl weight one. Consequently neither this operator component nor the geometric identity components yield a real finite bending correction.

The same argument removes a possible finite effect from replacing \(Lk_0\) by one in the trace relation: \(Lk_0-1=O(\epsilon^2)\). The relevant boundary-operator one-point coefficient is again of dimension one and vanishes. This argument uses the endpoint boundary spectrum and local covariance; it does not assume that all dynamical boundary-operator expectation values have even defining-function expansions.

## Time face, corner and source scope

Static angular time faces have vanishing extrinsic curvature and meet the radial cutoff orthogonally. In a joint convention with zero boost angle for orthogonal normals, the scalar joint term vanishes; lapse variation preserves the angle. More generally, changing a time-face or outer-joint endpoint functional amounts to a canonical change of the state basis. In the stationary expectation its time derivative vanishes, and the paired change of the sewing measure must be retained. An independent endpoint corner normalization is excluded by the problem.

[Chen, arXiv:2202.00680, Appendix B](https://arxiv.org/abs/2202.00680) provides the general covariant-action framework including time-face and joint terms. Equations (B.16)–(B.18) show how their background variations drop out for a Killing thermal background. The paper's boundary action is used to impose bulk boundary conditions, rather than to add independent boundary dynamics. The direct boundary Legendre transform above supplies the additional dynamical-boundary contribution in the scalar class.

The mixed-jet argument is a local-action argument. It is immediately applicable to a finite-derivative regulated representative whose operators admit the endpoint boundary expansion. It also explains which Ward identities an algebraic formulation without a chosen Lagrangian would need to express. It is not a construction of such a representative for every abstract ultraviolet-complete QFT in the proposition. Gauge constraints, possible angular edge algebras, and inherited global-sector weights must still be treated in the full entropy comparison; a local stress calculation cannot remove or normalize them.

## Consequence for the research direction

The scalar outer-charge obstacle has been resolved explicitly, including the bulk curvature completion, local boundary dynamics, and boundary curvature horizon charge. Local higher-jet bending terms have a specific vanishing mechanism at the endpoint. The remaining general work should focus on the canonical entropy/QNEC prescription and the full infrared state/algebra comparison. The outer charge should no longer be described simply as an uncomputed extra boundary energy.
