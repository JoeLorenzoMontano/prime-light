# Starting the reconstruction without any prime labels

The error in the [local Mellin formula](BRIDGE.md) decreases with the target integer. To handle the initial integers, including fixed ones, use an isolated smooth test at each integer. The following argument is for modulus one.

Let $N$ grow and let $T\ge 2$ be the available zero height. Suppose $(\log N)^2\log(2T)/T\to0$. In particular this holds for $T=A N\log\log N/\log N$ with any fixed $A>0$. The input is the full list of complex nontrivial zeros $\rho=\beta+i\gamma$ of the Riemann zeta function through $|\gamma|\le T$, with multiplicity. No Riemann hypothesis is needed for this statement.

Choose a fixed real, smooth function $\psi$ supported in $(-1/2,1/2)$ with $\psi(0)=1$. For integers $m\ge2$ define

$$
F_m(s)=\int_0^\infty \psi(x-m)x^{s-1}\,dx.
$$

Compute the real quantity

$$
B_T(m)=\frac{1}{\log m}\left[
F_m(1)-\sum_{|\gamma|\le T}F_m(\rho)
-\int_{m-1/2}^{m+1/2}\frac{\psi(x-m)}{x(x^2-1)}\,dx
\right].
$$

Conjugate zeros give conjugate transform values. The two integrals require only the chosen test and the integer $m$. Uniformly for $2\le m\le\lceil\log N\rceil$,

$$
\left|B_T(m)-\frac{\Lambda(m)}{\log m}\right|
\ll_\psi \frac{(\log N)^2\log(2T)}{T}=o(1).
$$

Consequently for all sufficiently large $N$ the comparison $B_T(m)>3/4$ identifies every prime in this initial segment. The exact normalized coefficient is 1 at a prime, at most $1/2$ at any higher prime power and 0 otherwise. An absolute error strictly below $1/4$ suffices simultaneously for all these decisions.

## Exact identity

The support of $\psi(x-m)$ contains just one integer with nonzero weight. Mellin inversion and the absolutely convergent log derivative on $\Re s=2$ give

$$
\Lambda(m)=\frac{1}{2\pi i}
\int_{\Re s=2}-\frac{\zeta'}{\zeta}(s)F_m(s)\,ds.
$$

Shift the integral to $\Re s=-R$ for an odd integer $R\ge3$. The pole at 1 contributes $F_m(1)$. The nontrivial zeros contribute $-F_m(\rho)$ with multiplicity. The simple zeros at the negative even integers contribute $-F_m(-2k)$ for $1\le k<R/2$. There is no residue at zero because $\zeta(0)=-1/2$ and $F_m$ is entire.

For each fixed $R$, choose horizontal sides at the good heights in [Section 2 of the local Mellin argument](BRIDGE.md#2-the-explicit-formula-for-a-primitive-character). The portion from $-R$ to $-1/2$ is controlled by the [reflection formula](https://dlmf.nist.gov/25.4), Stirling's estimate and absolute convergence at the reflected point. The horizontal integrals vanish by rapid decay of $F_m$ in each fixed strip. On $\Re s=-R$ the logarithmic derivative is $O(\log(2+R+|t|))$ uniformly in odd $R$. The sine factor in the reflection formula has bounded logarithmic derivative on these lines.

Two integrations by parts yield, away from $s=0,-1$,

$$
F_m(s)=\frac{1}{s(s+1)}\int_0^\infty \psi''(x-m)x^{s+1}\,dx.
$$

On the left line the modulus is bounded by a constant times $(m-1/2)^{1-R}/(R^2+t^2)$. Since $m-1/2>1$, the remaining integral tends to zero as $R\to\infty$ through odd integers. The trivial-zero sum converges absolutely and can be integrated term by term using

$$
\sum_{k=1}^\infty x^{-2k-1}=\frac{1}{x(x^2-1)}\qquad(x>1).
$$

This gives the displayed expression for $B_T(m)$ with all nontrivial zeros included and left side $\Lambda(m)/\log m$.

## Uniform truncation

At a nontrivial zero with $|\gamma|>T$, the same integration by parts gives $|F_m(\rho)|\le \|\psi''\|_1(m+1/2)^2/\gamma^2$, because $0<\beta<1$. The standard unit-interval bound $O(\log(2+|t|))$ for the number of ordinates follows in [BRIDGE.md](BRIDGE.md). Summing over the two tails yields

$$
\sum_{|\gamma|>T}|F_m(\rho)|
\ll_\psi (m+1/2)^2\frac{\log(2T)}{T}.
$$

Dividing by $\log m\ge\log 2$ proves the uniform assertion. The result supplies an asymptotic starting rule. Converting it to a finite numerical certificate would also require explicit error constants and bounds on all input and quadrature errors.

See [NIST DLMF §25.10](https://dlmf.nist.gov/25.10) for the zeros and [§2.5](https://dlmf.nist.gov/2.5) for Mellin inversion.
