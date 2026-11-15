# Endpoint matching

## Status

The entropic route has reduced the conjecture to a concrete matching problem. The stress one-point term is computable and need not obstruct the partition-function inequality. A complete proof still requires control of the full entropy and asymptotic boundary charge in the same regulator and sewing prescription as the input. This note records that remaining task; it does not assume the matching as a consequence of boundary Weyl invariance.

Continuation: [canonical-boundary-charge.md](canonical-boundary-charge.md) now derives the outer-charge identity for nonminimal scalar systems with local boundary fields and supplies a local mixed-jet extension. [infrared-locality.md](infrared-locality.md) eliminates finite-derivative local crossover terms exactly. The residual general problem is regional entropy convergence and inherited gauge/global algebra, not an uncomputed scalar outer energy.

The authoritative target is [the fixed proposition](../input/101-ads4-boundary-f-inequality.md). The endpoint conventions in items 4 and 5 are essential: the sphere functional retains its inherited normalization and topological factors, and its real part is invariant under smooth boundary Weyl transformations with bulk parameters held fixed.

## Conditional implication

Let

\[
D(R)=S(\rho_R\Vert\sigma_R)
=\Delta\langle K_{\rm UV}\rangle-\Delta S(R),
\qquad
\Delta X=X_{\rm flow}-X_{\rm UV}.
\]

Here the regions are AdS causal wedges of boundary disks, compared on a common null cone. When the renormalized relative-entropy inequality applies, it reads \(D''(R)\geq0\) for a three-dimensional boundary. Define

\[
\mathscr C_D(R)=(1-R\partial_R)D(R).
\]

Then \(\mathscr C_D'(R)=-R D''(R)\leq0\). If the ultraviolet limit is zero and the infrared limit equals \(-\Delta F\), the proposed inequality follows. No positivity assumption about a subtracted finite part of \(D\) is needed.

The input's [entropic reference](../input/arxiv-2303.16935v2/source/draftv9.tex), Section 7, supplies the generic-AdS entropic direction. Its identification with the prescribed partition-function constant is the additional issue being investigated here. The route notes [entropic-bridge.md](entropic-bridge.md) and [entropic-uv.md](entropic-uv.md) derive the stress and subtraction terms.

## Angular quantization

At an invariant endpoint, cutting the Euclidean hyperbolic ball along an angular slice prepares an unnormalized operator \(\widetilde\rho_B\). Its trace is the same ball partition function if the cut and its sewing use the prescribed measure and global sectors. Formally,

\[
\widetilde\rho_B=e^{-K_B^{\rm un}},\qquad
\rho_B=\frac{e^{-K_B^{\rm un}}}{Z_B},\qquad
S_B=\langle K_B^{\rm un}\rangle-F_B.
\]

This is a thermal trace identity at angular period \(2\pi\); it does not require identifying a conical replica derivative with von Neumann entropy. In particular, curvature-induced contact terms must be assigned to the correct angular generator. A normalized hemisphere state cannot replace the unnormalized path integral, since it discards the constant that is to be compared.

For a Hilbert stress tensor with Lorentzian expectation \(\langle T^\mu{}_\nu\rangle=c_B\delta^\mu{}_{\nu}\), the round-cutoff bulk contribution is

\[
\langle K_{B,\rm bulk}^{\rm un}\rangle_{\rm FP}
=-V_4c_B,
\qquad V_4=\frac{4\pi^2L^4}{3}.
\]

The full generator can also contain a local horizon charge and a term at the asymptotic boundary. Write their real finite parts as \(Q_B\) and \(E_B\), respectively. The identity to establish with the actual regulator is therefore

\[
s_B=-F_B-V_4c_B+Q_B+E_B.
\]

Only relative versions of this equation are required; individual bulk ultraviolet divergences need not define absolute observables.

## Infrared entropy

The needed relation along the trajectory is

\[
\lim_{R\to\infty}(1-R\partial_R)\Delta S(R)
=s_{\rm IR}-s_{\rm UV}.
\]

Endpoint convergence of ordinary local correlators does not by itself prove this statement. Entropy is nonlinear, and the angular region reaches the ultraviolet boundary at every \(R\). The intended mechanism is that a finite crossover layer contributes a local functional of its intersection circle. In three boundary dimensions its leading contribution is a perimeter term; orientation-even higher curvature terms scale as inverse odd powers of \(R\). A real constant cannot arise from this local layer. Long-distance contributions should then be governed by the infrared endpoint, including its topological sector.

This locality argument is useful but is not yet a uniform estimate for arbitrary interacting bulk-boundary systems, marginally irrelevant infrared tails, or gauge algebras. The supplied endpoint source-functional and sewing convergence is stronger than correlator convergence and is the relevant hypothesis to use in a completion. One must still show how it controls the renormalized entropy limit rather than silently replacing it with that limit.

## Cutoff comparison

For a disk of coordinate radius \(R\), its bifurcation surface in Poincare coordinates is

\[
z^2+r^2=R^2,\qquad
dA=2\pi L^2\frac{R\,dz}{z^2}.
\]

A constant radial cutoff gives

\[
A(z\geq\epsilon)=2\pi L^2\left(\frac{R}{\epsilon}-1\right).
\]

On the round geodesic cutoff of the input, the same totally geodesic \(H^2\) has area

\[
A_{\rm round}=2\pi L^2\left(\frac1{\epsilon_{\rm round}}+
\frac{\epsilon_{\rm round}}4-1\right).
\]

Both have the finite term \(-2\pi L^2\). This directly supports the local scalar horizon-charge matching. It does not identify the finite part of a general nonlocal entropy functional merely by comparing areas.

## Outer boundary reduction

For a complete surface metric-response tensor on the round cutoff, rotational symmetry gives \(t^a{}_b=p\delta^a_b\). With the angular period included in the charge, geometry then gives

\[
2\pi\int_{C_\epsilon}\sqrt s\,N\,t^\tau{}_\tau
=\frac13\int_{S^3_\epsilon}\sqrt h\,t^a{}_a,
\]

up to the Lorentzian energy sign. Thus a trace Ward identity would control the finite surface energy, without requiring a separately conserved boundary stress tensor. The normal bulk stress \(c_Bg_{\mu\nu}\) has no finite contribution to this boundary Ward identity: its cutoff integral contains only odd defining-function powers.

The unresolved identification concerns the complete canonical surface charge. It may also contain bending responses, regulator-collar contributions, and dynamical operator counterterms. A local covariant expansion into boundary conformal operators would suffice: nonidentity primary one-points vanish on the conformal sphere, while polynomial identity contributions obey cutoff parity. The counterterm contract alone does not yet prove that this expansion accounts for the full renormalized canonical response. No explicit surviving term has been identified. The derivation and this precise qualification are also recorded in the entropic and counterexample route notes.

## Remaining implication

The stress calculation gives

\[
\lim_{R\to\infty}\mathscr C_{\Delta K,\rm bulk}(R)
=-V_4(c_{\rm IR}-c_{\rm UV}).
\]

If the horizon and outer boundary charges have the corresponding endpoint limits, the stress and charge terms cancel against those in \(s_{\rm IR}-s_{\rm UV}\), leaving

\[
\mathscr C_D(\infty)=F_{\rm IR}-F_{\rm UV}=-\Delta F.
\]

The task is consequently more precise than a direct assertion \(s_B=-F_B\), which is generally incorrect before energy and contact terms are accounted for. A completion must establish the entropy limit and all physical boundary contributions for the stated class. No endpoint-dependent improvement, bulk vacuum subtraction, or deletion of a topological factor is an admissible substitute.
