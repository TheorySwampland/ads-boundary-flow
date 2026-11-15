# AdS4 boundary free energy exploration

## Result

The proposition remains unresolved for its full admissible class. The exploration has obtained a conditional entropic proof route, an explicit canonical boundary-charge calculation, a regular canonical scalar entropy calculation throughout the alternate window, exact positive Gaussian families, and a classical sum rule excluding a simple counterexample mechanism. No admissible negative relative finite part has been found. The new derivations below remain subject to independent review.

Research date: 2026-11-15. The scope and normalization are those of [Physics Atlas 101](../input/101-ads4-boundary-f-inequality.md), under [ENTRY.md](../ENTRY.md), which was read in full. All original input files are preserved.

## Entropic route

The important calculation is that the bulk stress one-point term has exactly the coefficient needed to cancel between modular energy and endpoint entropy. This makes a comparison with the sphere functional plausible without asserting that the entropy itself equals minus the sphere free energy.

For a boundary-Poincare-invariant flow in Poincare AdS, write the Lorentzian stress expectation as

\[
\langle T^z{}_z\rangle=f(z),\qquad
\langle T^a{}_b\rangle=h(z)\delta^a_b.
\]

Conservation gives \(h=f-zf'/3\). The bulk stress contribution to the UV modular energy on the null cone of a boundary disk is

\[
H_\epsilon(R)=\frac{2\pi^2L^4}{3R}
\int_\epsilon^R dz\,\frac{f'(z)}{z}(R-z)^2.
\]

Its differential subtraction has the exact, finite limit

\[
\boxed{
(1-R\partial_R)H(R)
=-\frac{4\pi^2L^4}{3R}\int_0^R dz\,[f(z)-f_{\rm UV}].
}
\]

Consequently its IR limit is \(-V_4(f_{\rm IR}-f_{\rm UV})\), where \(V_4=4\pi^2L^4/3\). Only convergence of the stress profile is needed; neither integrability of the original ultraviolet modular integral nor a power-law infrared approach is required.

At an invariant endpoint, angular quantization with the inherited, unnormalized sewing prescription gives the formal relation

\[
s_B=-F_B-V_4f_B+Q_B+E_B.
\]

Here \(Q_B\) is a possible horizon charge from nonminimal coupling or stress improvement, and \(E_B\) is a possible asymptotic boundary contribution. The bulk energy coefficient follows directly in the round geodesic cutoff specified by the problem. Local scalar horizon terms also have the matching finite part: the regulated bifurcation surface has renormalized area \(-2\pi L^2\).

The outer-charge step has now been derived for nonminimal bulk scalars coupled to local boundary fields, including the \(\xi K\phi^2\) variational completion and intrinsic boundary curvature couplings. The canonical outer Hamiltonian equals the full surface metric-response charge before removing the cutoff. The mixed Ward identity then makes its relative real finite part vanish. A local mixed-metric-jet argument identifies the only possible finite bending correction with a dimension-one boundary-primary one-point function, which vanishes at an invariant endpoint. See [the canonical derivation](../work/canonical-boundary-charge.md) and [the scalar calculation](../work/scalar-boundary-charge.md).

Let \(D(R)\) be the null relative entropy and \(\mathcal C_D=(1-R\partial_R)D\). The known generic-AdS entropic argument supplies the direction \(D''(R)\geq0\), hence \(\mathcal C_D'\leq0\), when its canonical charge and regulator conditions hold. Local ultraviolet perimeter divergences are annihilated by both differential operators. This avoids imposing an artificial restriction \(\Delta<5/2\) on the initial perturbations.

If the full entropy and surface-charge limits match the inherited endpoint functionals, then

\[
\mathcal C_D(0)=0,\qquad
\mathcal C_D(\infty)=F_{\rm IR}-F_{\rm UV},
\]

which proves the desired sign. This last matching has not been established for every theory in the question. In particular, smooth sphere-functional convergence is not automatically a theorem about a renormalized regional entropy limit.

The new algebraic result [Faulkner, arXiv:2611.11920v1](https://arxiv.org/abs/2611.11920v1) supports a canonical convexity argument without choosing a Hilbert-stress improvement. It does not turn an everywhere-infinite relative entropy into a convex finite part. The outstanding ultraviolet step is convergence of localized relative-entropy deficits after the common exterior cancels; once that holds, the boundary-collar error vanishes for every strictly relevant perturbation. See [the algebraic QNEC route](../work/algebraic-qnec.md).

For the infrared step, [an exact local extraction formula](../work/infrared-locality.md) removes all finite-derivative local crossover contributions, even with slow endpoint tails. Transparent topological sewing also gives the correct entropy contribution, and a common ultraviolet annulus subtraction cancels from the endpoint difference. These results isolate the remaining question to the nonlocal regional entropy and inherited algebra, rather than an arbitrary local stress constant. See [global-sector matching](../work/global-sector-matching.md).

The full calculation and the remaining implications are in [the entropic bridge](../work/entropic-bridge.md), [ultraviolet subtraction](../work/entropic-uv.md), and [endpoint matching](../work/endpoint-matching.md).

## Canonical scalar entropy

The scalar provides a nontrivial diagnostic of the bridge. Let \(A(\nu)=F_--F_+\) be the determinant difference defined below. With the canonical angular algebra and common covariant subtraction, the finite entropy difference is

\[
s_--s_+=-A(\nu)+\frac{\nu^2-9/4}{4\nu}A'(\nu),
\qquad 0<\nu<1.
\]

It is independent of the split between bare mass and curvature coupling when the exact-AdS action and boundary prescription are held identical. The stress contribution and horizon improvement charge compensate that split. At the conformal effective mass,

\[
s_--s_+=-\frac1{12}-\frac{\zeta(3)}{8\pi^2}.
\]

An independent AdS-Rindler mode calculation gives a finite thermal density across \(\nu=1/2\); Fourier evaluation of its Bose-entropy integral yields the same formula for \(0<\nu<1\). Numerical integration supplies a supplementary check. For the input's \(\nu=3/4\),

\[
s_--s_+\simeq-0.1113659534091,
\]

whereas \(-A(3/4)\simeq-0.0423368179542\). The modular-energy term accounts for the difference. This explicitly demonstrates why the entropy alone cannot replace the target free energy.

The replica continuation in [Miyagawa, Shiba and Takayanagi, arXiv:1511.07194v3, equation 49](https://arxiv.org/html/1511.07194) has a pole at \(\nu=1/2\). That expression does not reproduce the canonical spectrum used here; its pole is not evidence against the endpoint inequality. The mode derivation, exact conformal check, and numerical comparison are preserved in [the scalar entropy diagnostic](../work/scalar-entropy-diagnostic.md).

## Exact Gaussian family

For a real free bulk scalar with \(m_{\rm eff}^2L^2=\nu^2-9/4\), \(0<\nu<1\), the positive alternate-to-standard double-trace flow has

\[
A(\nu)=F_--F_+
=\frac{\pi}{24}\int_0^\nu du\,u(1-4u^2)\tan(\pi u)>0.
\]

The apparent pole at \(u=1/2\) is removable. The integrand is positive throughout the interval. Moreover,

\[
0<A(\nu)<A(1)=F_{\rm scalar}
=\frac{\log2}{8}-\frac{3\zeta(3)}{16\pi^2}.
\]

The problem's nonconformal example gives

\[
\Delta F=A(3/4)=0.0423368179542095764\ldots.
\]

The stable Gaussian flow from standard quantization plus a local free boundary scalar to alternate quantization has instead \(\Delta F=F_{\rm scalar}-A(\nu)>0\). Thus reversing the bulk quantization does not violate the inequality when the ultraviolet scalar is retained. For equal-mass bulk scalars, a positive semidefinite quadratic coupling of rank \(r\) gives exactly \(rA(\nu)\). An unequal-mass rank-filtration extension is also derived, with its endpoint determinant-limit qualification recorded explicitly.

See [the Gaussian derivation](../work/gaussian-route.md). The reproducible command is

```sh
uv run research/ads4-boundary-f-inequality/work/gaussian-check.py
```

The 50-digit quadrature reproduces the two analytic special values at \(\nu=1/2\) and \(\nu=1\) to approximately \(10^{-52}\). Numerical evidence is supplementary; the sign follows analytically.

## Classical obstruction to a counterexample

For a regular radial scalar saddle with positive target metric and fixed two-derivative bulk action, put \(t=\log z\). Its mechanical energy satisfies

\[
\frac{d}{dt}\left(\frac12G_{ij}\dot\phi^i\dot\phi^j-L^2V\right)
=3G_{ij}\dot\phi^i\dot\phi^j.
\]

If the endpoint saddles are constant and have no additional finite boundary action contribution, this yields

\[
\Delta F_{\rm cl}
=\frac{4\pi^2L^2}{g^2}
\int dt\,G_{ij}\dot\phi^i\dot\phi^j\geq0.
\]

Arbitrary tuning of endpoint potential densities therefore does not supply a negative classical example with such an interpolation. The statement is conditional on the regular saddle and the specified boundary action; it is not a quantum theorem or a construction of a UV-complete interacting datum. An analytic profile and the exact cutoff volume are given in [the counterexample route](../work/counterexample-route.md).

## Interacting direction

Long-range scalar models furnish non-Gaussian boundary flows for free massive AdS scalars. A newly located primary reference, [Benfatto and Zanusso, arXiv:2605.21326v3](https://arxiv.org/abs/2605.21326v3), provides perturbative sphere-free-energy and gradient-function matching. In its weakly relevant three-dimensional \(O(N)\) family,

\[
\nu=\frac{3+\varepsilon}{4},\qquad
\Delta F=\frac{\pi^2N(N+2)}{576(N+8)^2}\varepsilon^3+O(\varepsilon^4).
\]

This is positive for sufficiently small positive \(\varepsilon\) at fixed finite \(N\), within perturbation theory. It supplies an interacting test, rather than a nonperturbative proof. See [the short-flow route](../work/short-flow-route.md) for normalization and scope.

The current primary record of [Bason et al., arXiv:2512.18392](https://arxiv.org/abs/2512.18392) still lists v1 and treats the higher-dimensional result as a conjecture. The newer [local-subtraction study, arXiv:2608.02447v3](https://arxiv.org/abs/2608.02447v3), concerns monotonicity of off-critical sphere functions with ordered endpoints; its obstruction does not refute this endpoint proposition. These are targeted source checks, not an exhaustive literature-absence claim.

## Next step

The highest-value continuation is now a regional entropy-convergence argument: localized relative-entropy deficits must survive removal of the asymptotic boundary regulator, and the nonlocal infrared entropy remainder must match the inherited endpoint. The radial stress term, local scalar outer charge, local horizon/crossover terms, and transparent topological factors have explicit treatments. The outstanding question is whether the input's endpoint covariance and sewing hypotheses imply the required regional convergence for the full class, including inseparably coupled gauge and global sectors.

If that implication cannot be proved, a useful narrower theorem should state the additional hypotheses explicitly while the original full-class problem remains open. Counterexample work should focus on controlled interacting quantum boundary systems; the elementary Gaussian, vacuum-energy, and normalization mechanisms examined here do not provide one.
