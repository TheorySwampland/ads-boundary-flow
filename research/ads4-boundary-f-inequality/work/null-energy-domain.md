# Null energy domain

## Result

Ordinary convergence of the radial stress profile, which suffices for the endpoint modular-energy constant, does not ensure finite energy for a complete null-translation generator. The distinction is visible in the admissible Gaussian double-trace family: for \(0<\nu<1/2\), the bulk energy integral along the full Poincare branch diverges at its infrared end. The \(\nu=1/2\) case has a cancellation and must not be classified as a logarithmic divergence by exponent counting alone.

This is not an averaged-null-energy counterexample and is not a failure of the F inequality. The Poincare branch is not the whole global horizon, and a purification used by the entropic proof need not preserve its continuation beyond the region of interest. The calculation supplies a concrete reason why the actual flowing vacuum cannot automatically be used as a finite-energy representative in the algebraic approximation argument.

## Affine energy weight

Use

\[
ds^2=\frac{L^2}{z^2}(dz^2-dt^2+d\boldsymbol x^2),
\quad r^2=z^2+|\boldsymbol x|^2,
\quad t=r-R,
\quad z=r\sin\theta.
\]

For a boundary-Poincare-invariant expectation write

\[
T^z{}_z=P(z),\qquad T^a{}_b=H(z)\delta^a_b,
\qquad H=P-\frac z3P'.
\]

The coordinate null vector \(k=\partial_r\) on the cone obeys

\[
T_{kk}=\frac{L^2z}{3r^2}P'(z).
\]

An affine parameter at fixed \(\theta\) is

\[
v=v_0-\frac{L^2}{r\sin^2\theta},
\qquad
\frac{dr}{dv}=\frac{r^2\sin^2\theta}{L^2}.
\]

Consequently,

\[
T_{vv}=\frac{z^3\sin^2\theta}{3L^2}P'(z),
\qquad
dv=\frac{L^2}{\sin\theta\,z^2}dz,
\]

and the full positive-\(r\) branch gives

