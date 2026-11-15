# Entropic bridge

Research note, 2026-11-15. This records an exploration route, not an independently reviewed proof of the full proposition.

## Result

The AdS-invariant bulk stress one-point function is not an obstruction by itself. Its contribution to the endpoint angular energy has exactly the same coefficient as its contribution to the large-radius null-cone modular energy. Local horizon charges from stress improvements also have a matching endpoint constant. The companion [ultraviolet note](entropic-uv.md) removes the apparent restriction to perturbing dimensions below \(5/2\) and removes any power-law assumption on bulk-stress convergence. A complete bridge still needs the canonical outer Ward/QNEC identification and the full infrared entropy comparison, including global sectors.

The continuation [canonical-boundary-charge.md](canonical-boundary-charge.md) derives the canonical outer-charge identification for curvature-coupled scalar systems with local boundary fields, and treats local bending terms through mixed metric jets. The canonical scalar entropy is independently calculated in [scalar-entropy-diagnostic.md](scalar-entropy-diagnostic.md). These results advance the local part of the bridge; [algebraic-qnec.md](algebraic-qnec.md) and [infrared-locality.md](infrared-locality.md) isolate the remaining regional entropy-convergence requirements.

Write

\[
\langle T^\mu{}_{\nu}\rangle_B=c_B\delta^\mu{}_{\nu},
\qquad V_4=\frac{4\pi^2L^4}{3},
\qquad \Delta F=F_{\rm UV}-F_{\rm IR}.
\]

The Lorentzian energy density is \(-c_B\). Let \(K_B\) be the unnormalized angular generator, including the factor \(2\pi\); thus \(\rho_B=e^{-K_B}/Z_B\). If its finite endpoint expectation is

\[
\langle K_B\rangle_{\rm fin}=-V_4c_B+Q_B+O_B,
\]

where \(Q_B\) is the horizon contribution and \(O_B\) the outer-boundary contribution, angular quantization gives

\[
S_{B,\rm fin}=-F_B-V_4c_B+Q_B+O_B.
\]

This uses the inherited trace/sewing normalization, not an independently normalized hemisphere state. It requires only angular evolution at the smooth \(2\pi\) geometry; a derivative of a singular conical partition function is unnecessary.

If the large-radius null comparison has

\[
\Delta\langle K_{\rm UV}\rangle(R)
=\alpha R-V_4(c_{\rm IR}-c_{\rm UV})
+Q_{\rm IR}-Q_{\rm UV}+o(1),
\]

and the outer contribution vanishes, then the constant in \(S_{\rm rel}=\Delta\langle K_{\rm UV}\rangle-\Delta S\) is \(-\Delta F\). This is the sign compatible with the three-dimensional entropic argument: \(S_{\rm rel}(R)=\alpha'R-\Delta F+o(1)\), so \(RS_{\rm rel}'-S_{\rm rel}\to\Delta F\).

## Round-cutoff angular energy

Use the same geodesic cutoff as the question. Set \(z=2e^{-\chi}\), and write

\[
ds^2=L^2\left[d\chi^2+\sinh^2\chi
\left(d\theta^2+\sin^2\theta\,d\tau^2+\cos^2\theta\,d\varphi^2\right)\right],
\]

with \(0\leq\theta\leq\pi/2\), and both angles of period \(2\pi\). The lapse for angular time is \(N=L\sinh\chi\sin\theta\). On a fixed angular-time slice,

\[
\sqrt h=L^3\sinh^2\chi\cos\theta.
\]

Consequently, at every cutoff,

\[
2\pi\int_{\tau=0}N\sqrt h
=\operatorname{Vol}(H^4_{\chi_c})
=2\pi^2L^4\left(\frac{C^3}{3}-C+\frac23\right),
\qquad C=\cosh\chi_c=\epsilon^{-1}+\frac\epsilon4.
\]

The powers from \(C^3/3-C\) are odd powers of \(\epsilon\), giving \(\operatorname{FP}\operatorname{Vol}=V_4\). The endpoint bulk angular energy is therefore exactly \(-c_B\operatorname{Vol}\) before taking the finite part. This establishes \(-V_4c_B\) with the question's regulator, without multiplying finite parts from independent radial cutoffs.

The bifurcation surface is \(\theta=0\). Its area is

\[
A(H^2_{\chi_c})=2\pi L^2(C-1),
\qquad \operatorname{FP}A=-2\pi L^2.
\]

## Null-cone bulk energy

In Lorentzian Poincare coordinates use

\[
ds^2=\frac{L^2}{z^2}(dz^2-dt^2+d\boldsymbol{x}^2),
\qquad \boldsymbol{x}\in\mathbb R^2.
\]

Boundary Poincare invariance of the flow vacuum permits

\[
\langle T^a{}_b\rangle=h(z)\delta^a_b,
\qquad \langle T^z{}_z\rangle=f(z),
\qquad zf'(z)=3(f-h).
\]

On the cone \(t=r-R\), \(r^2=z^2+|\boldsymbol{x}|^2\), the geometric modular vector is \(\xi=(2\pi/R)r(R-r)k\), where \(k\) is the coordinate radial null vector. Direct contraction gives

