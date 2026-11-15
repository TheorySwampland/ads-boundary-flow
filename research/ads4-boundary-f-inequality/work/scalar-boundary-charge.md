# Scalar boundary charge

Research calculation, 2026-11-15. This closes the canonical-to-surface-stress identification for a nonminimally coupled bulk scalar with first-derivative local boundary scalar dynamics. It is a model calculation and a reusable local identity, not a proof for every theory in the proposition. The Markdown style skill is applied.

## Convention and action

Use Lorentzian signature \((-+++)\), outward spacelike unit normal \(n\) at the timelike regulator boundary \(\mathcal M\), and

\[
K_{ab}=h_a{}^\mu h_b{}^\nu\nabla_\mu n_\nu,
\qquad F=\phi^2.
\]

Consider

\[
S=-\frac12\int_M\sqrt{-g}\left[(\nabla\phi)^2+m_0^2F+\xi RF\right]
-\int_{\mathcal M}\sqrt{-h}\left[\xi KF+\mathcal L_b\right].
\]

A representative boundary Lagrangian is

\[
\mathcal L_b=\frac12h^{ab}\partial_a\chi\partial_b\chi+U(\phi,\chi).
\]

The potential can contain a Robin term \(U\supset\eta\phi^2/2\), boundary self-interactions, and couplings between \(\phi\) and \(\chi\). Variation of \(\phi\) gives

\[
n\cdot\nabla\phi+2\xi K\phi+\partial_\phi U=0
\]

when its boundary value is varied. The charge identity below does not require using this equation, but the equation is part of the interacting boundary problem. More boundary fields and a first-derivative kinetic matrix can be included without changing the argument.

