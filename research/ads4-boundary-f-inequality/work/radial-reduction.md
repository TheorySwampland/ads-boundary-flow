# Radial reduction

Status: finite radial discretization gives a controlled local three-dimensional system, but its ordinary three-dimensional fixed points do not coincide with the AdS boundary endpoints. The round-sphere reduction also retunes its three-dimensional mass parameters when the sphere radius changes. These are explicit obstructions to obtaining the conjecture by applying the ordinary endpoint \(F\)-theorem and then merely subtracting a common bulk term. Recorded 2026-11-15.

## Proposed reduction

The proposed route keeps the bulk QFT fixed, discretizes or truncates its radial direction, regards the resulting finite collection of fields as a local three-dimensional QFT, and applies the ordinary three-dimensional theorem to a boundary interaction. One would then remove the radial cutoff and cancel the common bulk contribution between boundary endpoints.

The construction below tests the required identifications, rather than the sign of a scalar determinant. The failure of the naive identifications already occurs for a conformal free bulk scalar, so it is not caused only by strongly interacting or massive bulk dynamics.

## Flat-boundary scalar reduction

In Poincaré coordinates,

\[
ds^2=\frac{L^2}{z^2}(dz^2+dx^a dx^a),\qquad
m_{\mathrm{eff}}^2L^2=\nu^2-\frac94.
\]

For a canonically normalized scalar, set \(\phi=(z/L)\psi\). Integrating the radial cross term by parts gives

\[
\begin{aligned}
I&=\frac12\int dz\,d^3x\left[(\partial_z\psi)^2+(\partial_a\psi)^2+
\frac{\nu^2-1/4}{z^2}\psi^2\right]+I_{\mathrm{surface}},\\
I_{\mathrm{surface}}&=\frac12\int d^3x\left[\frac{\psi^2}{z}\right]_{\mathrm{radial\ endpoints}},
\end{aligned}
\]

before adding the prescribed scalar boundary terms. The surface term must be retained or combined with those boundary terms; discarding it would change the quantization prescription. The displayed bulk action is a local three-dimensional theory with a continuous radial field label.

On a uniform radial lattice \(z_i\), spacing \(\delta\), use \(q_i=\sqrt\delta\,\psi(z_i)\). A nearest-neighbor discretization yields

\[
I_\delta=\frac12\int d^3x\left[
\sum_i(\partial q_i)^2+
\frac1{\delta^2}\sum_i(q_{i+1}-q_i)^2+
\sum_i\frac{\nu^2-1/4}{z_i^2}q_i^2\right]
+I_{\mathrm{boundary},\delta}.
\]

A Robin deformation becomes a mass perturbation on the endpoint site, with the required local subtraction included in \(I_{\mathrm{boundary},\delta}\). For a stable self-adjoint discretization, the mass matrix is positive. A finite chain is thus a genuine unitary local three-dimensional system with finitely many fields.

However, it has physical mass scales determined by \(\delta\), the radial interval, and the endpoint terms. The AdS dilation acts on both \(x\) and \(z\). It does not act as the ordinary three-dimensional dilation at fixed radial lattice. Taking the radial continuum and removing both ends is necessary before that symmetry is restored.

## Exact finite-interval obstruction

Take \(\nu=1/2\), so the inverse-square potential vanishes. On a radial interval of length \(\ell\), impose Dirichlet at the far end. The exact radial masses are

\[
m_n^{\mathrm{ND}}=\frac{(n+1/2)\pi}{\ell},\qquad
m_n^{\mathrm{DD}}=\frac{(n+1)\pi}{\ell},\qquad n=0,1,\ldots.
\]

The Robin boundary deformation connects these spectral problems. For positive boundary mass and finite \(\ell\), every eigenmode is massive. Truncating to a finite radial chain with \(N\) positive eigenvalues therefore gives the same actual three-dimensional endpoints for either boundary choice:

\[
\mathrm{UV}:N\text{ massless free scalars},\qquad
\mathrm{IR}:\text{gapped trivial theory}.
\]

With the ordinary conformal sphere prescription, the endpoint theorem says

\[
F_{\mathrm{UV}}-F_{\mathrm{IR}}=N F_{\mathrm{scalar}}>0.
\]

