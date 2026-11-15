# Boundary free energy inequality

## Theorem

For every admissible datum in [the fixed proposition](../input/101-ads4-boundary-f-inequality.md), the prescribed real relative finite part satisfies

\[
\boxed{\Delta F(\mathcal T;B_{\rm UV},B_{\rm IR})\geq0.}
\]

The proof uses the **generic fixed-bulk AdS entropic endpoint irreversibility already included in the problem's baseline**. The new step is the comparison of its complete endpoint charge with the specified partition-function finite part. This is a local-QFT physics proof, not a reconstruction of the accepted entropic theorem from operator-algebra axioms. The new comparison remains subject to independent review.

## Entropic input

The [entropic reference](../input/arxiv-2303.16935v2/source/draftv9.tex), Section 5.3, orders the three-dimensional endpoint charge extracted from null relative entropy; Section 7 extends the irreversibility of its universal terms to generic fixed-bulk AdS QFT. The authoritative problem explicitly includes this entropic endpoint ordering while leaving its comparison with \(\Delta F\) open.

Let \(s_B\) denote the universal entropy contribution in the inherited regional construction. Let \(e_B^{\rm null}\) denote the endpoint modular-energy correction appearing in that theorem. Its three-dimensional conclusion is

\[
\left(e_{\rm IR}^{\rm null}-e_{\rm UV}^{\rm null}\right)
-\left(s_{\rm IR}-s_{\rm UV}\right)\leq0.
\tag{1}
\]

Equivalently, the endpoint charge \(\mathcal F_{\rm ent}=e^{\rm null}-s\) decreases. The task is to identify the difference in (1); no equality between entropy alone and minus free energy is assumed.

## One ultraviolet angular construction

Choose the common local ultraviolet regulator of the joint theory and the round geodesic radial cutoff in the question. Cut the Euclidean ball along an angular slice and retain the same cut variables, gauge projectors, sector weights and sewing measure throughout the trajectory. At an invariant endpoint, angular evolution is stationary, and sewing the angular cut reconstructs the original ball. Thus

\[
T_B=e^{-K_B^{\rm un}},\qquad
Z_B=\operatorname{Tr}_{\rm UV}T_B,\qquad
\rho_B=\frac{T_B}{Z_B}.
\]

The angular period \(2\pi\) is included in \(K_B^{\rm un}\). The reflection-positive trace is used for the real part; allowed Euclidean framing/contact phases do not enter \(-\log|Z_B|\). An independently unit-normalized hemisphere is not used.

At finite regulators the entropy identity is exact:

\[
S_B=\langle K_B^{\rm un}\rangle+\log Z_B
=E_B-F_B.
\tag{2}
\]

Apply (2) relatively between the two endpoints. Remove the proper-length regulator at fixed radial cutoff, using the same local source/action renormalization, and then take the radial finite part. Horizon counterterms induced by curvature couplings must be included in both energy and entropy. Linearity of the relative subtraction preserves

\[
(e_{\rm IR}^{\rm ang}-e_{\rm UV}^{\rm ang})
-(s_{\rm IR}-s_{\rm UV})
=F_{\rm IR}-F_{\rm UV}.
\tag{3}
\]

Only relative quantities are needed; this does not require separately scheme-independent absolute bulk free energies.

## Matching the two energy corrections

AdS invariance fixes the Lorentzian bulk stress expectation to \(\langle T^\mu{}_{\nu}\rangle_B=c_B\delta^\mu{}_{\nu}\). In the exact round cutoff, angular lapse integration equals the regulated four-volume divided by \(2\pi\). Consequently the bulk angular energy has finite part

\[
e_B^{\rm ang,bulk}=-V_4c_B,
\qquad V_4=\operatorname{FP}\operatorname{Vol}(H^4_L)
=\frac{4\pi^2L^4}{3}.
\]

