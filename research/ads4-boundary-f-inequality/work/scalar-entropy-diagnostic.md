# Scalar entropy diagnostic

## Result

The canonical entropy difference between alternate and standard scalar boundary conditions is finite throughout \(0<\nu<1\). In particular it is finite at \(\nu=1/2\) and at the problem's nonconformal example \(\nu=3/4\). The exact Rindler scattering calculation below supplies a positive relative thermal density of states and agrees with the endpoint relation

\[
\boxed{\Delta S^{\rm can}_{-+}
=-A(\nu)+\frac{\nu^2-9/4}{4\nu}A'(\nu),
\qquad A(\nu)=F_--F_+.}
\]

Here \(\Delta S^{\rm can}_{-+}\) is the finite part for the round-cutoff hemisphere, not its positive area-density coefficient. The renormalized area of its unit-radius \(H^2\) horizon is \(-2\pi\). The derivative term is essential; canonical entropy is not simply \(-A\).

This diagnostic was developed on 2026-11-15. It is an analytical scalar-model result, derived both by evaluating the canonical spectral integral and by the scalar stress/charge identity. It remains pending external review and does not prove the corresponding bridge for an arbitrary interacting bulk theory. The general charge/sewing assumptions remain those recorded in the parent exploration.

## Older continuation

[Miyagawa–Shiba–Takayanagi, arXiv:1511.07194v3](https://arxiv.org/html/1511.07194v3), equation (49), obtains a planar entropy difference proportional to \(-\int_0^\nu u\tan(\pi u)du\). It diverges at \(\nu=1/2\). Section 3.2 explicitly notes that the zero-momentum Green-function derivation is not applicable in its low-dimensional cases, and footnote 2 speculates about a replica transition. That formula cannot be used as the canonical angular entropy in the present scalar model. Its small-\(\nu\) behavior begins at cubic order, whereas the direct canonical answer has a linear term. The discrepancy therefore precedes the pole.

The problematic trace projects the two rotated Poincare momenta to zero before integrating the remaining boundary momentum. Alternate Green functions behave as \(p^{-2\nu}\); the resulting one-dimensional integral is infrared divergent when \(\nu\geq1/2\). This is a failure of that interchange/continuation, rather than evidence that the original unitary scalar has no reduced state. The canonical scattering problem retains the boundary-condition spectral shift and is regular. A complete reconciliation of the older orbifold trace, its regulator, and the alternate domain variation has not been carried out here.

[Sugishita, arXiv:1608.00305v3](https://arxiv.org/html/1608.00305v3), Section 2, provides the corresponding topological-black-hole and modular-Hamiltonian formulation. Its explicit closed entropy calculations concentrate on odd bulk dimensions, so it does not by itself supply the AdS4 datum used below.

## Canonical radial problem

Use the AdS Rindler metric

\[
ds^2=L^2\left[-(r^2-1)dt^2+\frac{dr^2}{r^2-1}+r^2ds^2_{H^2}\right],
\qquad r\geq1.
\]

The vacuum restricted to the wedge is thermal at dimensionless inverse temperature \(\beta=2\pi\). Put \(r=\coth u\), with \(u=0\) at the conformal boundary and \(u\to\infty\) at the horizon. After the scalar field redefinition that removes the optical measure, the radial equation is

\[
\left[-\partial_u^2+
\frac{\nu^2-1/4}{\sinh^2u}
+\frac{k^2+1/4}{\cosh^2u}\right]\psi
=\omega^2\psi.
\]

The transverse harmonics satisfy \(-\nabla^2_{H^2}Y_k=(k^2+1/4)Y_k\), with Plancherel measure \(k\tanh(\pi k)/(2\pi)\) per unit \(H^2\) volume. The two boundary domains are \(\psi\sim u^{1/2\pm\nu}\). Both are allowed for \(0<\nu<1\).

For a direct scattering derivation set \(y=r^{-2}\), choose \(\Delta=3/2\pm\nu\), and write the bulk radial mode as

\[
R(y)=y^{\Delta/2}(1-y)^{-i\omega/2}
{}_2F_1(a,b;c;y),
\]

\[
a=\frac{1\pm\nu-i\omega+ik}{2},
\quad b=\frac{1\pm\nu-i\omega-ik}{2},
\quad c=1\pm\nu.
\]

Continuation to the horizon gives the outgoing-to-incoming reflection amplitude, up to a common phase,

\[
\mathcal R_\pm(\omega,k)
=\frac{\Gamma(i\omega)}{\Gamma(-i\omega)}
\frac{\Gamma((1\pm\nu-i\omega+ik)/2)
\Gamma((1\pm\nu-i\omega-ik)/2)}
{\Gamma((1\pm\nu+i\omega+ik)/2)
\Gamma((1\pm\nu+i\omega-ik)/2)}.
\]

A common horizon box gives the relative density

\[
\delta\rho_\nu(\omega,k)
=\frac{1}{2\pi}\partial_\omega\arg
\frac{\mathcal R_-}{\mathcal R_+}.
\]

The digamma reflection identity evaluates it without an alternate analytic continuation of the final entropy:

\[
\boxed{\delta\rho_\nu(\omega,k)=\frac{\sin\pi\nu}{2}
\left[\frac1{\cosh\pi(k-\omega)+\cos\pi\nu}
+\frac1{\cosh\pi(k+\omega)+\cos\pi\nu}\right].}
\]

It is positive, smooth for every \(0<\nu<1\), and decays exponentially in \(k\) at fixed \(\omega\). No pole develops at \(\nu=1/2\).

## Integrated density

Integrating the transverse spectrum gives

\[
g_\nu(\omega)=\int_0^\infty\frac{dk}{2\pi}
k\tanh(\pi k)\,\delta\rho_\nu(\omega,k).
\]

This convolution has the closed form

\[
\boxed{g_\nu(\omega)=
\frac{2\nu\omega\sinh(2\pi\omega)
+(\omega^2+1/4-\nu^2)\sin(2\pi\nu)}
{4\pi[\cosh(2\pi\omega)+\cos(2\pi\nu)]}.}
\]

One derivation uses \(K_\nu(x)=\sin(\pi\nu)/(2[\cosh(\pi x)+\cos(\pi\nu)])\) and the even function \(f(k)=k\tanh(\pi k)\). With Fourier convention \(\widetilde f(q)=\int dk\,e^{-iqk}f(k)\),

\[
\widetilde K_\nu(q)=\frac{\sinh(\nu q)}{\sinh q},
\qquad
\widetilde f(q)=-\frac12\operatorname{csch}(q/2)\operatorname{coth}(q/2),
\]

where the latter is interpreted as a tempered distribution. Therefore

\[
\widetilde g_\nu(q)=-\frac1{8\pi}\frac{\sinh(\nu q)}{\sinh^3(q/2)}.
\]

The inverse transform follows by residues at \(q=2\pi i n\), with the finite-part prescription at zero inherited from the convolution. For \(\omega>0\), the equivalent convergent series is

\[
g_\nu(\omega)=\frac{\nu\omega}{2\pi}
+\frac1{2\pi}\sum_{n=1}^{\infty}(-1)^ne^{-2\pi n\omega}
\left[(\nu^2-\omega^2-1/4)\sin(2\pi n\nu)
+2\nu\omega\cos(2\pi n\nu)\right].
\]

The special limits are

\[
g_{1/2}(\omega)=\frac{\omega\coth(\pi\omega)}{4\pi},
\qquad
\lim_{\nu\uparrow1}g_\nu(\omega)=\frac{\omega\tanh(\pi\omega)}{2\pi}.
\]

The canonical entropy density and round-cutoff finite part are consequently

\[
s_\nu=\int_0^\infty d\omega\,g_\nu(\omega)
\left[\frac{2\pi\omega}{e^{2\pi\omega}-1}
-\log(1-e^{-2\pi\omega})\right]>0,
\qquad
\Delta S^{\rm can}_{-+}=-2\pi s_\nu.
\]

The integral is convergent at both ends. The factor \(-2\pi\) is the finite part of the horizon area in units of \(L^2\). For the geodesic round cutoff the allowed horizon radius at fixed Rindler \(r\) obeys \(r\cosh v\leq C=\cosh\rho_c\); its area is \(2\pi(C/r-1)\), with the same constant term.

The near-boundary radial domain also controls the correlated cutoff. With \(r=\coth u\), the lower limit is \(u_c=\operatorname{arccoth}C=O(C^{-1})\), and the transverse area is \(2\pi(C\tanh u-1)\). The alternate radial probability behaves as \(u^{1-2\nu}\); the thermally weighted mode integrals have the same integrable leading power at fixed \(\nu<1\). Omitting \(0<u<u_c\) from the constant part changes it by \(O(C^{-2+2\nu})\). Omitting this range from the leading part gives \(C\int_0^{u_c}O(u^{2-2\nu})du=O(C^{-2+2\nu})\) as well. Both vanish. The surviving leading term is proportional to \(C=\epsilon^{-1}+\epsilon/4\) and has no real finite constant. Thus the correlated round cutoff gives the stated \(-2\pi\) times the relative radial thermal trace for fixed \(0<\nu<1\). This estimate is not uniform at the singleton limit \(\nu\uparrow1\), which is outside the open interval asserted here.

## Analytic evaluation

The canonical integral can be evaluated without invoking the stress tensor or a radius variation. Extend the Bose entropy kernel evenly to the real frequency axis:

\[
h(\omega)=\frac{2\pi|\omega|}{e^{2\pi|\omega|}-1}
-\log(1-e^{-2\pi|\omega|}).
\]

Its transform is

\[
\widetilde h(q)=\frac{\pi}{q}\coth(q/2)-\frac\pi2\operatorname{csch}^2(q/2).
\]

This follows by expanding the two terms in \(e^{-2\pi|\omega|}\) and integrating the cosine transform term by term. In particular \(\widetilde h(0)=\pi/3\), with the two apparent inverse-square singularities canceling. Parseval's formula, with the distributional prescription inherited from the positive convolution above, gives

\[
\Delta S^{\rm can}_{-+}
=\frac18\operatorname{FP}\int_0^\infty dq\,
\frac{\sinh(\nu q)}{\sinh^3(q/2)}
\left[\frac{\coth(q/2)}q-\frac12\operatorname{csch}^2(q/2)\right].
\]

Introduce the analytically continued integrals

\[
J_p(\nu)=\operatorname{FP}\int_0^\infty dq\,
\frac{\sinh(\nu q)}{\sinh^p(q/2)}.
\]

Substitution \(t=e^{-q}\) expresses them as

\[
J_p(\nu)=2^{p-1}\left[
B(p/2-\nu,1-p)-B(p/2+\nu,1-p)\right],
\]

continued to the needed odd integers. Gamma reflection and recurrence yield

\[
J_3=2\pi(\nu^2-1/4)\tan(\pi\nu),
\qquad
J_5=\frac{2\pi}{3}(\nu^2-1/4)(\nu^2-9/4)\tan(\pi\nu).
\]

Differentiate the Parseval integral in \(\nu\). Integrating the first term by parts, using \(\partial_q\operatorname{csch}^3(q/2)=-(3/2)\operatorname{csch}^3(q/2)\coth(q/2)\), gives

\[
\frac{d\Delta S^{\rm can}_{-+}}{d\nu}
=\frac{\nu J_3}{12}-\frac{J_5'}{16}
=-A'(\nu)-\frac\pi{24}\frac{d}{d\nu}
\left[(\nu^2-1/4)(\nu^2-9/4)\tan(\pi\nu)\right].
\]

The boundary conditions coincide at \(\nu=0\), and the scattering density itself vanishes there. Thus the integration constant is zero and

\[
\Delta S^{\rm can}_{-+}
=-A(\nu)-\frac\pi{24}(\nu^2-1/4)(\nu^2-9/4)\tan(\pi\nu)
=-A(\nu)+\frac{\nu^2-9/4}{4\nu}A'(\nu).
\]

The finite-part operations in this transform derivation are not adjustable physical subtractions: they represent the Fourier transforms of the already convergent canonical integral. No endpoint partition function is independently rescaled, and no new endpoint normalization is introduced. The zero at \(\nu^2=1/4\) cancels the tangent pole.

## Conformal point

At \(\nu=1/2\) the optical geometry is half of \(H^3\), with Neumann or Dirichlet condition on its totally geodesic \(H^2\) boundary. An independent image heat-kernel calculation gives

\[
\frac{K_N(t)-K_D(t)}{\operatorname{Vol}(H^2)}
=2(4\pi t)^{-3/2}\int_0^\infty du\,u\coth u\,e^{-u^2/t}
=\int_0^\infty d\omega\,\frac{\omega\coth\pi\omega}{4\pi}e^{-t\omega^2}.
\]

This confirms the special density directly. The thermal integral evaluates to

\[
s_{1/2}=\frac{4\zeta(2)+\zeta(3)}{16\pi^3},
\qquad
\boxed{\Delta S^{\rm can}_{-+}(1/2)
=-\frac1{12}-\frac{\zeta(3)}{8\pi^2}.}
\]

For example, setting \(x=2\pi\omega\) reduces the integral to \(\int_0^\infty dx\,x\coth(x/2)[x/(e^x-1)-\log(1-e^{-x})]\). Expansion in \(e^{-x}\) gives \(4\zeta(2)+\zeta(3)\). Thus there is a finite explicit canonical datum exactly at the older expression's apparent pole.

## Stress and horizon interpretation

The direct coincident propagator difference on AdS4 is

\[
\Delta v:=\langle\phi^2\rangle_- -\langle\phi^2\rangle_+
=\frac{(1-4\nu^2)\tan(\pi\nu)}{32\pi L^2}
=\frac{L^2A'(\nu)}{\nu V_4},
\qquad V_4=\frac{4\pi^2L^4}{3}.
\]

At \(\nu=1/2\), the removable limit is \(\Delta v=1/(8\pi^2L^2)\), also obtained immediately by the flat half-space image propagator and its conformal map. This local Green-function identity avoids differentiating a family of boundary domains with respect to \(L\).

For minimal coupling, the equation of motion and invariance of the coincident difference give

\[
\Delta\langle(\nabla\phi)^2\rangle=-m_{\rm eff}^2\Delta v,
\qquad
\Delta\langle T_{\mu\nu}\rangle=\Delta c\,g_{\mu\nu},
\qquad
\Delta c=-\frac{m_{\rm eff}^2}{4}\Delta v.
\]

The state-independent bulk contact anomaly cancels in the difference. Combining the smooth angular trace identity with the finite canonical outer charge from the scalar boundary calculation gives

\[
\Delta S^{\rm can}_{-+}=-A-V_4\Delta c
=-A+\frac{\nu^2-9/4}{4\nu}A'.
\]

This is a second scalar derivation, independent of the preceding evaluation of the thermal integral and replacing the previously tentative radius-variation argument. Its regulator and boundary charge assumptions are recorded in [scalar-boundary-charge.md](scalar-boundary-charge.md) and [canonical-boundary-charge.md](canonical-boundary-charge.md).

For a different fixed curvature split \(m_{\rm eff}^2=m_0^2-12\xi/L^2\), the Hilbert coefficient becomes \(\Delta c=-m_0^2\Delta v/4\). The horizon improvement charge has finite part

\[
\Delta Q_{\mathcal H}=-4\pi^2\xi L^2\Delta v.
\]

Its contribution cancels the \(\xi\)-dependence of \(-V_4\Delta c\), leaving the same canonical entropy. At the conformally improved point \(\xi=1/6\), \(m_0=0\), this charge is \(-1/12\). It explains precisely the difference between \(\Delta S^{\rm can}_{-+}\) and \(-A\) at \(\nu=1/2\). The modular comparison must retain that charge.

## Numerical record

[scalar-entropy-check.py](scalar-entropy-check.py) evaluates the exact one-dimensional canonical thermal integral independently of the stress expression. Run `uv run research/ads4-boundary-f-inequality/work/scalar-entropy-check.py`.

| \(\nu\) | Canonical entropy finite part |
| --- | --- |
| 0.1 | -0.0230016361752079 |
| 0.25 | -0.0557735044726650 |
| 0.5 | -0.0985575618625300 |
| 0.75 | -0.1113659534090634 |
| 0.9 | -0.0932477435369466 |

Before obtaining the closed density, direct numerical integration of the two-dimensional scattering formula agreed with the stress expression to approximately \(3\times10^{-14}\) at these points. This computational comparison supports the analytical scalar result; it is not a substitute for extending the charge argument to every theory in the original proposition.

The saved one-dimensional script was run with 40-digit arithmetic. It reproduced the endpoint formula at all five points with absolute differences at most \(1.5\times10^{-42}\); the upper thermal cutoff at \(\omega=20\) has exponentially smaller tail error at this precision.
