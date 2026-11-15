# Short-flow route

## Status

There is perturbative interacting evidence for the proposition, beyond the quadratic families in [gaussian-route.md](gaussian-route.md). A boundary quartic interaction of free AdS4 bulk scalars gives a weakly coupled long-range fixed point with a positive leading endpoint drop. The leading coefficient also has a direct conformal-perturbation derivation that does not require an autonomous boundary stress tensor.

This is an asymptotic perturbative result for small positive relevance parameter, not a nonperturbative proof for all admissible flows. The record was developed on 2026-11-15 and remains subject to independent review.

## Source

[Benfatto–Zanusso, *Matching A with F in long-range QFTs*, arXiv:2605.21326v3](https://arxiv.org/html/2605.21326v3) studies the multiscalar long-range quartic theory near its Gaussian marginality line at fixed integer dimension. Its RG construction has a gradient form through three loops with a positive metric in the perturbative regime. Section 6 matches endpoint sphere free energies with that function, using the O(N) and hypercubic fixed points, through the displayed fourth order in the relevance expansion. The authors restrict their theorem claim to perturbation theory and assume conformal fixed points; they do not establish the general massive-AdS proposition.

In its conventions,

\[
\partial_I A=G_{IJ}\beta^J,
\qquad
\widetilde F-\widetilde F_{\rm free}=\Omega(3)A\quad\text{at the matched endpoints},
\qquad
\Omega(3)=\frac1{128\pi^2}>0.
\]

The sphere quantity is \(\widetilde F=\sin(3\pi/2)\log Z=-\log Z\), matching the sign of the present problem. A gradient function identified at fixed points should not automatically be identified with an arbitrary off-critical sphere subtraction.

## AdS realization

Hold the free bulk theory of \(N\) real scalars fixed along each trajectory and choose

\[
s=\frac{3+\varepsilon}{2},
\qquad
\nu=\frac{s}{2}=\frac{3+\varepsilon}{4},
\qquad
\Delta_- =\frac{3-\varepsilon}{4},
\qquad 0<\varepsilon\ll1.
\]

The bulk mass is \(m_{\rm eff}^2L^2=\nu^2-9/4\), inside the alternate window when \(\varepsilon<1\). Integrating the free bulk with a fluctuating leading boundary value produces the fractional conformal boundary kinetic operator of order \(s=2\nu\). Add a local boundary potential

\[
\delta S=\frac1{4!}\int d^3x\,\lambda_{ijkl}\widehat O_i\widehat O_j\widehat O_k\widehat O_l.
\]

Its ultraviolet dimension is \(4\Delta_-=3-\varepsilon<3\). Lower relevant boundary couplings are tuned to the critical surface, and all induced local subtractions are included. This produces a local joint bulk–boundary theory even though its effective boundary kinetic term is nonlocal. The bulk mass, curvature coupling and improvement are held fixed; varying \(\varepsilon\) labels different examples, not a bulk RG flow.

For the O(N)-invariant positive quartic, the ultraviolet endpoint is Gaussian alternate quantization and the infrared endpoint is the interacting long-range O(N) fixed point. The real functional ratio is exactly the interacting fractional boundary integral divided by its Gaussian integral: the common fixed-boundary bulk determinant cancels. Consequently the sphere difference computes the problem's relative endpoint quantity, provided the conformal endpoint and local renormalization assumptions hold.

Equation (48) of the source gives

\[
\boxed{\Delta F_{\rm Gaussian\to O(N)}
=\frac{\pi^2N(N+2)}{576(N+8)^2}\varepsilon^3+O(\varepsilon^4)>0}
\]

to leading nonzero order, for every positive integer \(N\). Its displayed fourth-order contribution to \(F_{\rm IR}-F_{\rm UV}\) is also negative because \(-2+\pi-4\log2<0\). The case \(N=1\) gives \(\Delta F=\pi^2\varepsilon^3/15552+O(\varepsilon^4)\).

This supplies interacting boundary evidence with genuinely nonconformal bulk mass. The mass at \(\varepsilon=0\) is the input's \(-27/16\), but the quartic is marginal there; the examples used here have strictly positive \(\varepsilon\).

## Direct leading derivation

The following derivation fixes the coefficient without depending on the source's bare quartic coupling convention. Normalize a Hermitian scalar boundary primary by

\[
\langle\mathcal O(x)\mathcal O(0)\rangle=|x|^{-2(3-\varepsilon)},
\qquad
\mathcal O(x)\mathcal O(0)\supset
\frac{C\mathcal O(0)}{|x|^{3-\varepsilon}}.
\]

For \(S=S_{\rm UV}+g\mu^\varepsilon\int\mathcal O\), the shell integral of this OPE gives

\[
\beta(g):=\mu\frac{dg}{d\mu}
=-\varepsilon g+2\pi Cg^2+O(g^3,\varepsilon g^2),
\qquad
g_* =\frac{\varepsilon}{2\pi C}+O(\varepsilon^2).
\]

The factor \(2\pi\) is half the unit two-sphere area. Assume \(C\neq0\), a real stable critical trajectory to this fixed point, and that induced lower-dimensional couplings have been treated consistently. If other nearly marginal primaries participate, the system must be enlarged to their coupling space.

On the unit sphere, analytic continuation of the integrated two-point function gives

\[
I_2(3-\varepsilon)
=2^{-4+2\varepsilon}\operatorname{Vol}(S^3)\operatorname{Vol}(S^2)
\frac{\Gamma(-3/2+\varepsilon)\Gamma(3/2)}{\Gamma(\varepsilon)}
=\frac{\pi^4}{3}\varepsilon+O(\varepsilon^2).
\]

Expanding \(-\log Z\), removing the local poles by the same coupling renormalization, and including the integrated three-point term yields, at \(g=O(\varepsilon)\),

\[
F(g)-F(0)
=\frac{\pi^4}{3}\left[-\frac{\varepsilon g^2}{2}
+\frac{2\pi Cg^3}{3}\right]+O(\varepsilon^4).
\]

Equivalently, the leading gradient relation in this unit-normalized operator convention is

\[
\frac{\partial F}{\partial g}=\frac{\pi^4}{3}\beta(g)+O(\varepsilon^3)
\quad\text{for }g=O(\varepsilon),
\]

and therefore

\[
\boxed{F_{\rm UV}-F_{\rm IR}
=\frac{\pi^2}{72C^2}\varepsilon^3+O(\varepsilon^4).}
\]

The sign is tied to a positive two-point norm, not to a local conserved boundary stress tensor. In several couplings the leading metric is \((\pi^4/3)C_{IJ}\), where \(C_{IJ}\) is the positive Gram matrix of the perturbing primaries. Its contraction with \(\beta^I\beta^J\) is nonnegative when parametrized toward increasing energy scale, yielding decreasing F toward the infrared at this order.

For the O(N) quartic, normalize the generalized free fields to \(\langle\phi_i(x)\phi_j(0)\rangle=\delta_{ij}|x|^{-2\Delta_-}\). Wick contraction of \(Q=:(\phi_i\phi_i)^2:\) gives

\[
C_{QQ}=8N(N+2),
\qquad C_{QQQ}=64N(N+2)(N+8).
\]

Hence for \(\mathcal O=Q/\sqrt{8N(N+2)}\),

\[
C^2=\frac{8(N+8)^2}{N(N+2)},
\]

which directly produces the boxed O(N) coefficient above.

## Hypercubic extension

The source's equation (53) supplies the additional endpoint value

\[
F_{H_N}-F_{\rm Gaussian}
=-\frac{\pi^2(N^2+N-2)}{15552N}\varepsilon^3+O(\varepsilon^4).
\]

For stable realizations of this fixed point, it supports Gaussian-to-hypercubic ordering. It also implies the algebraic comparison

\[
F_{O(N)}-F_{H_N}
=\frac{\pi^2(N+2)(N-4)^3}{15552N(N+8)^2}\varepsilon^3+O(\varepsilon^4).
\]

The latter is a comparison of endpoint expansions; the existence and direction of a connecting trajectory require a separate beta-function analysis, especially near \(N=4\), where the leading difference vanishes.

A concrete source discrepancy was noticed during extraction, so this note does not import its printed hypercubic beta function. Let \(K=2^{1-d}\pi^{-d/2}/\Gamma(d/2)\). Equation (51) prints \(\beta_c=-\varepsilon g_c+Kg_c(3g_c+4g_d)+\cdots\), whereas equation (52) gives \(Kg_c^*=\varepsilon(N-4)/(9N)\), \(Kg_d^*=\varepsilon/(3N)\). Substitution leaves \(\beta_c(g^*)=-2\varepsilon g_c^*/3+O(\varepsilon^3)\) rather than zero. This is likely a coefficient typo, but has not been corrected or broadly audited here. The O(N) leading coefficient above has its own normalization-independent derivation and is unaffected.

## Limitation

The small-\(\varepsilon\) expansion does not control arbitrary relevance, strong coupling, the long-range/short-range crossover, or all interactions allowed in the problem. No remainder bound proving the finite-\(\varepsilon\) sign was established. Conformal invariance, the endpoint vacuum and spectrum conditions, and the required Weyl-covariant renormalized functionals remain physical assumptions when identifying these perturbative models with the admissible class. These limitations prevent promoting the result to a solution of the full proposition.
