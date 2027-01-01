# Recovering prime indicators from a shrinking relative band of zeta zeros

**Draft for review.** This is a spectral reconstruction statement. It concerns how much of a known arithmetic spectrum suffices for a specified readout. It has no implication that the underlying zeros share a common real coordinate. Priority for the precise formulation is unverified.

## Claim

For all sufficiently large integers $N$, put

$$
\Omega=A\frac{\log\log N}{\log N},\qquad T=N\Omega,
\qquad A=32768.
$$

There is a choice of smooth weight, depending only on $N$, giving an integer linear combination of consecutive prime indicators by a rounded finite zero sum and a correction for higher prime powers. The same coefficients work throughout the upper range. Together with the two initialization steps below, this reconstructs **every prime indicator up to N** using the full complex nontrivial zeta zeros with $|\Im\rho|\le T$, with multiplicities, and no external prime table. The proof uses exact mathematical inputs. The threshold above which the statement holds is unspecified.

$T/N$ tends to zero. This does not give a sublinear count of zeros or a fast algorithm. Standard zero counting gives order $N\log\log N$ zeros here. The large constant makes this an asymptotic argument. The small experiments use fixed short weights and have their own numerical checks. They do not validate the asymptotic threshold.

## 1. A local spectral measurement

Let $b_m=\Lambda(m)/\log m$ for $m\ge2$, extended by zero, and write $I_m$ for primality. The [Mellin argument](BRIDGE.md) at modulus one gives, for an even real smooth weight $W$ supported in $[-2\pi,2\pi]$,

