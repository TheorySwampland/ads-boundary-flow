# Localized entropy loss and the null energy form

A finite null-energy *purification* gives a concrete way to define relative-entropy losses and convexity deficits even when the absolute relative entropy is infinite. The construction below is continuous in the form domain of the half-sided translation generator. It improves the previous localized-deficit proposal by replacing an unspecified entropy-continuity assumption with an explicit sufficient condition. A separate positive-resolvent construction also defines an entropy loss, but equality of the two extensions has not been established here.

This work strengthens the algebraic route in [algebraic-qnec.md](algebraic-qnec.md). The authoritative problem already accepts generic-AdS entropic irreversibility as baseline. The additional conditions below are needed to reconstruct or strengthen that baseline directly from HST machinery; they are not additional obstacles that must be solved before using the accepted entropic endpoint ordering. Even taking that ordering as given, identification of its endpoint charge with the specified partition-function finite part remains necessary.

## Algebraic input

Let $\mathcal A_V$ be a decreasing HST family on a common Hilbert space, with invariant reference vector $\eta$ and positive generator $P$. For a normal state $\rho$, define

\[
\Theta_\rho(V)
=\inf_{\phi:\,\omega_\phi|_{\mathcal A_V}=\rho|_{\mathcal A_V}}
\|\sqrt P\,\phi\|^2.
\]