It does not distinguish the two AdS boundary conditions. Both chains have the same three-dimensional ultraviolet limit, and both have the same gapped infrared limit. A boundary site sent to infinite mass before taking the ultraviolet limit removes a field; this is a different order of limits, not a representation of the same ultraviolet AdS datum.

The desired AdS endpoint behavior appears only in a window

\[
z_{\mathrm{UV}}\ll R\ll z_{\mathrm{IR}},
\]

with the boundary-flow crossover scale also lying inside that window. At finite regulators these are scaling regimes, not the ultraviolet and infrared fixed points of the entire three-dimensional chain. A theorem about its true endpoints therefore does not establish an ordering between these two intermediate regimes.

## Round sphere dependence

The round geometry makes the fixed-coupling problem explicit. Write

\[
ds^2=L^2\bigl[d\chi^2+\sinh^2\chi\,d\Omega_3^2\bigr].
\]

Introduce \(r=-\log\tanh(\chi/2)\), so

\[
ds^2=\frac{L^2}{\sinh^2r}(dr^2+d\Omega_3^2).
\]

The conformally rescaled scalar action on the half-cylinder has bulk quadratic operator

\[
-\partial_r^2-\Delta_{S^3}+1+
\frac{\nu^2-1/4}{\sinh^2r}.
\]

The \(+1\) is the four-dimensional conformal curvature coupling on the cylinder. It is present even at \(\nu=1/2\). Restoring a putative physical three-sphere radius \(R\), with \(\rho=Rr\), gives

\[
I_R=\frac12\int d\rho\,\sqrt{h_R}\left[
(\partial_\rho\psi_R)^2+(\nabla_{h_R}\psi_R)^2+
\left(\frac1{R^2}+\frac{\nu^2-1/4}{R^2\sinh^2(\rho/R)}\right)\psi_R^2
\right]+I_{\mathrm{surface},R}.
\]

Thus the three-dimensional masses and radial profile depend explicitly on \(R\). A fixed dimensionless radial discretization gives eigenmasses of the form

\[
M_j(R)=\frac{\kappa_j}{R},
\]

where \(\kappa_j\) depends on the radial lattice, the fixed value of \(m_{\mathrm{eff}}L\), and the boundary prescription. Varying \(R\) while preserving the same AdS problem retunes the three-dimensional couplings. It is not the ordinary three-dimensional RG obtained by varying the sphere radius at fixed masses.

Treating these terms as curvature couplings instead does not solve the issue. In three dimensions the conformal free scalar requires \(\mathcal R[h_R]/8=3/(4R^2)\), whereas the four-dimensional cylinder already contributes \(1/R^2\). Their difference is a physical \(1/(4R^2)\) term, before any radial momentum or inverse-square potential is included. Replacing this sphere completion by the ordinary three-dimensional conformal one changes the endpoint partition functional that the problem asks to compare.

The same obstruction is visible without performing a Weyl transformation. Express the round metric as \(L^2du^2+(a(u)/R)^2h_R\), with \(a(u)=L\sinh u\). The tangential kinetic coefficient of a radial site is proportional to \(La(u)/R\); after canonical normalization, its potential and radial hopping matrix are proportional to \(R^{-2}\). The mass dependence on \(R\) is forced by the fixed hyperbolic realization, not a discretionary regulator choice.

## Common subtraction

Using the ordinary entropic \(F\)-function of the finite chain would give a monotone function at every scale, rather than only an endpoint comparison. This is a stronger input, but it does not justify the proposed common subtraction.

Suppose the full chain contribution has the form

\[
\mathcal F_{N}(R)=\mathcal B_N(R)+\mathcal f_N(R),
\]