\[
T_{kk}=\frac{L^2z}{3r^2}f'(z).
\]

The null measure contains the conformal factor \((L/z)^2\). Integrating the two boundary spatial directions gives

\[
\Delta K_{\rm bulk}(R)
=\frac{2\pi^2L^4}{3R}\int_0^R dz\,\frac{f'(z)}z(R-z)^2.
\]

The constant reference UV stress has zero null contraction. Expanding the kernel,

\[
\Delta K_{\rm bulk}(R)
=\frac{2\pi^2L^4}{3}
\left[R\int_0^R\frac{f'(z)}z\,dz
-2\bigl(f(R)-f(0)\bigr)
+\frac1R\int_0^R zf'(z)\,dz\right].
\]

This expansion explains the coefficient, but its separate integrals need not converge. The companion [ultraviolet note](entropic-uv.md) gives a stronger exact identity at a cutoff independent of \(R\):

\[
(1-R\partial_R)\Delta K_{{\rm bulk},\epsilon}(R)
=-\frac{V_4}{R}\int_\epsilon^R dz\,[f(z)-f(\epsilon)].
\]

Ordinary endpoint convergence suffices. First removing \(\epsilon\), then taking \(R\to\infty\), the Cesàro mean tends to \(c_{\rm IR}-c_{\rm UV}\), giving \(-V_4(c_{\rm IR}-c_{\rm UV})\) without any power-law rate and without requiring the raw modular integral to be finite. The local ultraviolet perimeter subtraction lies in the kernel of \(1-R\partial_R\).

## Improvement and local horizon charge

The modular generator is not generally just a Hilbert-stress integral. A local diffeomorphism-covariant matter action has a Noether current which decomposes into a stress/constraint piece and an exact charge form. In a region with boundaries, angular evolution therefore includes both horizon and outer terms. A primary reference for the general matter statement is [Hong Zhe Chen, arXiv:2202.00680, Section 3.3 and Appendix B](https://arxiv.org/abs/2202.00680), especially equations (3.35), (3.59), and (B.18). This reference supplies the Noether representation, not a proof of the present AdS boundary-flow comparison.

For a scalar, the familiar horizon term is

\[
Q_\xi=2\pi\xi\int_\Sigma\phi^2.
\]

See [Herzog and Nishioka, arXiv:1610.02261](https://arxiv.org/abs/1610.02261) for the modular boundary term. Here \(\xi\) denotes the curvature-coupling coefficient, not the Killing vector.

As a consistency check, change the curvature coupling while compensating the bare mass so that the effective mass on exact AdS is unchanged. The induced stress improvement is

\[
\delta T_{\mu\nu}
=\delta\xi\left(g_{\mu\nu}\Box-\nabla_\mu\nabla_\nu+R_{\mu\nu}\right)\phi^2.
\]

At an invariant endpoint,

\[
\delta c=-\frac{3\delta\xi}{L^2}\langle\phi^2\rangle,
\qquad
\delta Q_{\rm fin}=-4\pi^2\delta\xi L^2\langle\phi^2\rangle,
\]

so \(-V_4\delta c+\delta Q_{\rm fin}=0\). This is an algebraic check on the generator representation; the proposed proof must keep the physical curvature coupling fixed throughout the actual RG trajectory.

For the flow hemisphere \(z^2+|\boldsymbol{x}|^2=R^2\),

\[
dA=2\pi L^2R\frac{dz}{z^2},
\qquad
\Delta Q_\xi(R)=4\pi^2\xi L^2R\int_\epsilon^R\frac{dz}{z^2}
\left(\langle\phi^2\rangle_z-\langle\phi^2\rangle_{\rm UV}\right).
\]

Its large-radius constant is \(-4\pi^2\xi L^2(\langle\phi^2\rangle_{\rm IR}-\langle\phi^2\rangle_{\rm UV})\), matching the round endpoint difference. More directly, the operator \(1-R\partial_R\) sends this integral to \(-4\pi^2\xi L^2(\langle\phi^2\rangle_R-\langle\phi^2\rangle_{\rm UV})\); only ordinary endpoint convergence is required.

A more general local horizon charge has the same mechanism. On a bifurcation surface the Killing vector vanishes, while its derivative is the binormal. Higher derivatives of a Killing vector reduce to curvature times the vector or its first derivative. Thus a finite-derivative local charge reduces to a local binormal contraction. Boundary Poincare invariance allows its one-point density on the hemisphere to be organized as a finite sum

\[
q(z,z/R)=\sum_{n\geq0}a_n(z)(z/R)^{2n}.
\]

For a standard Wald density with a rank-four curvature derivative, only the isotropic term and a quadratic anisotropic term are needed. At an AdS-invariant IR endpoint the anisotropic coefficients vanish. The isotropic contribution has the form \(R\int^R a_0(z)dz/z^2\), whose constant is \(-a_{0,\rm IR}\); the terms with \(n\geq1\) tend to zero after local UV subtraction when \(a_n\to0\). This matches the finite area \(-2\pi L^2\) on the round cutoff. The argument covers local renormalized horizon charges with bounded endpoint coefficients; it does not itself establish the required charge decomposition for every abstract ultraviolet-complete QFT.

## Outer-boundary term

The term requiring further attention is concrete. In a Noether convention it is the finite part of the charge on

\[
C_\epsilon=\{\tau=0\}\cap\{z=\epsilon\},
\]

combining the outer pullback of the bulk charge form with the explicit boundary-action generator. Schematically, with its orientation fixed consistently,

\[
O_B=\operatorname{FP}_{\epsilon\to0}
2\pi\left[\int_{C_\epsilon}Q_{\partial_\tau}
+\int_{C_\epsilon}\partial_\tau\mathbin{\cdot}L_{\partial}\right].
\]

There are two distinct arguments available.

* For local bulk operators and geometric counterterms at an invariant endpoint, one-point tensors are constant invariant tensors. The induced cutoff geometry and its normal derivatives have even defining-function expansions. The lapse times two-dimensional area scales as \(\epsilon^{-3}\) times an even series. Such outer terms have no finite constant. For the scalar improvement, the bulk charge has radial dependence proportional to \(C^3-C\), which makes this explicit.
* For actual local boundary fields, it is the boundary energy response, not the expectation of the boundary Lagrangian alone, which needs to vanish. The mixed Ward identity in the local source [Bason et al., Section III and footnote on \(\widehat\Theta\)](../input/arxiv-2512.18392v1/source/DraftPRL.tex) is \(\widehat\Theta=-(\widehat\Sigma+\widehat\tau^a{}_a)\). Here \(\widehat\Sigma\) is the finite \(z^3\) normal-stress coefficient. Exact endpoint invariance gives \(\langle T^\perp{}_\perp\rangle=c_B\); after isolating this constant and even geometric subtractions there is no \(z^3\) coefficient. If this is the same renormalized split entering the canonical charge, \(\langle\widehat\Sigma\rangle=0\), boundary Weyl invariance gives \(\langle\widehat\tau^a{}_a\rangle=0\), and round-sphere isotropy then gives \(\langle\widehat\tau_{ab}\rangle=0\). No separately conserved autonomous boundary stress tensor is used.

The second argument is a candidate completion, not yet a theorem extracted from the problem's assumptions. The exact missing step is to derive this mixed Ward/Noether identification in the common regulator, including boundary operator counterterms and any inherited gauge or sewing contribution. One must not infer it solely from the vanishing of the total Weyl response while leaving the bulk/surface split unspecified. A nonzero surviving term would enter the bridge as \(O_{\rm IR}-O_{\rm UV}\); it cannot be discarded as an independent endpoint normalization.

The counterexample route supplied a useful exact reduction for the full symmetric surface energy tensor. Round-cutoff isotropy gives \(t^a{}_b(\epsilon)=p(\epsilon)\delta^a_b\). With the same lapse and angular period,

\[
2\pi\int_{C_\epsilon}\sqrt s\,N\,t^\tau{}_\tau
=\int_{S^3_\epsilon}\sqrt h\,p
=\frac13\int_{S^3_\epsilon}\sqrt h\,t^a{}_a,
\]

up to the overall Euclidean-to-Lorentzian energy sign. This reduces the desired vanishing to the integrated trace Ward identity for the full surface tensor; it does not require each boundary interaction insertion to have zero expectation. The remaining identification is precisely between the canonical outer Noether term and this surface-stress charge, allowing only local corner terms whose real finite parts vanish.

## Relation to the existing entropic result

The local [Casini–Salazar Landea–Torroba source](../input/arxiv-2303.16935v2/source/draftv9.tex) proves the defect inequality \(RS_{\rm rel}''-(d-3)S_{\rm rel}'\geq0\) and discusses generic fixed-bulk AdS flows in Section 7. Its generic-AdS paragraph does not carry out the round partition-function identification above. The finite term of relative entropy should not be replaced by \(-\Delta F\) before the charge matching and its asymptotic assumptions are established.

There is also a precise improvement-sensitive QNEC condition. For the scalar fixed-effective-mass improvement above, on a nonexpanding AdS horizon with affine tangent \(k\),

\[
\delta T_{kk}=-\delta\xi\,\partial_k^2\langle\phi^2\rangle,
\]

because \(R_{kk}=0\), whereas the physical von Neumann entropy at fixed effective mass is unchanged. The horizon term in the complete modular generator shifts by \(+2\pi\delta\xi\int\phi^2\). Thus the QNEC/relative-entropy argument must use the canonical complete generator, or an explicitly matched stress and Wald-corrected entropy pair. It is insufficient to insert an arbitrary improved metric stress tensor into an otherwise unchanged QNEC formula. The Noether representation identifies where the compensating term belongs; establishing the appropriate inequality with the common regulator remains part of the general comparison.

The [ultraviolet note](entropic-uv.md) now supplies the perimeter subtraction and sign extraction across the full permitted range \(\Delta_a<3\). The remaining work is the canonical outer Ward/QNEC calculation and the full infrared entropy matching, including inherited gauge and topological data. Repeating determinant checks or imposing an artificial \(\Delta<5/2\) restriction would not resolve these issues.
