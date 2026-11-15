# Counterexample route

Status: no admissible counterexample found. The main result of this route is a conditional classical sum rule which excludes a simple vacuum-energy mechanism. It does not settle the quantum proposition. Recorded 2026-11-15.

## Scope

The target and all admissibility conditions are those in [the fixed proposition](../input/101-ads4-boundary-f-inequality.md), read together with [the entry](../ENTRY.md). In particular, independent endpoint normalizations, discarded topological factors, changes of bulk coupling along a trajectory, and an unstable or nonunitary endpoint do not count as counterexamples.

## Classical radial sum rule

Consider the following restricted semiclassical situation. The fixed bulk action is

\[
I=\frac{1}{g^2}\int_{H^4_L}\sqrt g\left[\frac12G_{ij}(\phi)\partial_\mu\phi^i\partial^\mu\phi^j+V(\phi)\right],
\]

with a positive target metric \(G_{ij}\). Fixed nondifferential curvature couplings can be absorbed into the effective potential on the specified exact AdS background. Suppose a translation-invariant planar RG saddle is a regular profile \(\phi(z)\) approaching constant extrema \(\phi_{\mathrm{UV}}\) and \(\phi_{\mathrm{IR}}\) as \(z\to0\) and \(z\to\infty\), with vanishing radial derivatives at both ends.

In Poincaré coordinates, put \(t=\log(z/z_0)\). The field equation becomes

\[
D_t\dot\phi^i-3\dot\phi^i=L^2G^{ij}\partial_jV.
\]

Define the mechanical energy

\[
E(t)=\frac12G_{ij}\dot\phi^i\dot\phi^j-L^2V(\phi).
\]

Metric compatibility gives the exact classical identity

\[
\frac{dE}{dt}=3G_{ij}\dot\phi^i\dot\phi^j.
\]

Consequently,

\[
V(\phi_{\mathrm{UV}})-V(\phi_{\mathrm{IR}})
=\frac{3}{L^2}\int_{-\infty}^{\infty}dt\,G_{ij}\dot\phi^i\dot\phi^j\geq0.
\]

This argument does not assume that the bulk potential has a flat-space stable vacuum at the ultraviolet extremum. It uses the existence of the specified regular AdS interpolation and positivity of the kinetic metric.

For a constant endpoint saddle, the classical action is its potential density times the regulated hyperbolic volume. In the exact cutoff convention of the problem,

\[
\begin{aligned}
\operatorname{Vol}(z\geq\epsilon)
&=2\pi^2L^4\int_\epsilon^2dz\,z^{-4}(1-z^2/4)^3\\
&=2\pi^2L^4\left(\frac{1}{3\epsilon^3}-\frac{3}{4\epsilon}+\frac23+O(\epsilon)\right).
\end{aligned}
\]

Hence \(\operatorname{Vol}_{\mathrm{ren}}(H^4_L)=4\pi^2L^4/3\). If no additional endpoint boundary saddle has a finite classical contribution, the leading free-energy difference is

\[
\boxed{
\Delta F_{\mathrm{cl}}
=\frac{4\pi^2L^2}{g^2}\int_{-\infty}^{\infty}dt\,G_{ij}\dot\phi^i\dot\phi^j\geq0.
}
\]

The qualification about the endpoint boundary action matters: the derivation concerns constant bulk saddles with the stated inherited normalization and geometric subtraction, not arbitrary additional dynamical boundary sectors. Scalar-dependent boundary interactions must be included explicitly if present. Quantum fluctuation determinants and nonlocal quantum effective actions are not covered.

## Explicit interpolation

A useful analytic example of the mechanism takes one scalar, \(G=1\), and

\[
\dot\phi=w(\phi),\qquad w(\phi)=a\phi(1-\phi/v),\qquad a>0.
\]

Set

\[
L^2[V(\phi)-V(0)]
=\frac12a^2\phi^2(1-\phi/v)^2
-\frac{3a}{2}\phi^2+\frac{a}{v}\phi^3.
\]

Then \(L^2V'=ww'-3w\), so

\[
\phi(z)=\frac{v(z/z_0)^a}{1+(z/z_0)^a}
\]

solves the second-order equation. The endpoint values obey

\[
m^2_{\mathrm{UV}}L^2=a(a-3),\qquad
m^2_{\mathrm{IR}}L^2=a(a+3),\qquad
V(0)-V(v)=\frac{av^2}{2L^2}.
\]

For \(0<a<3/2\), the ultraviolet standard-quantization dimension is \(3-a<3\), and the ultraviolet mass is above the Breitenlohner–Freedman bound. The infrared scalar dimension is \(3+a>3\). The integral is \(\int dt\,\dot\phi^2=av^2/6\), reproducing the sum rule.