where \(\mathcal B_N\) is a common tower contribution. From \(\mathcal F_N'(R)\le0\), one cannot conclude \(\mathcal f_N'(R)\le0\) unless \(\mathcal B_N'\) is controlled with the necessary sign and magnitude, or vanishes. A tower of massive three-dimensional fields has nonconstant \(\mathcal B_N(R)\). Its ordinary RG runs while the boundary interaction runs.

The common contribution is evaluated at different radii when comparing ultraviolet and infrared scaling windows:

\[
\mathcal F_N(R_1)-\mathcal F_N(R_2)
=\bigl[\mathcal B_N(R_1)-\mathcal B_N(R_2)\bigr]
+\bigl[\mathcal f_N(R_1)-\mathcal f_N(R_2)\bigr].
\]

The first bracket does not cancel merely because the bulk couplings are unchanged. It can dominate as the radial regulator is removed. In general, taking the finite part of a positive quantity does not preserve positivity; for example \(\epsilon^{-1}-1>0\) for small \(\epsilon\), while its finite part is negative.

To make this route work, one would need a relative theorem that removes the common tower before proving monotonicity, or a special regulator in which it is an exactly conformal spectator with identical finite contribution at both endpoints. The finite-chain construction does not provide either property. Calling the counterterm subtraction common does not supply the missing relative theorem.

For the free slab this failure can be quantified without a determinant. The spacing of radial masses is \(\pi/\ell\), so there are \(O(\ell/R)\) modes with mass of order \(1/R\). At a fixed ratio \(R_2/R_1>1\), each such mode has an ordinary massive-scalar entropic crossover, and their total positive drop grows with \(\ell/R_1\). An \(O(1)\) boundary contribution is then constrained only by

\[
\Delta\mathcal f_N\ge-\Delta\mathcal B_N,
\]

whose lower bound diverges to negative infinity in this limit. Taking a simultaneous limit while retaining both boundary scaling windows does not make the bound informative.

Nor can one reproduce the fractional boundary propagator with spectators all frozen at their massless fixed point. For \(0<\nu<1\),

\[
(p^2)^{-\nu}=\frac{\sin\pi\nu}{\pi}
\int_0^\infty\frac{s^{-\nu}\,ds}{p^2+s}.
\]

A positive finite-field approximation to this spectral integral needs masses spanning the momentum window of interest. They necessarily cross their own three-dimensional thresholds there. Placing every mass far below the window instead makes the kernel proportional to \(p^{-2}\). Small coefficients in the spectral sum weaken the overlap of a field with the chosen boundary observable, but do not reduce that canonically normalized field's contribution to the full three-dimensional \(F\).

## Infinite tower and region

The continuum tower is not automatically an ordinary three-dimensional CFT with finite stress-tensor norm. Formally, for the rescaled free theory one can write

\[
t_{ab}(x)=\int dz\,T_{ab}^{(4)}(z,x).
\]

Its locality in \(x\) and formal conservation do not imply that it is a finite-norm boundary operator. Already for the conformal free bulk scalar, a radial interval of large length \(Z\) contributes at separated points

\[
\langle t(x)t(0)\rangle
\sim Z\int d\zeta\,(|x|^2+\zeta^2)^{-4}
\propto Z|x|^{-7},
\]

up to tensor structures. The coefficient diverges as the interval is removed, even at separated boundary points \(x\ne0\); it is not a contact divergence removable by local source counterterms. A formal subtraction of the vacuum free energy does not produce a positive-norm local stress tensor from this divergent operator. Dividing by \(\sqrt Z\) would change the normalization of the translation generator. This is consistent with the original problem allowing boundary conformal systems without an autonomous conserved stress tensor.

There is also a geometric mismatch if one instead applies the ordinary three-dimensional entropic theorem to all chain fields inside a disk. Its region is a disk times the radial interval. The AdS entropic route uses the wedge whose time-zero surface obeys \(z^2+|x|^2<R^2\). These regions are different. Equating their universal constants would require an additional argument; for a massive bulk one cannot simply invoke an ambient Weyl transformation.

## Conclusion of this route

Radial discretization is useful as a local regulator and as a possible constructive framework for inherited sewing. It does not currently bypass the endpoint-matching problem. Three independent identifications fail in the naive proof: finite-chain endpoints are not the AdS boundary endpoints; the round reduction varies three-dimensional couplings when \(R\) changes; and subtraction of a common running tower does not preserve the ordinary monotonicity inequality.

A successful refinement would need to establish a relative monotonicity statement before taking the radial limit, or provide a genuinely conformal finite-field completion whose inherited sphere functional approaches the required hyperbolic finite part. Neither follows from the displayed reduction, and no such completion has been constructed in this route. These obstructions concern the proposed proof mechanism, not the truth of the conjecture.
