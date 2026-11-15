# Ultraviolet subtraction in the entropic route

The restriction to relevant boundary perturbations of dimension below $5/2$ is not necessary for extracting the three-dimensional entropic charge, although it can be necessary for the *unsubtracted* null relative entropy to be finite. A perimeter subtraction removes the ultraviolet obstruction without changing the differential inequality or its endpoint constant. The algebra below also removes the need to assume a power-law rate of approach of the bulk stress one-point function to its infrared limit. These are conditional ingredients of the entropic proof route; matching the resulting charge to the specified partition function, including every surface and global-sector contribution, remains a separate requirement.

The later [algebraic QNEC analysis](algebraic-qnec.md) makes an important logical qualification precise: the perimeter subtraction and collar power counting do not themselves prove convexity of a finite part when the raw relative entropy is infinite. The missing implication is convergence of localized relative-entropy deficits in a common normal approximation. Once that implication is established, the calculations here apply throughout $\Delta<3$; no extra restriction arises from the local cutoff terms.

## Source and scope

The baseline is [Casini, Salazar Landea and Torroba, arXiv:2303.16935v2](../input/arxiv-2303.16935v2/source/draftv9.tex), especially Sections 2.2, 5.2, 5.3 and 7. Their boundary-dimension-three inequality is

\[
S_{\rm rel}''(R)\geq0.
\]

Section 7 extends the geometric argument to a generic QFT on AdS, using QNEC on the nonexpanding horizons associated with boundary null cones. It does not provide the complete partition-function comparison required in the present problem.

