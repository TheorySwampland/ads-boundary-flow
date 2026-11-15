# Algebraic QNEC on an AdS horizon

The new algebraic QNEC result can remove the choice of an improved metric stress tensor from the *convexity* step of the candidate proof. Its application still requires a common normal representation for the flowing state and the ultraviolet vacuum, and a controlled limit when the full relative entropy diverges at the asymptotic boundary. Locality of the ultraviolet counterterms is enough to eliminate the final boundary-collar error, but does not by itself prove convergence of a localized entropy inequality.

## New source

[Thomas Faulkner, arXiv:2611.11920v1](https://arxiv.org/html/2611.11920v1), submitted 9 November 2026, proves relative-entropy convexity for a half-sided translation/modular inclusion. Theorem 1 removes the previous requirement of a purification with finite averaged null energy. It applies to normal states in the common representation, allowing extended-real relative entropy; an everywhere-infinite relative entropy gives only a vacuous inequality. Definition 2 specifies the half-sided modular inclusion, and Theorem 2 relates it to a positive translation generator. The weight extension, Theorem 8, gives convexity on intervals of finite relative entropy. A weight is an additional algebraic object, not a prescription for subtracting a divergent perimeter term. Section 5 explicitly distinguishes its physical application from the abstract theorem.

## Geometric construction at a spherical cut

Let $\mathcal A_0$ be the ultraviolet joint-system algebra of an AdS wedge with a spherical boundary ball. Its invariant vacuum is denoted by $\eta$. Use an affine parameter $v$ on the future horizon, with $v=0$ at the bifurcation surface, and transverse coordinate $y$.

The following are the physical inputs to the construction.

* The vacuum modular group of $\mathcal A_0$ acts as the AdS wedge boost, hence on the horizon as $v\mapsto e^{2\pi s}v$.
* Horizon-cut regions have isotonic algebras, including the boundary degrees of freedom where appropriate.
* The vacuum is cyclic and separating for the wedge algebra and cyclic for the smaller cut algebra.

The first input has the usual Euclidean angular-path-integral justification in the fixed ultraviolet theory. Reflection positivity and inherited sewing make this route natural, but merely knowing invariance of the smooth sphere partition function is not a substitute for the modular statement. The third input is the Reeh–Schlieder property for the relevant region. These are properties of the ultraviolet theory; no choice of stress-tensor improvement appears in them.

Choose a smooth profile $a(y)\geq0$, and let $\mathcal B=\mathcal A[a]$ denote the algebra to the future of the cut $v=a(y)$. The geometric boost gives

\[
\sigma_{\eta,\mathcal A_0}^{s}(\mathcal B)
=\mathcal A[e^{2\pi s}a]
\subseteq\mathcal A[a],
\qquad s\geq0.
\]

Thus $\mathcal B\subset\mathcal A_0$ is a half-sided modular inclusion. Its positive generator $P_a$ is determined algebraically by the difference of full modular logarithms; it need not be identified with an integral of a particular Hilbert stress tensor.

There is also a geometric identification of the resulting translated family. Normalize its algebra at translation parameter one to be $\mathcal B$. The modular dilation relation then gives, for $t>0$,

\[
\mathcal A_t=\mathcal A[t\,a].
\]

Consequently, for a common normal state $\rho$, finite relative entropy obeys

\[
t\longmapsto
D\!\left(\rho|_{\mathcal A[t a]}\,\middle\|\,
\eta|_{\mathcal A[t a]}\right)
\quad\text{convex}.
\]

This is a concrete improvement-independent implication. A finite-null-energy purification is no longer a separate assumption.

The construction can be repeated with any spherical cut as the bifurcation cut of its corresponding AdS wedge. Therefore, to derive the shape inequality *at spheres*, one need not first prove that the modular group of an arbitrary nonspherical cut acts geometrically. Such a stronger statement would be needed to establish a complete arbitrary-cut flow by this route.

## Reflecting boundary

The ultraviolet boundary condition is preserved by the AdS wedge isometry, so it is compatible with the geometric modular group. A flow state need not preserve that isometry: the algebraic theorem only requires it to be a state in the ultraviolet representation.

For deformations supported in a compact part of the horizon with $z\geq\delta>0$, the reflecting boundary is not moved. Causal propagation, isotony and the time-slice property are then those of the fixed joint theory. Reflection at the AdS boundary does not alone invalidate the inclusion. Conversely, treating the horizon as an autonomous tensor factor would discard the very boundary and global-sector information that the problem requires retaining.

An asymptotic boundary cutoff generally destroys the exact AdS wedge modular symmetry. One cannot assume that a finite-cutoff lattice relative entropy is an exact HST family and then invoke the continuum theorem without a limiting argument.

## From affine convexity to the spherical inequality

On the Poincaré null cone, an affine parameter along a fixed angular generator satisfies

\[
s=s_0-\frac{L^2}{r\sin^2\theta}.
\]

Converting affine convexity to variations of the radial cut produces the kernel combination $r S_{12}+2\delta S_1$ used in [the ultraviolet note](entropic-uv.md). Boundary Lorentz invariance supplies the independent kernel identity needed for $S_{\rm rel}''(R)\geq0$.

One must retain the off-diagonal input as well: convexity along every nonnegative profile does not by itself imply that every off-diagonal kernel entry is positive. The standard proof uses SSA together with the ultraviolet vacuum Markov property, or equivalently the cancellation of the corresponding modular-Hamiltonian SSA combination. The broad generic-AdS statement in [arXiv:2303.16935v2, Section 7](../input/arxiv-2303.16935v2/source/draftv9.tex) is the baseline for that step. The new HST theorem strengthens the convexity ingredient; it is not, on its own, an arbitrary-cut Markov theorem.

## Normality and infinite relative entropy

Three conditions must not be conflated.

1. The flow and ultraviolet states have locally equivalent descriptions on bounded bulk regions away from the AdS boundary.
2. The flow state is normal on the full wedge algebra in the ultraviolet vacuum representation.
3. Its relative entropy on that algebra is finite.

The first does not imply the second for a region extending to the asymptotic boundary; the second does not imply the third. In ordinary local three-dimensional flows, the familiar null relative-entropy finiteness threshold is $\Delta<5/2$. The present class permits the entire range $\Delta<3$ and is not assumed to have finite raw null relative entropy.

The new theorem still allows $D(t)=+\infty$ throughout an interval. Convexity of this extended-real function does not imply convexity of a renormalized finite part. In particular, the paper's normal-state approximation procedure does not automatically identify its limiting relative entropy with the local perimeter-subtracted expression used in the candidate F proof.

The weight construction does not remove this problem automatically. It would require an explicit normal semifinite faithful weight implementing the ultraviolet modular flow in the flow-state representation, with the required semifiniteness on the cut subalgebras. Even with such a weight, the stated convexity result needs an interval with finite relative entropy. Those data are not supplied by the admissibility assumptions.

## Localized route and precise missing lemma

A promising way to avoid the full wedge divergence is to apply the inequality only to shape deformations supported at $z\geq\delta$, while canceling the unchanged exterior before taking the boundary limit.

The needed statement can be formulated as follows.

> For the flowing vacuum, localized null deformations admit common normal approximations whose relative-entropy Jensen deficits converge to the corresponding local shape functional. The approximation must leave the ultraviolet reference algebra and its modular inclusion fixed. The limit must be compatible with cancellation of the unchanged exterior and with the specified order of bulk and boundary cutoff removal.

For an affine profile and three cut parameters, a suitable deficit is

\[
\mathcal J_\rho(t_1,t_2;\alpha)
=\alpha D_\rho(t_1)+(1-\alpha)D_\rho(t_2)
-D_\rho(\alpha t_1+(1-\alpha)t_2),
\qquad 0<\alpha<1.
\]

Each finite normal approximation has $\mathcal J_\rho\geq0$. Convergence of the *deficit* suffices to pass the sign; separate convergence of its three relative entropies is unnecessary. However, this construction must be proved before interpreting an $\infty-\infty$ combination as a finite deficit.

Local normality and the split property can supply normal approximations on successively larger interior regions. They do not, by themselves, prove convergence of $\mathcal J_\rho$, because relative entropy is unbounded and entropy variations can retain correlations with the exterior. This is the precise remaining physical/algebraic input. The new paper removes a finite-null-energy assumption for already normal HST states, but does not prove this boundary-flow localization lemma.

## Boundary collar estimate

Once the localized inequality and its local renormalization have been established, the asymptotic collar itself is controlled for every relevant perturbation. Let

\[
p=\sum_a n_a(3-\Delta_a)>0.
\]

A coupling-dependent perimeter coefficient has the form

\[
A_\epsilon=O\!\left(\epsilon^{p-1}(\log\epsilon)^q\right)
\]

at a given perturbative order, including logarithmic resonances. On the cut $z=\epsilon$, the boundary-circle radius differs from $R$ by

\[
\sqrt{R^2-\epsilon^2}-R
=-\frac{\epsilon^2}{2R}+O(\epsilon^4/R^3).
\]

After removing the exact perimeter term $A_\epsilon R$, its residual contribution is

\[
O\!\left(\frac{\epsilon^{p+1}(\log\epsilon)^q}{R}\right),
\]

and its second $R$ derivative is

\[
O\!\left(\frac{\epsilon^{p+1}(\log\epsilon)^q}{R^3}\right).
\]

Both vanish locally uniformly for $R>0$. The same exponent occurs for a curvature-squared counterterm on the entangling curve. At coincidence, the geometric multiplier of the diagonal kernel vanishes quadratically near the boundary:

\[
1-|\widehat x^\parallel|^2
=\sin^2\theta=\frac{z^2}{R^2}.
\]

This suppresses the local boundary contact contribution. Terms with no coupling insertion are common ultraviolet data and cancel in the relative comparison. Thus no extra dimension restriction emerges from this collar estimate. The estimate controls local terms; it is not a bound on an unproved nonlocal remainder of the entropy-deficit limit.

## Consequence for the research direction

The improvement problem and the divergence problem can be separated. Canonical algebraic convexity is independent of how the metric stress tensor is improved. The endpoint modular energy still has to be related to the fixed action, with its appropriate surface terms. For the full admissible flow class, the shortest remaining analytic target in the convexity step is the localized-deficit convergence lemma above, followed by the already favorable boundary-collar estimate.