The \(\xi KF\) term is the variational completion of \(\xi RF/2\). It must be retained when comparing the canonical boundary Hamiltonian and the metric-response tensor. The same bulk and surface stress formulas appear in [Herzog and Nishioka, arXiv:1610.02261, equations (2.1)–(2.3)](https://arxiv.org/abs/1610.02261). The calculation below derives the static charge relation, including the dynamical boundary field.

## Metric response

Define the bulk stress by

\[
T_{\mu\nu}=-\frac2{\sqrt{-g}}\frac{\delta S}{\delta g^{\mu\nu}}.
\]

Away from the boundary,

\[
T_{\mu\nu}
=\partial_\mu\phi\partial_\nu\phi
-\frac12g_{\mu\nu}\left[(\nabla\phi)^2+m_0^2F\right]
+\xi\left[G_{\mu\nu}F+g_{\mu\nu}\Box F-\nabla_\mu\nabla_\nu F\right].
\]

The full surface metric response of the bulk curvature term plus its boundary completion is

\[
\boxed{
t_{ab}=t^b_{ab}+\xi\left[F(K_{ab}-Kh_{ab})-h_{ab}\,n\cdot\nabla F\right],
}
\]

where

\[
t^b_{ab}=\partial_a\chi\partial_b\chi-h_{ab}\mathcal L_b.
\]

For clarity, this surface term can be derived in radial Gaussian coordinates \(ds^2=dr^2+h_{ab}dx^a dx^b\). Using

\[
R=R[h]-K^2-K_{ab}K^{ab}-2\partial_rK,
\]

the curvature action and its outer completion combine, up to tangential derivative terms, into

\[
S_\xi=-\frac\xi2\int dr\sqrt{-h}
\left[F\bigl(R[h]+K^2-K_{ab}K^{ab}\bigr)+2K\partial_rF\right].
\]

The radial canonical momentum with respect to \(\partial_rh_{ab}\) is

\[
\pi^{ab}_\xi=-\frac\xi2\sqrt{-h}
\left[F(Kh^{ab}-K^{ab})+h^{ab}\partial_rF\right].
\]

Thus \(t^{ab}_\xi=2\pi^{ab}_\xi/\sqrt{-h}\), giving the boxed expression. In particular, varying only the explicit boundary insertion \(\xi KF\) would miss part of the response.

## Static bulk identity

Let

\[
ds^2=-N^2dt^2+\gamma_{ij}dx^idx^j,
\qquad u=N^{-1}\partial_t,
\]

with vanishing shift and time-independent background. Let \(D_i\) be the derivative of \(\gamma\). No time independence of the field operator is required. The canonical bulk Hamiltonian is

\[
H_{\rm bulk,can}
=\frac12\int_\Sigma N\sqrt\gamma
\left[N^{-2}\dot\phi^2+(D\phi)^2+(m_0^2+\xi R)F\right].
\]

Compare this with \(\int_\Sigma N\sqrt\gamma\,T_{uu}\). The static identities

\[
\frac{R_{tt}}{N^2}=\frac{D^2N}{N},
\qquad
\Box F+\frac{\nabla_t\nabla_tF}{N^2}=D^2F
\]

give

\[
\boxed{
H_{\rm bulk,can}-\int_\Sigma N\sqrt\gamma\,T_{uu}
=\xi\int_\Sigma\sqrt\gamma\,D_i\left(ND^iF-FD^iN\right).
}
\]

Therefore each spatial boundary component contributes

\[
\xi\int_{\partial\Sigma}\sqrt\sigma
\left(Nn\cdot DF-Fn\cdot DN\right),
\]

with \(n\) pointing out of the spatial region. This is the relevant improvement superpotential in an explicit form.

## Outer charge and boundary Legendre transform

Let \(C=\Sigma\cap\mathcal M\). Decompose the timelike-boundary extrinsic curvature as

\[
K=k+a_n,
\qquad a_n=\frac{n\cdot DN}{N},
\]

where \(k\) is the extrinsic-curvature trace of \(C\) inside \(\Sigma\). This follows because \(K^t{}_t=a_n\) and the remaining trace is \(k\).

For the boundary scalar,

\[
\Pi_\chi=\frac{\sqrt\sigma}{N}\dot\chi,
\]

and its direct Legendre transform gives

\[
H_b=\int_C N\sqrt\sigma
\left[\frac{\dot\chi^2}{2N^2}+\frac12(D_C\chi)^2+U\right]
=\int_C N\sqrt\sigma\,t^b_{uu}.
\]

The explicit \(\xi KF\) boundary action has no time derivative and contributes \(+\xi\int_C N\sqrt\sigma KF\) to the canonical Hamiltonian. Adding it to the outer superpotential from the bulk gives

\[
\begin{aligned}
H_{\rm outer}
&=H_b+\xi\int_C\sqrt\sigma\left[Nn\cdot DF-Fn\cdot DN+NKF\right]\\
&=H_b+\xi\int_C N\sqrt\sigma\left[n\cdot DF+kF\right].
\end{aligned}
\]

On the other hand, the metric-response tensor gives

\[
t_{uu}=t^b_{uu}+\xi\left[kF+n\cdot DF\right].
\]

Hence the desired identity holds before taking any expectation value or cutoff limit:

\[
\boxed{H_{\rm outer}=\int_C N\sqrt\sigma\,t_{uu}.}
\]

In angular quantization the unnormalized modular generator is \(\mathcal K=2\pi H\). Every term in this section is accordingly multiplied by \(2\pi\). The equality does not assume an autonomous conserved boundary stress tensor. Bulk–boundary energy exchange is allowed; the same full surface response appears on both sides.

## Horizon orientation and corner

For the spatial region outside a small tube around the bifurcation surface \(\mathcal H\), the inner outward normal points toward the excised tube. At a smooth unit-surface-gravity angular horizon,

\[
N\to0,\qquad n\cdot DN\to-1.
\]

The inner term from the static bulk identity is consequently \(+\xi\int_{\mathcal H}\sqrt q\,F\). In \(\mathcal K=2\pi H\), it is

\[
\boxed{\mathcal Q_{\mathcal H}=2\pi\xi\int_{\mathcal H}\sqrt q\,\phi^2.}
\]

The original smooth path integral has no physical boundary at the angular origin. An inner Gibbons–Hawking-like term must therefore not be added there as though the entangling surface were a new physical Robin boundary. Introducing an auxiliary tube, cap or angular wedge requires the corresponding gluing/corner prescription so that recombination reproduces the original smooth action. An unmatched inner \(\xi KF\) term would change the reduced-state prescription and can cancel the displayed horizon term spuriously.

For a static angular wedge, time faces have zero extrinsic curvature. At their intersections with the outer regulator, their normals are orthogonal to the radial normal. In the Lorentzian joint convention whose boost angle is zero for orthogonal normals, the corresponding \(\xi F\) joint term vanishes; a pure lapse variation preserves orthogonality. Thus these outer time-face joints do not add a missing outer energy. Other joint conventions differ by endpoint functionals of the corner data and must be accompanied by the matching state measure/sewing convention. They cannot be varied independently between the two endpoints.

An intrinsic curvature coupling for the actual boundary field needs a separate, explicit horizon term. If

\[
\mathcal L_b\supset\frac{\xi_b}{2}R[h]\chi^2,
\]

apply the same static identity within the three-dimensional boundary spacetime. The difference between its canonical energy and its Hilbert surface energy is supported at the boundary of \(C\), namely the angular horizon circle. It contributes

\[
\mathcal Q_{\mathcal H,b}=2\pi\xi_b\int_{C\cap\mathcal H}\chi^2.
\]

This circle contribution belongs to the total horizon charge, rather than to an unexplained outer energy. Thus a conformally coupled three-dimensional boundary scalar, for which \(\xi_b=1/8\), fits the same decomposition after its circle term is retained. The simple first-derivative identity \(H_b=\int_CNt^b_{uu}\) should not be used unchanged in that extension.

## Round-cutoff finite part

Take the Euclidean continuation

\[
ds^2=L^2\left[d\rho^2+\sinh^2\rho
\left(d\theta^2+\sin^2\theta\,d\tau^2+\cos^2\theta\,d\varphi^2\right)\right],
\]

where \(0\leq\theta\leq\pi/2\), both angles have period \(2\pi\), and \(\rho=\rho_c\) is the physical outer cutoff. Set \(C_c=\cosh\rho_c=\epsilon^{-1}+\epsilon/4\). Then

\[
N=L\sinh\rho_c\sin\theta,
\qquad \sqrt\sigma=L^2\sinh^2\rho_c\cos\theta,
\qquad k=\frac2L\coth\rho_c.
\]

For an invariant bulk endpoint one-point function \(\langle F\rangle_B=v_B\), its radial derivative vanishes. The curvature-completion part of the outer modular energy is

\[
\begin{aligned}
\langle\mathcal K_{{\rm outer},\xi}\rangle
&=2\pi\xi\int_C N\sqrt\sigma\,kv_B\\
&=4\pi^2\xi L^2v_B\sinh^2\rho_c\cosh\rho_c\\
&=4\pi^2\xi L^2v_B(C_c^3-C_c).
\end{aligned}
\]

Its defining-function expansion contains no \(\epsilon^0\) term. This vanishing is an explicit calculation of the full canonical outer improvement charge, not an assumption that the boundary action has zero expectation.

The contribution of interacting boundary fields is exactly their full surface metric-response energy. At a round endpoint its expectation is isotropic. Whether its finite trace vanishes can therefore be decided by the mixed boundary Weyl Ward identity in the chosen renormalization; the canonical-to-metric-response step is no longer missing in this scalar model.

## Scope

The identities hold at the regulated local-action level. In the quantum theory the bulk and surface composite operators must be renormalized from the same action and regulator so that their variational Ward identities agree. Pure geometric local additions can be tracked on both sides and have the usual odd defining-function powers at this round cutoff. This calculation does not license changing the physical improvement, adding independent endpoint corner normalizations, or discarding a boundary-field horizon term.

The remaining extensions are tensor/gauge matter, genuinely higher-derivative boundary actions, and the full entropy matching in the general proposition. The scalar with local boundary fields exhibits no residual outer-charge obstruction: after the variational \(\xi KF\) term is included, the canonical outer charge is precisely the full surface energy response.