[Casini, Testé and Torroba, arXiv:1611.00016, Sections 2.4 and 2.5](https://arxiv.org/html/1611.00016#S2.SS4), discuss the ultraviolet convergence of relative entropy in an ordinary local $d$-dimensional RG flow. For a perturbation of dimension $\Delta$, the null limit has a possible area contribution $g^2R^{d-2}\epsilon^{d+2-2\Delta}$; the raw quantity is finite for $\Delta<(d+2)/2$. This observation must not be promoted to a restriction on the F theorem itself.

## Geometric reason for the same inequality in AdS

In Poincaré AdS, let $r^2=z^2+|x|^2$, and consider the null cone $t=r-R_0$. At a fixed angle $z=r\sin\theta$, an affine parameter $s$ satisfies

\[
\frac{ds}{dr}=\frac{L^2}{r^2\sin^2\theta},
\qquad s=s_0-\frac{L^2}{r\sin^2\theta}.
\]

The transverse metric of this horizon is independent of $r$. Thus it is nonexpanding. Convexity under affine null translations gives, after converting from $s$ to $r$, a diagonal kernel contribution proportional to

\[
r\,S_{12}+2\delta\,S_1.
\]

This is the same combination used in Section 5.2 of the baseline paper. Boundary Lorentz invariance supplies the other kernel identity; integrating with $1-\widehat x_1^\parallel\cdot\widehat x_2^\parallel$ yields $R S_{\rm rel}''(R)\geq0$ when the boundary has dimension three. At the boundary, the multiplier vanishes at coincidence. Only the off-diagonal SSA inequality is needed there; one does not need a separate boundary QNEC or a local conserved boundary stress tensor.

This derivation uses the canonical relative-entropy/QNEC construction, including its correct surface terms. It does not establish that an arbitrary improved metric stress tensor can be inserted in QNEC without modification.

## Local ultraviolet subtraction

Write $y_a=3-\Delta_a>0$. A local entropy counterterm supported on a smooth boundary entangling curve has the schematic form

\[
\lambda_1^{n_1}\cdots\lambda_k^{n_k}
\epsilon^{\sum_a n_a y_a+2j-1}
\int ds\,\mathcal I_{2j},
\]

where $\mathcal I_{2j}$ is a polynomial geometric invariant with $2j$ derivatives. Fixed dimensionless bulk parameters may multiply its coefficient. For $j\geq1$, the cutoff power is positive, so such a term does not produce a new ultraviolet divergence. The $j=0$ term is proportional to the curve length. The same conclusion holds for logarithmic resonances and mixed relevant couplings. An odd normal extrinsic-curvature term cannot produce a universal constant: it changes sign under exchange of a region and its complement, whereas vacuum entropy does not. This argument assumes the usual local, complement-symmetric entropy regulator inherited from the ultraviolet theory.

Consequently, any coupling-dependent boundary ultraviolet divergence has the circular form

\[
S_{{\rm rel},\epsilon}(R)=A(\epsilon,\lambda)R+s(R)+o(1).
\]

Neither $s''(R)$ nor

\[
\mathcal C(R)=(1-R\partial_R)s(R)
\]

depends on $A$. Along a null cone in three boundary dimensions, the length of a deformed entangling curve is exactly $\int d\varphi\,\gamma(\varphi)$. Its local Hessian vanishes, so the perimeter divergence does not affect the shape-kernel proof either. At a finite bulk radial cutoff, the circular radius is $\sqrt{R^2-\epsilon^2}$; the difference from $R$ produces terms vanishing as the cutoff is removed for relevant perturbations.

This is not permission to subtract arbitrary finite functions of $R$ from an inequality. Only the local perimeter term, which lies in the exact kernel of the relevant differential operators, has been removed. The resulting $s$ need not itself be a positive relative entropy.

## Exact modular-energy simplification

Accept the bulk modular integral derived in the entropic bridge route, and set

\[
K=\frac{2\pi^2L^4}{3},\qquad
V_4=2K=\frac{4\pi^2L^4}{3}.
\]

With a radial cutoff independent of $R$,

\[
H_\epsilon(R)=\frac K R\int_\epsilon^R dz\,\frac{f'(z)}z(R-z)^2.
\]

Define $A=\int_\epsilon^R f'(z)dz/z$, $B=\int_\epsilon^R f'(z)dz$, and $D=\int_\epsilon^R zf'(z)dz$. Then $H_\epsilon=K(RA-2B+D/R)$, and the endpoint terms cancel on differentiation:

\[
\partial_RH_\epsilon=K(A-D/R^2).
\]

An integration by parts gives the exact identity

\[
\boxed{
(1-R\partial_R)H_\epsilon(R)
=-\frac{V_4}{R}\int_\epsilon^R dz\,[f(z)-f(\epsilon)].
}
\]

If $f(z)\to f_{\rm UV}$ as $z\downarrow0$, this has the cutoff-independent limit

\[
\mathcal C_H(R)=-\frac{V_4}{R}\int_0^R dz\,[f(z)-f_{\rm UV}].
\]

Thus $\mathcal C_H(0)=0$. If also $f(z)\to f_{\rm IR}$ as $z\to\infty$, ordinary convergence of Cesàro means yields

\[
\mathcal C_H(\infty)=-V_4(f_{\rm IR}-f_{\rm UV}).
\]

No integrability of $f'(z)/z$ at zero and no power-law infrared decay are required. This is stronger than first expanding $H(R)$ into a linear term plus a constant. Surface contributions to the modular Hamiltonian have not been included in this identity.

## Sign extraction

If the subtracted relative entropy obeys $s''(R)\geq0$, then

\[
\mathcal C'(R)=-R s''(R)\leq0.
\]

The relevant ultraviolet perturbations give $\mathcal C(0)=0$: their dimensionless strengths vanish as positive powers of $R$, with logarithms allowed. A perimeter term or a perimeter logarithm does not obstruct this limit. If the endpoint bridge establishes

\[
\mathcal C(\infty)=F_{\rm IR}-F_{\rm UV},
\]

the desired inequality follows. Positivity of a finite part of $S_{\rm rel}$ is neither asserted nor needed.

## Remaining requirement

The formal ultraviolet and sign argument is compatible with the whole range $\Delta_a<3$, additional local boundary fields, and inherited topological sectors. It does not by itself prove the following facts for every theory in the proposition:

* The same ultraviolet regulator yields the canonical QNEC/relative-entropy inequality and the stated local subtraction, after removing the bulk proper-length cutoff first.
* Every bulk stress improvement, curvature coupling, gauge constraint and horizon surface term is treated consistently in both the modular energy and the endpoint entropy.
* The inherited full joint-system algebra retains all global-sector contributions needed to match the sphere functional. An argument using only local separated-point boundary correlators cannot establish this.
* The entropy combination has the asserted infrared limit when the endpoint is defined only through the smooth sphere functional; the existence of the smooth sphere finite part alone is not a proof of a replica or thermal comparison.

These are the remaining comparison questions, rather than a need to exclude perturbations with $5/2\leq\Delta<3$.