This is an illustrative classical saddle, not a certified admissible datum: nonperturbative stability, a UV-complete interacting four-dimensional realization, and the complete endpoint functional have not been established. In particular, the quartic polynomial alone does not establish the required UV completion.

## Improvement diagnostic

For a Gaussian scalar, the exact-hyperbolic action depends on the combination

\[
m_{\mathrm{eff}}^2=m_0^2-12\xi/L^2.
\]

Changing the split between \(m_0^2\) and \(\xi\) at fixed \(m_{\mathrm{eff}}^2\), while preserving the same regulated boundary action, boundary condition, and measure, leaves the endpoint determinants unchanged. Equivalently, an added bulk term proportional to \((R+12/L_0^2)\phi^2\), with fixed \(L_0=L\), vanishes on the chosen exact hyperbolic background.

Metric variations away from that background can nevertheless change stress-tensor improvements and curvature-contact terms on a replica cone. This is a diagnostic for an overly quick entropy/free-energy identification; it is not a mechanism for changing the target \(\Delta F\). A new \(K\phi^2\) boundary completion cannot be added silently: if it changes the total regulated boundary action or physical boundary condition, the premise of equal determinants fails. Likewise, varying \(\xi\) along a trajectory is forbidden by the fixed-bulk hypothesis.

The supplied [Bason et al. source](../input/arxiv-2512.18392v1/source/DraftPRL.tex), its discussion of stress-tensor improvement and supplemental double-trace section, is directly relevant to this distinction.

## Gaussian and topological candidate

The seemingly reversed Gaussian flow obtained by coupling a local boundary scalar \(\chi\) to a standard-quantization bulk boundary operator \(\widehat O_+\) is covered in [the Gaussian route](gaussian-route.md). Its free-energy drop is \(F_{\mathrm{scalar}}-A(\nu)\), not \(-A(\nu)\): the ultraviolet boundary field must be retained. The coupling is relevant for \(0<\nu<1\), precisely the range where the difference is nonnegative. Omitting that ultraviolet factor produces a false counterexample.

Similarly, a pure irreducible topological boundary condition with a unique sphere vacuum generally has no nonidentity local scalar perturbation that can start the required flow. A critical boundary theory flowing to topological order remains a possible physical class, but the ultraviolet critical factor and all surviving topological factors must be retained. No actual trajectory with negative relative finite part was obtained from this idea.

## Quantum obstruction and next direction

For a translation-invariant quantum expectation value, write \(\langle T^z{}_z\rangle=A(z)\) and \(\langle T^a{}_b\rangle=B(z)\delta^a_b\). Stress conservation gives

\[
\frac{dA}{d\log z}=3(A-B).
\]

The classical positivity argument uses \(A-B=L^{-2}G_{ij}\dot\phi^i\dot\phi^j\). There is no pointwise positivity theorem for its general quantum replacement. Moreover, an elementary affine integral along the radial null geodesic weights \(A-B\) by \(dz\), whereas this endpoint difference weights it by \(dz/z\). Standard averaged null-energy positivity therefore does not directly supply the missing step. Even an ordering of endpoint vacuum stress would require a further relation to the endpoint free-energy constant.