$$
S_W(n)=\frac{W(0)-\sum_\rho n^{\rho-1}
[W(\gamma/n)-i(\beta-1/2)W'(\gamma/n)/n]}{\log n}
=\sum_{j\in\mathbb Z} b_{n+j}K(j)+O(\|W\|_{C^4}n^{-1/2}),
$$

where $\rho=\beta+i\gamma$ and $K(y)=(2\pi)^{-1}\int W(v)e^{-ivy}dv$. Only zeros with $|\gamma|/n$ in the support are needed. The constant in this estimate is uniform. With the support restricted to this fixed interval, four integrations by parts bound $(1+|y|)^4|K^{(j)}(y)|$ by a constant times $\|W\|_{C^4}$ for $0\le j\le2$. These are the only kernel bounds needed in the proof with two integrations by parts in the Taylor remainder. All estimates there are linear in these bounds.

If the zeros in the band lie on the critical line, their heights suffice and the derivative term vanishes. Using only heights in general is an additional assumption.

## 2. An integer polynomial small on the omitted arc

For sufficiently large $N$, $0<\Omega<1$. Set

$$
d=\left\lceil1024\Omega^{-2}\log(1/\Omega)\right\rceil,
\quad c=\cos^2(\Omega/4), \quad J=[-2,2\cos(\Omega/2)].
$$

The length of $J$ is $4c$. Write $b$ for its midpoint. The monic polynomials $B_0=1$ and $B_j(x)=2c^j T_j((x-b)/(2c))$ for $j\ge1$, with $T_j$ the Chebyshev polynomial of the first kind, satisfy $\sup_J |B_j|\le2c^j$.

In the coordinates $P=\sum_{j=0}^d a_j B_j$, the integer-coefficient polynomials form a lattice of covolume one. The basis change is triangular with unit diagonal. Take the symmetric box $|a_j|\le d^{-10}/(2c^j)$. Its volume exceeds $2^{d+1}$ eventually. Indeed the log of its volume divided by $2^{d+1}$ is

$$
(d+1)\left[\frac{d}{2}\log(1/c)-10\log d-\log 2\right]>0.
$$

Here $\log(1/c)\ge\Omega^2/16$ by integration of $\tan x\ge x$, and $\log d\sim 2\log(1/\Omega)$. Minkowski's convex body theorem gives a nonzero integer polynomial in the box. Thus $\|P\|_J\le2d^{-9}$. Let $r$ denote its actual degree. The small norm excludes a nonzero constant, so $1\le r\le d$.

On $[-2,2]$ the scaled Chebyshev argument lies between −1 and $2/c-1$. Using $\operatorname{arcosh}(2/c-1)=2\operatorname{arsinh}(\tan(\Omega/4))\le\Omega$ yields

$$
\sup_{[-2,2]} |P|\le2d^{-9}\exp(d\Omega).
$$

These estimates are the classical small-integer-polynomial construction on an interval of length less than four, with parameters chosen for the spectral readout. The polynomial can be found in principle by finite enumeration using the displayed bound on the Fourier coefficients below. Strictly relaxed bounds allow interval tests if needed. No efficiency claim is made.

## 3. Turn small leakage into exact rounding

Write $H(\theta)=P(2\cos\theta)=\sum_{j=-r}^r c_j e^{ij\theta}$. All $c_j$ are integers by expansion in $e^{i\theta}+e^{-i\theta}$. They satisfy $c_j=c_{-j}$, and $c_r$ is the nonzero leading coefficient of $P$.

Choose a fixed even smooth cutoff $L$ equal to one on $[-1/2,1/2]$ and supported inside $(-1,1)$. Form $W(\theta)=H(\theta)L(\theta/\Omega)$. Its support uses only the required band for $n\le N$. By the trigonometric Bernstein inequality and the product rule,

$$
\|W\|_{C^4}\ll (1+d+\Omega^{-1})^4\cdot 2d^{-9} e^{d\Omega}<N^{1/10}
$$

eventually, because $d\Omega/\log N\to1024/A=1/32$ and $d$ is at most a fixed power of $\log N$.

Consider the periodic residual $R=H-W$ on $[-\pi,\pi]$. It vanishes in the inner half band. On the rest $2\cos\theta\in J$. Markov's inequality on $J$ bounds $|P'|$ by $2d^2\|P\|_J/|J|$. Thus

$$
\|R\|_\infty+\|R'\|_\infty\ll d^{-9}(1+d^2+\Omega^{-1})=o(1).
$$

Cauchy–Schwarz with weights $1+j^2$ and Parseval give $\sum_j|\widehat R(j)|=o(1)$. The Fourier coefficients of the periodized $W$ are exactly $K(j)$. Hence uniformly over integers $T/8\le n\le N$,

$$
S_W(n)=\sum_{j=-r}^r c_j b_{n+j}+o(1).
$$

This follows because $0\le b_m\le1$ and $N^{1/10}(T/8)^{-1/2}\to0$. Define $C(n)$ as the sum of $c_j/a$ over $n+j=p^a$ with $p$ prime and $a\ge2$. When $n+r\le N$, every base needed is at most $\sqrt N$. Subtracting those terms leaves an integer up to a uniform error tending to zero. Consequently the following finite-band rule is exact for sufficiently large $N$.

$$
\boxed{\operatorname{round}\big(S_W(n)-C(n)\big)
=\sum_{j=-r}^r c_j I_{n+j}.}
$$

## 4. Supply the initial values without local prime data

1. Determine $I_m$ through $\lceil\log N\rceil$ by the [isolated smooth bump formula](SMALL.md). The omitted zero tail tends to zero uniformly and the available height meets its hypothesis.
2. Through $m_0=\lfloor T/8\rfloor+2d$, use a fixed real even smooth weight $V$ supported in $(-2\pi,2\pi)$ with $\sum_k V(\theta+2\pi k)=1$. For example, divide a nonnegative even smooth bump positive on $[-\pi,\pi]$ by its positive periodic sum. Its inverse-transform samples are exactly one at 0 and zero at the other integers. The bound in Section 1 gives $S_V(m)=b_m+o(1)$ uniformly from $\lceil\log N\rceil$ through $m_0$. The cutoff is available since $2\pi m_0<T$ eventually. The threshold $3/4$ separates primes from higher powers and all other integers. This also supplies all bases through $\sqrt N$ since $m_0>\sqrt N$ eventually.
3. For $m=m_0+1,\ldots,N$, apply the boxed rule at $n=m-r$. All terms except $c_r I_m$ are now known. Subtract them and divide by $c_r$. This inductively determines every remaining indicator. All centers satisfy $n\ge T/8$ and $n+r\le N$.

The proof uses no knowledge of local gaps and no assumption on the horizontal coordinates of the zeros. It gives recovery from a spectral representation of arithmetic. It does not imply a formula for obtaining the required spectrum cheaply or an independent prediction of the distribution of future primes.

## Other approaches and background

The [periodic sampling argument](WHEEL.md) gives a different one-position rule at any fixed positive relative bandwidth. The [fixed integer weights](MARGIN.md) used in simulation have concrete uniform-grid error bounds, without relying on the large parameter construction above.

Background includes [Borwein, Pinner and Pritsker on integer Chebyshev problems](https://arxiv.org/abs/1307.5362), [Sakhr, Bhaduri and van Zyl on prime-power signal reconstruction](https://arxiv.org/abs/nlin/0212042) and [Büthe on smoothed explicit formulas](https://arxiv.org/abs/1511.02032). The combination here should be checked against prior work on finite-alphabet reconstruction and spectral number theory before any claim of originality.