\[
\boxed{\int_{-\infty}^{v_0}dv\,T_{vv}
=\frac{\sin\theta}{3}\int_0^\infty dz\,zP'(z).}
\]

A smooth nonnegative transverse profile supported away from the conformal boundary multiplies this radial integral by a finite positive angular factor. It does not remove an infrared divergence in the affine direction.

This weight differs from the exact endpoint extraction already established in [entropic-uv.md](entropic-uv.md):

\[
(1-R\partial_R)\Delta K_{\rm bulk}(R)
=-\frac{V_4}{R}\int_0^R dz\,[P(z)-P_{\rm UV}].
\]

Bounded endpoint convergence is enough for this Cesaro mean. If \(P(z)-P_{\rm IR}\sim b z^{-\omega}\) with \(b\ne0\), the complete-branch affine integral instead requires \(\omega>1\) at infinity. The endpoint finite part can therefore exist when this stronger energy integral does not.

## Gaussian mixed propagator

Take a minimally coupled real scalar with \(m_{\rm eff}^2L^2=\nu^2-9/4\), \(0<\nu<1\). Denote the positive double-trace scale by \(\kappa\), of dimension \(2\nu\); constant positive normalization factors in its relation to the boundary coupling are absorbed into \(\kappa\).

The regular Poincare radial solutions are \(z^{3/2}I_\nu(pz)\) and \(z^{3/2}K_\nu(pz)\). The identity

\[
I_{-\nu}(x)-I_\nu(x)=\frac{2\sin\pi\nu}{\pi}K_\nu(x)
\]

gives the alternate-minus-standard Green function. Imposing the positive mixed boundary condition multiplies its homogeneous \(K_\nu K_\nu\) term by \(p^{2\nu}/(p^{2\nu}+\kappa)\). Hence the finite coincident difference from the IR standard endpoint is

\[
v_\kappa(z)-v_+
=\frac{\sin\pi\nu}{\pi^3L^2}
\int_0^\infty dq\,q^2K_\nu(q)^2
\frac{q^{2\nu}}{q^{2\nu}+\kappa z^{2\nu}}.
\]

This follows from the usual mixed-boundary Gaussian resolvent underlying [gaussian-route.md](gaussian-route.md); it keeps the same bulk theory and changes only its boundary coupling. The integral is positive and converges at zero and infinity throughout the alternate window.

At large \(z\), its leading expansion is

\[
v_\kappa(z)-v_+
=\frac{B_\nu}{\kappa z^{2\nu}}+O(z^{-4\nu}),
\qquad
B_\nu=\frac{\sin\pi\nu}{\pi^3L^2}
\int_0^\infty dq\,q^{2+2\nu}K_\nu(q)^2>0.
\]

Exponential decay of \(K_\nu\) bounds the large-momentum remainder; the extra powers of \(q^{2\nu}\) improve the small-momentum integral. This expansion is safe at the IR endpoint. A naive analogous expansion at the UV endpoint has different small-momentum restrictions and is not used here.

## Stress tail and the exceptional conformal point

For minimal coupling, the state-independent contact terms cancel between the mixed state and its fixed-point reference. The local equation of motion gives

\[
T^\mu{}_\mu=-\frac12\Box v-m_{\rm eff}^2v,
\qquad
\Box z^{-\omega}=\frac{\omega(\omega+3)}{L^2}z^{-\omega}.
\]

Since the trace is also \(4P-zP'\), an IR tail \(\delta v\propto z^{-\omega}\) yields

\[
\delta P
=-\frac{\frac12\omega(\omega+3)+\nu^2-9/4}
{(4+\omega)L^2}\,\delta v.
\]

The homogeneous solution \(P\propto z^4\) is excluded by the assumed invariant IR endpoint. Substituting the leading Gaussian exponent \(\omega=2\nu\) gives

\[
\boxed{
P_\kappa(z)-P_+
=-\frac{3(\nu-1/2)(\nu+3/2)}{2(\nu+2)L^2}
\frac{B_\nu}{\kappa z^{2\nu}}+O(z^{-4\nu}).
}
\]

For \(0<\nu<1/2\), the leading coefficient is positive and \(zP'(z)\) has a negative nonintegrable tail proportional to \(-z^{-2\nu}\). For \(1/2<\nu<1\), the leading tail is integrable.

At \(\nu=1/2\), the leading stress coefficient vanishes. The explicit Bessel function gives

\[
v_\kappa(z)-v_+
=\frac{1}{8\pi^2L^2\kappa z}
-\frac{3}{16\pi^2L^2\kappa^2z^2}+O(z^{-3}).
\]

The \(z^{-1}\) term drops out of \(4P-zP'\), and the leading pressure correction is

\[
P_\kappa(z)-P_+
=\frac{3}{32\pi^2L^4\kappa^2z^2}+O(z^{-3}).
\]

Thus this point has no logarithmic infrared divergence in the bulk affine integral. Curvature improvements redistribute the bulk expression and surface charges; they cannot be used to redefine the full canonical generator while dropping the corresponding edge terms.

## Consequence for the approximation route

The calculation separates three questions.

* The endpoint modular finite part exists and has the desired stress coefficient throughout \(0<\nu<1\).
* The actual mixed-boundary state need not have a finite bulk affine-energy integral on the entire Poincare branch, even with a compact transverse profile.
* The entropy comparison on a spherical region only uses its appropriate null Cauchy segment. A purification can change the continuation outside that region, so the preceding divergence does not prove that the infimum of purification energies is infinite.

The useful next construction would extend the state from the relevant cut algebra to a finite-energy representative while controlling the gluing energy and preserving its correlations with the unchanged exterior. It is stronger than merely observing that the stress is finite on compact bulk regions. The [localized-deficit route](localized-entropy-deficit.md) describes how an appropriate energy-form approximation would pass the sign once such an extension is available.

This is a sufficient-mechanism investigation. The authoritative problem already accepts generic-AdS entropic irreversibility as a baseline; the branch calculation does not refute that result or replace it with a new admissibility restriction.