The source is [Faulkner, arXiv:2611.11920v1](https://arxiv.org/html/2611.11920v1), especially Theorem 4, Lemma 12 and the finite-relative-entropy integral relation. The needed facts are: $\Theta$ is lower semicontinuous in the normal-state norm and decreases with $V$; for a vector $\psi$ in the form domain,

\[
\Theta_\psi(V)+\Theta_\psi(V')=\|\sqrt P\,\psi\|^2;
\]

finite relative-entropy differences equal $2\pi\int\Theta$; and a normal state has approximants with finite relative entropy and finite $\Theta$, converging in norm with convergence of $\Theta$. Its natural-cone representative $\xi_\rho$ has $\|\sqrt P\,\xi_\rho\|^2=2\Theta_\rho$ when this is finite.

## Form-continuity lemma

Fix an interval $V_0\leq V\leq V_1$. Suppose

\[
\psi_n\longrightarrow\psi,\qquad
\sqrt P\,\psi_n\longrightarrow\sqrt P\,\psi
\]

in Hilbert-space norm. Assume that the approximating states have finite relative entropy at $V_0$. The limiting state may have infinite relative entropy at every cut.

Then, at every fixed $V$,

\[
\boxed{\ \Theta_{\psi_n}(V)\longrightarrow\Theta_\psi(V)\ }.
\]

To prove this, put $E_n=\|\sqrt P\,\psi_n\|^2$ and $E=\|\sqrt P\,\psi\|^2$. Strong vector convergence implies norm convergence of the restricted states on both $\mathcal A_V$ and $\mathcal A_V'$. Lower semicontinuity gives

\[
\Theta_\psi(V)\leq\liminf_n\Theta_{\psi_n}(V),
\qquad
\Theta_\psi(V')\leq\liminf_n\Theta_{\psi_n}(V').
\]

The duality identity and $E_n\to E$ also imply

\[
\limsup_n\Theta_{\psi_n}(V)
=\limsup_n\bigl(E_n-\Theta_{\psi_n}(V')\bigr)
\leq E-\Theta_\psi(V')
=\Theta_\psi(V).
\]

The two bounds prove convergence. Moreover, $0\leq\Theta_{\psi_n}(V)\leq E_n$, so dominated convergence applies on every finite cut interval.

It follows that

\[
\boxed{
\lim_n\left[D_{\psi_n}(V_a)-D_{\psi_n}(V_b)\right]
=2\pi\int_{V_a}^{V_b}\Theta_\psi(V)\,dV,
\qquad V_0\leq V_a<V_b\leq V_1.
}
\]

This limit is independent of the chosen finite-relative-entropy approximation provided the approximation converges in the same null-energy form norm. It is nonnegative, additive over adjacent intervals, and bounded by

\[
0\leq\mathcal L_\Theta(V_a,V_b)
\leq2\pi(V_b-V_a)E.
\]

No subtraction of two infinite relative entropies occurs.

## Existence of the required approximation

For a normal state on $\mathcal A_{V_0}$, the sufficient condition can be reduced to

\[
\Theta_\rho(V_0)<\infty.
\]

Choose the approximating states supplied by Theorem 4 and take their natural-cone vectors $\xi_n$. Normal-state convergence implies $\xi_n\to\xi_\rho$. The natural-cone energy identity gives

\[
\|\sqrt P\,\xi_n\|^2
=2\Theta_{\rho_n}(V_0)
\longrightarrow2\Theta_\rho(V_0)
=\|\sqrt P\,\xi_\rho\|^2.
\]

For a closed positive quadratic form, convergence of vectors together with convergence of their form norms implies convergence in the form domain: boundedness gives weak convergence of $\sqrt P\,\xi_n$ to $\sqrt P\,\xi_\rho$, and convergence of norms makes that convergence strong. Thus the preceding lemma applies.

The resulting $\mathcal L_\Theta$ depends only on the state on $\mathcal A_{V_0}$: all restrictions at later cuts are fixed, and the variational definition of each $\Theta_\rho(V)$ is independent of the purification originally used to specify that state.

This establishes a sufficient extension of relative-entropy *loss* beyond the finite-$D$ regime. It does not prove that every admissible boundary-flow vacuum is normal on the relevant parent algebra or has finite $\Theta$ there.

## Convexity deficit

Let $V_m=\alpha V_a+(1-\alpha)V_b$ with $0<\alpha<1$. The finite-state Jensen deficit has the limit

\[
\begin{aligned}
\mathcal J_\Theta
&=\alpha\mathcal L_\Theta(V_a,V_m)
-(1-\alpha)\mathcal L_\Theta(V_m,V_b)\\
&=2\pi\left[
\alpha\int_{V_a}^{V_m}\Theta_\rho(V)\,dV
-(1-\alpha)\int_{V_m}^{V_b}\Theta_\rho(V)\,dV
\right]\geq0.
\end{aligned}
\]

The sign follows because $\Theta_\rho$ decreases and the two interval lengths are $(1-\alpha)(V_b-V_a)$ and $\alpha(V_b-V_a)$. Hence convexity passes to a finite, canonical deficit even if every absolute $D_\rho(V)$ is infinite. This is the desired sign-passing mechanism under the explicit form-domain condition.

For a shape profile supported away from the asymptotic boundary, any divergent boundary term independent of the profile parameter cancels from this deficit before taking the limit. To identify a physical cutoff calculation with $\mathcal J_\Theta$, one still needs either form-domain convergence of its purifications or another argument giving the same loss. The theorem does not identify an arbitrary finite-part prescription with this extension.

## A positive resolvent loss

There is another useful construction suggested by the proof of Faulkner's Lemma 17. For $\mathcal B\subset\mathcal A$, use the common standard representation and the natural-cone vector $\xi_\rho$. Include the support projections and embeddings of the smaller relative modular operator as in that proof. The resolvent difference is positive in the required quadratic form. Therefore

\[
\mathcal L_{\rm res}(\rho;\mathcal A,\mathcal B)
=\sup_{\beta>1}
\int_{1/\beta}^{\beta}dt\,
\left\langle\xi_\rho,
\left[(t+\Delta_{\mathcal A})^{-1}
-(t+\Delta_{\mathcal B})^{-1}\right]\xi_\rho
\right\rangle
\]

defines a nonnegative extended-real quantity, including when both ordinary relative entropies are infinite. Bounded-resolvent continuity followed by the supremum makes it lower semicontinuous. When the ordinary entropy loss is defined without an $\infty-\infty$ ambiguity, the resolvent integral gives that loss.

For the form-convergent approximations above,

\[
0\leq\mathcal L_{\rm res}
\leq\liminf_n\mathcal L_{\rm res}(\rho_n)
=\mathcal L_\Theta<\infty.
\]

Thus the form-domain condition also bounds this positive resolvent loss. Equality $\mathcal L_{\rm res}=\mathcal L_\Theta$ in the infinite-entropy case is not established by lower semicontinuity alone. Neither is convexity of the resolvent loss as a function of the cut. These should not be silently inferred.

## Exact removal of a product spectator

A stronger cancellation is available when the reference state factorizes across an unchanged spectator:

\[
\mathcal A_V=\mathcal X_V\ \bar\otimes\ \mathcal C,
\qquad
\sigma_V=\sigma_V^{\mathcal X}\otimes\sigma^{\mathcal C},
\]

and the HST acts only on $\mathcal X_V$. The flowing state $\rho_{\mathcal X\mathcal C}$ need not factorize. Replace the spectator reference by its actual marginal:

\[
Q_\rho(V)
=D\!\left(
\rho|_{\mathcal A_V}\,\middle\|\,
\sigma_V^{\mathcal X}\otimes\rho_{\mathcal C}
\right).
\]

Where the quantities are finite, the relative-entropy chain rule gives

\[
D(\rho|_{\mathcal A_V}\|\sigma_V)
=Q_\rho(V)+D(\rho_{\mathcal C}\|\sigma^{\mathcal C}).
\]

The last term is independent of $V$. The formula remains an extended-real sum when that spectator term is infinite, while $Q_\rho$ can remain finite. If necessary, restrict the spectator algebra to the support of $\rho_{\mathcal C}$. The new reference still has the same HST on $\mathcal X_V$, tensored with a stationary spectator. Hence ordinary algebraic QNEC applies directly to $Q_\rho$ on its finite interval. This removes even correlations between the changed factor and the spectator; it does not require a product flowing state.

For a finite type-I changed factor, finiteness is immediate for a faithful reference. More generally, if that factor has a Gibbs reference $Z^{-1}e^{-\beta H}$ with $Z<\infty$ and finite local energy, then

\[
Q_\rho=-S(\mathcal X|\mathcal C)_\rho
+\beta\langle H\rangle_\rho+\log Z
\leq2\bigl(\beta\langle H\rangle_\rho+\log Z\bigr)<\infty,
\]

using $-S(\mathcal X|\mathcal C)\leq S(\mathcal X)$ and the Gibbs entropy bound.

This provides a complete mechanism under an exact product-reference hypothesis. Null-plane free-field algebras do have a transverse fiber structure: [Morinelli, Tanimoto and Wegener, *Modular Operator for Null Plane Algebras in Free Fields*](https://pmc.ncbi.nlm.nih.gov/articles/PMC9474644/) derive the one-particle direct integral and its second-quantized continuous tensor product. Extending that factorization to every interacting AdS horizon or treating a generic split inclusion as an exact product vacuum is not justified. A positive split collar supplies a tensor decomposition, but generally does not make the vacuum a product in that decomposition.

## Why a conditional expectation does not solve a genuine HSMI

A vacuum-preserving conditional expectation $E:\mathcal A\to\mathcal B$ cannot exist for a proper HSMI with its standard cyclicity assumptions. Let $e_{\mathcal B}$ project onto $\overline{\mathcal B\eta}$. For a vacuum-preserving expectation,

\[
e_{\mathcal B}a\eta=E(a)\eta.
\]

Cyclicity of $\eta$ for $\mathcal B$ makes $e_{\mathcal B}=1$. Separatingness for $\mathcal A$ then implies $E(a)=a$, so $\mathcal A=\mathcal B$. This is consistent with [Takesaki's modular-invariance criterion](https://doi.org/10.1016/0022-1236(72)90004-3): a proper geometric horizon cut is only half-sided invariant, not invariant under the full modular group.

Consequently, one cannot generally replace a horizon restriction loss by the Pythagorean expression $D(\rho\|\rho\circ E)$ with a vacuum-preserving expectation. The product-spectator construction above removes a transverse spectator, not a proper HSMI cut, and does not conflict with this obstruction.

## Physical scope of the energy condition

Compact support of a shape profile in transverse horizon coordinates does not itself make the complete HST generator's expectation finite. On the Poincaré cone, the bulk branch contribution has the radial structure

\[
\int dv\,\langle T_{vv}\rangle
\ \propto\ \int_0^\infty dz\,z f'(z).
\]

A tail $f(z)-f_{\rm IR}\sim z^{-\omega}$ with $0<\omega\leq1$ can therefore give an infinite branch contribution, even though $f$ is bounded and the endpoint Cesàro formula in [entropic-uv.md](entropic-uv.md) exists. The complete positive HST generator also involves the global horizon extension and the canonical boundary terms; the displayed branch must not be equated with that positive operator.

The [Gaussian null-energy calculation](null-energy-domain.md) gives an explicit instance for $0<\nu<1/2$. It also exhibits cancellation of the leading stress coefficient at $\nu=1/2$, so that point cannot be assigned a logarithmic divergence merely by substituting its naive leading exponent.

The variational $\Theta$ is less restrictive than the energy of the original global state. The sphere's lower null Cauchy surface contains $0<r<R$. The continuation $r>R$ can in principle be changed in a purification without changing the state on the spherical region. Thus an infrared divergence of the original branch does not prove $\Theta=\infty$.

There is still a substantive extension issue: a purification must agree exactly on the entire relevant algebra, including its correlations with the unchanged exterior. Local normality or a smooth/Hadamard local stress tensor supplies neither an exact finite-$P$ extension nor a uniform bound on the energy cost of gluing. The ultraviolet endpoint is favorable: if $f-f_{\rm UV}=O(z^p)$ with $p>0$, then the omitted branch energy $\int_0^\epsilon z f'(z)dz$ is $O(\epsilon^{p+1})$. The potentially difficult part is the exact purification and its global or null-endpoint domain, rather than the relevance power counting.

## Research consequence

There are now two concrete sufficient mechanisms for finite localized convexity deficits:

* A normal cut state with finite minimal null energy $\Theta$ gives a unique extension continuous in the null-energy form domain, with an explicit nonnegative Jensen deficit.
* An exact product spectator can be removed by changing its reference marginal before any subtraction, retaining arbitrary correlations in the flowing state.

Neither condition has been derived for every datum in the proposition. These results clarify the algebraic foundations and possible extensions of the accepted entropic baseline. They do not replace the remaining endpoint-charge comparison with the prescribed relative sphere free energy.
