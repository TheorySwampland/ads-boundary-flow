# Infrared entropy locality

## Result

All finite-derivative local contributions on the AdS disk horizon have an exact endpoint extraction formula. Their ultraviolet and crossover dependence cannot leave an extra real constant after applying \(1-R\partial_R\), provided their local one-point coefficients approach the invariant infrared values. No power-law rate is needed. This closes the local part of the entropy-matching problem, but does not by itself control the nonlocal entropy functional.

The distinction matters for the original proposition. The [canonical charge calculation](canonical-boundary-charge.md) now handles local outer energy and curvature completions in a substantial action-based class. The [global-sector calculation](global-sector-matching.md) handles transparent topological sewing and common ultraviolet topological subtractions. The missing infrared statement concerns the remaining regional entropy, with the same inherited algebra and regulator.

## Exact local extraction

On the horizon hemisphere \(z^2+r^2=R^2\), the induced area is

\[
dA=2\pi L^2R\frac{dz}{z^2}.
\]

Consider a local, parity-even, finite-derivative surface functional whose expectation can be organized as

\[
\mathcal L_\epsilon(R)
=2\pi L^2\sum_{n=0}^{N}
R^{1-2n}\int_\epsilon^R dz\,z^{2n-2}a_n(z).
\]

The coefficients contain the local operator expectations, bulk couplings, and any proper-length regulator dependence. The factors \((z/R)^{2n}\) describe the orientation of the hemisphere relative to the radial flow. This representation applies to the local scalar horizon charge and to the polynomial tensor contractions discussed in [the entropic bridge](entropic-bridge.md). It is a statement about this local class, not a representation of arbitrary entropy as a local integral.

For each term put

\[
J_n(R)=R^{1-2n}\int_\epsilon^R dz\,z^{2n-2}a_n(z).
\]

Differentiation at fixed \(\epsilon\) gives the exact identity

\[
\boxed{(1-R\partial_R)J_n(R)=2nJ_n(R)-a_n(R).}
\]

For \(n=0\), the result is simply \(-a_0(R)\). Every lower-end divergence lies in the linear-in-\(R\) term and disappears without choosing a finite constant. For \(n\geq1\), if \(a_n(z)\to a_{n,\infty}\) and the lower-end integral has the stated local subtraction, weighted Cesaro convergence gives

\[
J_n(R)\longrightarrow\frac{a_{n,\infty}}{2n-1},
\qquad
(1-R\partial_R)J_n(R)
\longrightarrow\frac{a_{n,\infty}}{2n-1}.
\]

At an AdS-invariant endpoint the anisotropic coefficients vanish: \(a_{n,\infty}=0\) for \(n\geq1\). The only remaining constant is therefore

\[
\lim_{R\to\infty}(1-R\partial_R)\mathcal L(R)
=-2\pi L^2 a_{0,\rm IR}.
\]

This is exactly the invariant density times the round-cutoff finite horizon area. Subtracting the IR endpoint from the flow sets every limiting coefficient to zero, so the same calculation proves

\[
\lim_{R\to\infty}(1-R\partial_R)
\bigl[\mathcal L_{\rm flow}(R)-\mathcal L_{\rm IR}(R)\bigr]=0.
\]

Bounded endpoint convergence suffices for the Cesaro step. Logarithmic infrared tails are included. Any local proper-length divergences must first be compared and renormalized in the common bulk regulator; the calculation does not authorize reversing the order of limits in the input.

## Crossover contribution on the boundary circle

A local contribution concentrated in a finite crossover layer can also be organized on the boundary entangling circle. With a complement-symmetric geometric prescription its derivative expansion has the form

\[
S_{\rm collar}(R)=b_0R+\frac{b_2}{R}+\frac{b_4}{R^3}+\cdots.
\]

A candidate constant \(\int ds\,k\) is odd under reversing the normal of the circle and is forbidden by purity/complement symmetry. The perimeter term is annihilated by \(1-R\partial_R\); all displayed higher terms vanish as \(R\to\infty\).

The analogous flat-space mutual-information argument is given in [Casini, Huerta, Myers and Yale, arXiv:1506.06195, Sections 2.3 and 3](https://arxiv.org/pdf/1506.06195). Its symmetric framing prevents short-distance geometry from generating a constant. Here the explicit hemisphere integral establishes the corresponding conclusion for local radial densities. Extending the argument to a general nonlocal AdS entropy remainder requires more than the derivative expansion itself.

## Perturbative infrared neighborhood

There is a controlled formal setting in which the remaining matching can be checked order by order. Suppose the infrared effective description consists of the full specified endpoint plus local irrelevant boundary perturbations of dimensions \(3+\omega_i\), \(\omega_i>0\), with a valid renormalized conformal-perturbation expansion for the angular density operator. At order \(\mathbf n\), a nonlocal dimensionless term then scales as

\[
\prod_i u_i^{n_i}\,R^{-\sum_i n_i\omega_i}
\sum_{j=0}^{J}c_j(\log R)^j.
\]

Its value and its \(1-R\partial_R\) image vanish at large \(R\). Short-distance collision terms are local and are covered by the preceding extraction. For marginally irrelevant parameters the analogous conclusion follows if the renormalized remainder is continuous in the running parameters and its beta-weighted derivative vanishes as they approach zero.

These are sufficient perturbative conditions. The input does not explicitly posit a uniform expansion of the angular density operator, and no nonperturbative remainder estimate follows just from writing the series. Dangerously irrelevant effects or changes in the regional algebra must not be discarded under the name of an irrelevant perturbation. Inherited topological factors belong to the full endpoint and are treated separately in [global-sector-matching.md](global-sector-matching.md).

## Convexity removes a derivative-limit assumption

One need not independently assume convergence of \(R D'(R)\) once a constant asymptotic of the relative entropy is established. Let a finite, perimeter-subtracted relative entropy \(D\) be convex for large \(R\), and suppose

\[
D(R)=aR+c+o(1).
\]

Set \(e(R)=D(R)-aR-c\). Then \(e\) is convex and tends to zero. Convexity forces \(e'\leq0\) at sufficiently large radii and

\[
0\leq-R e'(R)
\leq2\bigl[e(R/2)-e(R)\bigr]\longrightarrow0,
\]

with one-sided derivatives used if necessary. Hence

\[
(1-R\partial_R)D(R)\longrightarrow c.
\]

Thus the endpoint proof can be formulated using the constant remainder itself, rather than requiring a separate derivative asymptotic. This elementary fact does not supply the constant \(c\); it only shows that convexity makes that limit sufficient.

## Precise remaining statement

After the common bulk regulator, local horizon terms, boundary collar terms, and inherited topological factor have been treated, write the entropy difference as

\[
S_{\rm flow}(R)-S_{\rm IR}(R)
=\mathcal L_{\rm flow}(R)-\mathcal L_{\rm IR}(R)
+S_{\rm collar}(R)+\mathcal N(R).
\]

A sufficient remaining estimate is

\[
\lim_{R\to\infty}(1-R\partial_R)\mathcal N(R)=0,
\]

or a constant asymptotic for the full convex relative entropy that implies the same endpoint identification. The question is whether full endpoint source-functional and sewing convergence guarantees this regional entropy estimate for every admissible joint theory. Local correlator convergence, a local counterterm classification, and a formal irrelevant-operator series do not separately establish it.

This formulation removes local crossover memory, slow local stress tails, and a separate derivative-limit assumption from the list of obstacles. It leaves a definite nonlocal entropy-convergence question, rather than an unspecified stress or geometric constant.