The most useful counterexample search would now target interacting quantum boundary flows with a controllable finite sphere functional, rather than independently tunable constant potentials or improvement conventions. Long-range scalar models are concrete candidates. The primary paper [Benedetti et al., arXiv:2111.11792v2](https://arxiv.org/abs/2111.11792v2) gives a nonunitary generalized-free counterexample outside the scalar unitarity range and positive tests for its interacting melonic model. This does not provide an admissible counterexample here. The newer [Benfatto–Zanusso, arXiv:2605.21326v3](https://arxiv.org/abs/2605.21326v3) supplies leading-order matching of a perturbative gradient quantity to sphere free energy for long-range multiscalar models; it is a promising positive-evidence input, not a general proof.

## Outer boundary energy

A follow-up task asks whether an outer asymptotic surface charge can obstruct the entropic route. In that route the schematic endpoint relation is

\[
S_{B,\mathrm{univ}}=-F_B-V_4c_B+Q_{\mathrm{horizon},B}+E_{\mathrm{outer},B},
\qquad V_4=4\pi^2L^4/3,
\]

where \(\langle T_{\mu\nu}\rangle=c_Bg_{\mu\nu}\), and the outer charge includes the angular inverse temperature \(\beta=2\pi\). The bulk and local horizon contributions are treated by the entropic route; this subsection only studies the outer term. No nonzero admissible outer term has been found.

### Round surface identity

The round geodesic cutoff has metric

\[
h=r_\epsilon^2\bigl[d\theta^2+\sin^2\theta\,d\tau^2+\cos^2\theta\,d\varphi^2\bigr],
\quad 0\leq\theta\leq\pi/2,
\quad \tau,\varphi\sim\tau,\varphi+2\pi.
\]

Let \(t^a{}_b\) denote the full symmetric surface metric response, including the interaction terms of any explicit boundary fields. Rotational invariance implies

\[
\langle t^a{}_b\rangle=p_\epsilon\delta^a_b.
\]

The angular energy charge on \(C_\epsilon=\{\tau=0\}\) therefore satisfies

\[
\begin{aligned}
E_{\mathrm{metric},\epsilon}
&=2\pi\int_{C_\epsilon}\sqrt s\,N\,\langle t^\tau{}_\tau\rangle\\
&=\int_{S^3_\epsilon}\sqrt h\,p_\epsilon
=\frac13\int_{S^3_\epsilon}\sqrt h\,\langle t^a{}_a\rangle.
\end{aligned}
\]

An overall Euclidean sign depends on the stress convention and is irrelevant to the proposed vanishing. This identity does not require that the surface tensor be separately conserved or that the boundary effective theory have an autonomous local stress tensor. It only requires identifying the canonical surface energy with the metric-response charge, including the usual improvement and bending terms consistently.

For a decoupled local three-dimensional CFT this already suffices: its Weyl Ward identity gives vanishing real trace on \(S^3\), so the real universal outer energy is zero. This includes its full interacting action, not merely the expectation of an isolated Lagrangian term. A topological factor has metric-independent real partition function and zero metric energy while its contribution to \(F\) remains present.

### Coupled radial Ward identity

In a coupled bulk–boundary system, a boundary Weyl change is a PBH radial change, so its Ward identity also includes the normal bulk response and variations of extrinsic-curvature sources. The normal bulk term at an invariant endpoint is controlled by \(c_B\). On the exact geodesic cutoff its integrated expansion has powers \(\epsilon^{-3+2n}\), hence zero finite part.

After isolating that identity term, the supplied Bason et al. analysis describes the boundary trace combination schematically by

\[
\widehat\Theta=-\bigl(\widehat\Sigma+\widehat h^{ab}\widehat\tau_{ab}\bigr),
\]

where \(\widehat\Sigma\) is the coefficient at order \(z^3\) in the normal bulk stress. Exact endpoint invariance gives no such coefficient in its one-point function once the constant \(c_B\) and even geometric terms are removed. If \(\widehat\tau\) is identified with the complete renormalized canonical surface response, the zero-source Weyl Ward identity and isotropy yield \(\langle\widehat\tau_{ab}\rangle=0\), and therefore \(E_{\mathrm{outer},\mathrm{univ}}=0\).

This last identification is the substantive step; it is not justified merely by quoting the trace formula. The tensor entering the boundary expansion of the bulk stress can have conserved additions, while a physical surface charge must also retain explicit boundary fields and all inherited corner terms.

### Dynamical bending term

Purely geometric parity is insufficient by itself. For example, if \(K\) denotes the trace of the cutoff extrinsic curvature, then \(K-3/L=O(\epsilon^2)\). A surface term containing this factor and an operator with boundary scaling dimension one can have the total order \(\epsilon^3\), which survives the \(\epsilon^{-3}\) measure. Thus the statement that all operator terms have even cutoff expansions would be false.

A stronger sufficient argument is available. Suppose the complete renormalized local surface response admits a covariant expansion in boundary conformal operators. In the unique invariant vacuum, every nonidentity conformal primary has zero one-point function on the conformal sphere; its covariant descendants have zero one-point as well. Thus the potential dimension-one bending contribution vanishes. The same argument removes a marginal dimension-three operator contribution. Residual local identity terms are polynomial geometric terms and obey the parity argument; the allowed parity-odd gravitational term affects only the phase. This argument does not discard extra boundary degrees of freedom or assume that their individual kinetic and interaction contributions vanish before renormalization.

### Remaining lemma

The strongest conclusion of this follow-up is conditional: the outer term vanishes if the full canonical surface charge can be represented by the above metric response and covariant local boundary-operator expansion, with collar, bending, improvement, and corner contributions retained. Locality of the specified joint bulk–boundary theory and its common covariant regulator make this a plausible lemma. However, the proposition explicitly imposes locality of counterterms; that condition alone is not a proof of the required representation of the entire finite canonical surface response. The effective boundary theory may be nonlocal, so one must establish the representation before integrating out the bulk, or supply an equivalent Ward argument that retains its response.

An actual proof should derive this lemma from the joint regulated action and inherited sewing prescription. A counterexample would need to exhibit a real finite canonical collar or surface response outside that representation while satisfying the endpoint smooth Weyl identity. Neither outcome has been established here. The missing lemma, rather than an exhibited negative flow, is the present obstruction in this route.