For the flow in Poincare coordinates, write \(T^z{}_z=f(z)\), \(T^a{}_b=h(z)\delta^a_b\). Conservation gives \(h=f-zf'/3\). The null-cone bulk modular contribution for a boundary disk is

\[
H_\epsilon(R)=\frac{2\pi^2L^4}{3R}
\int_\epsilon^R dz\,\frac{f'(z)}z(R-z)^2.
\]

At fixed \(\epsilon\), differentiation and integration by parts give

\[
(1-R\partial_R)H_\epsilon(R)
=-\frac{V_4}{R}\int_\epsilon^R dz\,[f(z)-f(\epsilon)].
\]

Taking the endpoint limits yields \(-V_4(c_{\rm IR}-c_{\rm UV})\). This is the difference of the bulk angular energies, with no separate endpoint vacuum subtraction and no required power-law convergence rate.

The full canonical generator is obtained by evaluating a localized angular-time reparametrization in two ways: as a variation of angular evolution, and as the regulated joint metric/source Ward identity. The latter gives the stress integral together with horizon and outer surface distributions. It retains arbitrary fixed curvature improvements and actual boundary degrees of freedom; no autonomous boundary stress tensor is assumed.

Local horizon terms match as well. On the disk horizon,

\[
dA=2\pi L^2R\frac{dz}{z^2}.
\]

An isotropic local density gives \((1-R\partial_R)[R\int^R a(z)dz/z^2]=-a(R)\); its endpoint constant is the same density times the round horizon finite area \(-2\pi L^2\). Polynomial anisotropic contractions have vanishing invariant-endpoint coefficients and zero residual constant. The calculation includes nonminimal scalar charges, more general local curvature responses, and boundary horizon-circle terms.

The real relative outer energy vanishes. Round-cutoff isotropy identifies the canonical surface energy with one third of the integrated full surface trace. The smooth boundary Weyl Ward identity sets its finite part to zero. Keeping mixed normal metric jets explicit also retains bending responses. Their normal variations begin at order \(\epsilon^2\); with the \(\epsilon^{-3}\) measure, a finite term would require a dimension-one boundary scalar one-point function. Such a scalar is a nonidentity primary, whose sphere expectation vanishes at the endpoint. Polynomial identity terms have even expansions and cannot supply that contribution. Fixed bulk terms cancel, and purely imaginary contact terms drop out of the real comparison.

These source-Ward and cutoff calculations give

\[
e_{\rm IR}^{\rm null}-e_{\rm UV}^{\rm null}
=e_{\rm IR}^{\rm ang}-e_{\rm UV}^{\rm ang},
\tag{4}
\]

with the same retained cut-sector convention on both sides. Detailed derivations are in [canonical-boundary-charge.md](../work/canonical-boundary-charge.md), [entropic-bridge.md](../work/entropic-bridge.md), and [infrared-locality.md](../work/infrared-locality.md).

## Gauge and global sewing

Compatibility with the inherited regional system does not require a separate topological factor. At a fixed gauge cut a physical reduced state has the block form

\[
\rho_{\rm ext}=\bigoplus_\alpha
p_\alpha\rho_\alpha\otimes\frac{\mathbf1_{d_\alpha}}{d_\alpha}.
\]

The labels can be jointly constrained, and \(\rho_\alpha\) can contain inseparably coupled gauge and matter fields. The edge multiplicities belong to the one ultraviolet cut. For two states on it,

\[
D(\rho_{\rm ext}\Vert\sigma_{\rm ext})
=D(p\Vert q)+\sum_\alpha p_\alpha D(\rho_\alpha\Vert\sigma_\alpha).
\tag{5}
\]

Thus the canonical edge extension has exactly the same relative entropy as the physical gauge-invariant block algebra. Its extra \(\sum p_\alpha\log d_\alpha\) entropy is accompanied by the identical central modular-energy term. They cancel even when the endpoint probabilities differ. A fixed weighted trace has the same cancellation; continuous sector labels are treated with the common regulator in place.

Emergent constraints and topological order change the state and its sector probabilities. They do not license a new endpoint trace. Replacing the inherited cut by a strict infrared algebra that deletes sectors would be a different regional construction. Likewise an independent positive rescaling of \(T_B\) would shift \(F_B\) while leaving \(\rho_B\) unchanged, but it is expressly excluded by the problem. One ultraviolet normalization can leave a common constant in the entropic charge; that constant cancels between endpoints.

Equations (2) and (5) therefore apply to the inherited system used by the accepted entropic theorem. They establish the required compatibility rather than inferring global normalization from local correlators. See [endpoint-charge-theorem.md](../work/endpoint-charge-theorem.md) for the general fixed-central-weight formulation and [global-sector-matching.md](../work/global-sector-matching.md) for explicit topological examples.

## Conclusion

Substitute (4) into the accepted endpoint inequality (1), and use (3):

\[
0\geq
(e_{\rm IR}^{\rm null}-e_{\rm UV}^{\rm null})
-(s_{\rm IR}-s_{\rm UV})
=F_{\rm IR}-F_{\rm UV}=-\Delta F.
\]

This proves the stated endpoint inequality. It makes no claim about an off-critical sphere interpolant, strictness, or equality cases. It uses no bulk RG deformation and no dynamical gravity.

## Scope of the input

| Requirement | Role in the proof |
| --- | --- |
| Fixed unitary local bulk and reflection-positive continuation | Common angular evolution, local Ward response and applicability of the accepted fixed-bulk entropic baseline. |
| Local Hermitian strictly relevant boundary trajectory | The boundary-flow class of that baseline; no separate local boundary stress tensor is required. |
| Invariant endpoint, unique vacuum and discrete boundary spectrum | Invariant stress/tensor expectations, vanishing nonidentity primary sphere one-points and absence of an unfixed vacuum-mixture entropy. |
| Inherited vacuum, measure, global sector and sewing data | One ultraviolet trace and cut; no endpoint rescaling or deletion of topological weights. |
| Smooth boundary Weyl identity with inert bulk scales | Vanishing real relative outer energy and exclusion of finite identity/curvature shifts. |
| Common local renormalization and prescribed order of limits | The relative trace identity and energy comparison use exactly the target finite part. |

The entropic input is its accepted **endpoint** theorem. If only a differential inequality before endpoint identification were supplied, a separate entropy-limit argument would be needed; that would be a different baseline from the one explicitly stated in this problem. The exploratory algebraic approximation notes investigate that stronger standalone reconstruction and are not additional assumptions of this proof.
