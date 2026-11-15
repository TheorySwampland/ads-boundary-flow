# Gaussian route

## Status

The endpoint inequality holds exactly for the ordinary positive scalar double-trace family throughout the unitary alternate window. It also holds for the Gaussian flow which converts standard to alternate quantization by absorbing a local boundary scalar. Positive semidefinite matrices of nonderivative quadratic couplings admit a useful reduction to the single-field result, described below. These results constrain simple counterexample searches; they do not establish the proposition for interacting boundary systems.

This note was developed on 2026-11-15. The single-field determinant is an established result, while the matrix organization below is a derivation for this exploration and has not received independent review.

## Scalar determinant

Consider one real free bulk scalar with fixed effective mass

\[
m_{\mathrm{eff}}^2L^2=\nu^2-\frac94,
\qquad 0<\nu<1,
\qquad \Delta_\pm=\frac32\pm\nu.
\]

The positive deformation \(f\widehat O_-^2/2\), with \(f>0\), takes alternate to standard boundary conditions. Set

\[
A(\nu):=F_--F_+
=\frac{\pi}{24}\int_0^\nu du\,u(1-4u^2)\tan(\pi u).
\]

The normalization is the real relative finite part used by the problem, rather than either absolute bulk partition function. The common bulk subtraction cancels. In [Bason et al., arXiv:2512.18392v1](https://arxiv.org/abs/2512.18392v1), the free-scalar table gives the derivative of each branch as \(-\pi\nu(1-4\nu^2)\tan(\pi\nu)/48\), so the alternate-minus-standard difference has the factor above. See the [local source](../input/arxiv-2512.18392v1/source/DraftPRL.tex), lines 475–486. The same determinant follows from the boundary kernel in [Giombi–Klebanov, arXiv:1409.1937v4, Section 3](https://arxiv.org/html/1409.1937v4).

There is no pole at \(\nu=1/2\):

\[
\lim_{\nu\to1/2}A'(\nu)=\frac1{12}.
\]

For \(0<\nu<1/2\), both \(1-4\nu^2\) and \(\tan\pi\nu\) are positive. For \(1/2<\nu<1\), both are negative. Consequently

\[
A'(\nu)>0\quad(0<\nu<1),\qquad A(0)=0,
\]

and therefore \(A(\nu)>0\) for every nontrivial flow in this family. Useful exact limits are

\[
A(1/2)=\frac{\zeta(3)}{8\pi^2},
\qquad
A(1)=\frac{\log2}{8}-\frac{3\zeta(3)}{16\pi^2}
=F_{\text{free scalar in 3d}}.
\]

The point \(\nu=0\) would make the initial double trace marginal and is excluded by the problem. The value at \(\nu=1\) is a useful continuous limit; it is not claimed here as an ordinary bulk alternate boundary condition without its endpoint subtleties.

| \(\nu\) | \(A(\nu)\) | \(F_{\rm scalar}-A(\nu)\) |
| --- | --- | --- |
| 0.25 | 0.00208417689666755 | 0.0617228778795307 |
| 0.5 | 0.0152242285291966 | 0.0485828262470016 |
| 0.75 | 0.0423368179542096 | 0.0214702368219886 |
| 0.9 | 0.0589500284256978 | 0.00485702635050036 |

The input's explicit nonconformal example \(\nu=3/4\) thus has \(\Delta F=0.0423368179542096\). The code [gaussian-check.py](gaussian-check.py) evaluates the integral at 50-digit working precision and compares the two analytic special values. Run it with `uv run research/ads4-boundary-f-inequality/work/gaussian-check.py` from the repository root.

## Boundary scalar conversion

The direction of the quantization change alone does not classify an RG flow. Add a local three-dimensional free scalar \(\chi\), with the conformal curvature coupling on the sphere, to the standard bulk boundary condition. The perturbation

\[
g\int d^3x\,\chi\widehat O_+
\]

has dimension \(2+\nu<3\), so it is relevant throughout \(0<\nu<1\). Boundary mass/contact terms are tuned to the critical Gaussian trajectory; the proposition permits all induced boundary couplings.

One can define the joint theory by setting the leading bulk boundary value \(\alpha=g\chi\) and integrating over \(\chi\). This is a local bulk plus local boundary realization, even though its effective boundary action is nonlocal. To fix a potential sign error, the regular bulk solution in the flat boundary frame obeys

\[
\frac{\beta(p)}{\alpha(p)}
=2^{-2\nu}\frac{\Gamma(-\nu)}{\Gamma(\nu)}|p|^{2\nu}<0.
\]

With outward-normal conventions such that the renormalized on-shell action is \(-\nu\int\alpha\beta\), integrating out the bulk gives

\[
S_{\rm eff}[\chi]
=\frac12\int\frac{d^3p}{(2\pi)^3}\,
\chi(-p)\left[p^2+c_\nu g^2|p|^{2\nu}\right]\chi(p),
\qquad
c_\nu=-2\nu\,2^{-2\nu}\frac{\Gamma(-\nu)}{\Gamma(\nu)}>0.
\]

Thus the trajectory is stable. The momentum-space, contact-subtracted two-point distribution of \(\widehat O_+\) has a negative nonlocal coefficient for this range; treating that coefficient as a positive ordinary covariance would give the wrong sign for the induced action. Reflection positivity of the separated-point correlator is compatible with this distributional sign.

On the unit \(S^3\), the fractional conformal kernel has positive eigenvalues proportional to

\[
k_{\nu,\ell}=\frac{\Gamma(\ell+3/2+\nu)}{\Gamma(\ell+3/2-\nu)},
\qquad d_\ell=(\ell+1)^2.
\]

The local conformal kernel is \(k_{1,\ell}=(\ell+1/2)(\ell+3/2)\). The quadratic sphere action is a positive sum of these two kernels. In the infrared, the \(|p|^{2\nu}\) term dominates the \(p^2\) term, making \(\chi\) the alternate-quantization boundary field. There is no additional decoupled scalar in the IR. The endpoint comparison is therefore

\[
(+,\chi_{\rm free})\longrightarrow(-),
\qquad
\Delta F=F_{\rm scalar}-A(\nu)>0.
\]

The inequality follows immediately from the strict increase of \(A\) and its limit \(A(1)=F_{\rm scalar}\). This explicitly checks an admissible flow involving additional local boundary fields, and shows why a naive reverse double-trace counterexample omitting the ultraviolet scalar's partition function fails.

## Positive quadratic matrix

Take \(n\) independent real bulk scalars, initially all in alternate quantization, with \(0<\nu_i<1\), and perturb by

\[
\frac12\int d^3x\,\widehat O_i f_{ij}\widehat O_j,
\qquad f=f^T\succeq0.
\]

Every nonzero matrix entry couples a relevant scalar operator: \(\Delta_i+\Delta_j=3-\nu_i-\nu_j<3\). Dimensional factors in \(f\) are understood relative to a fixed normalization scale. Its positive semidefiniteness is the stability condition for this purely quadratic, nonderivative class on the flat boundary; a negative eigenvalue gives a negative direction as \(p\to0\), since every bare inverse propagator tends to zero.

For equal \(\nu_i=\nu\), an orthogonal rotation diagonalizes the complete Gaussian problem. If \(r=\operatorname{rank}f\), exactly \(r\) combinations flow to standard quantization and

\[
\Delta F=rA(\nu)>0\quad(r>0).
\]

Unequal masses admit a broader reduction. Let \(g_{i,\ell}>0\) denote the alternate covariance eigenvalue on the unit sphere, so

\[
g_{i,\ell}=b_i\frac{\Gamma(\ell+3/2-\nu_i)}{\Gamma(\ell+3/2+\nu_i)},\qquad b_i>0.
\]

On a sphere of radius \(R\), the exact Gaussian determinant for each harmonic is

\[
D_\ell(R)=\det\left(I+\operatorname{diag}(R^{2\nu_i}g_{i,\ell})f\right)
=\sum_{S\subset\{1,\ldots,n\}}\det(f_{SS})R^{2\sum_{i\in S}\nu_i}\prod_{i\in S}g_{i,\ell}.
\]

All coefficients are nonnegative. Write \(f=C^TC\). A principal minor is positive exactly when the corresponding columns of \(C\) are linearly independent. Since all weights \(\nu_i\) are positive, the dominant terms as \(R\to\infty\) are bases of the column space maximizing \(\sum\nu_i\).

Their weight multiset is fixed by the descending rank filtration: for each distinct weight \(w\), the number of selected columns with that weight is

\[
r_{\geq w}-r_{>w},
\qquad
r_{\geq w}=\operatorname{rank}\{C_i:\nu_i\geq w\}.
\]

To see this, process columns in decreasing weight and keep a column whenever it increases the span. An independent set contained in the processed span always extends to a basis, and replacing a heavier available independent column by a lighter one cannot maximize total weight. This greedy construction fixes the number retained at each weight. Tied maximal bases consequently have the same product of spectral functions, differing only in an \(\ell\)-independent positive coefficient. The leading determinant is thus a constant times a product of \(r\) ordinary alternate covariance kernels.

At the conformal IR endpoint, this identifies the switched quantizations. The harmonic-independent coefficient contributes only a local normalization; on \(S^3\), the covariantly subtracted trace of the identity has no real universal constant. Equivalently, the spectral convention gives \(\sum_{\ell\geq0}(\ell+1)^2=\zeta(-2)=0\). Applying the endpoint determinant prescription yields

\[
\Delta F=\sum_w(r_{\geq w}-r_{>w})A(w)\geq0.
\]

For example, a rank-one positive mass for \(\widehat O_1+\widehat O_2\), with \(\nu_1<\nu_2\), switches the \(\nu_2\) quantization at the IR endpoint and leaves the \(\nu_1\) alternate mode. The drop is \(A(\nu_2)\), rather than an arbitrary signed difference of the two scalar drops.

This matrix argument uses the conformal Gaussian endpoint functional with its usual local subtraction. The pointwise large-\(R\) determinant expansion alone does not license interchanging the endpoint limit with the divergent harmonic sum. The endpoint identification plus the absence of a permitted real local sphere constant is what supplies that last step. A rigorous uniform determinant-asymptotic theorem has not been developed here. Accordingly, the equal-mass diagonal family is fully reduced to established scalar determinants, while the unequal-mass formula is a well-supported Gaussian endpoint derivation with this technical qualification.

## Scope

The arguments do not cover derivative quadratic deformations, fermion mixing, finite-coupling marginal boundary conditions, nonlinear boundary potentials, interacting local boundary fields, or non-Gaussian bulk QFT. They also do not show monotonicity of an off-critical sphere function. No evidence for a counterexample was obtained in these families.

The directly useful result for further exploration is the bounded scalar determinant contribution

\[
0<A(\nu)<F_{\rm scalar}\quad(0<\nu<1).
\]

Any proposed mechanism that replaces one local scalar by an alternate bulk boundary mode must overcome this exact ordering through an interaction or a genuinely different sector.
