# Recovering prime indicators sequentially from a finite zero band

**Proof draft.** The objective is to reconstruct the prime indicators through an integer $N$ by using a specified portion of the zeta spectrum. Each step may use the values already recovered. This changes the bandwidth question. A narrow spectral window need only suppress interference from *future* integers. The contribution from earlier integers can be computed and subtracted.

## Statement and scope

Set $A=32768$ and $T=A N/\log N$. For every sufficiently large $N$, the procedure below recovers all prime indicators through $N$ from the complete multiset of complex nontrivial zeros $\rho=\beta+i\gamma$ of the Riemann zeta function with $|\gamma|\le T$. It uses no externally supplied prime labels. The procedure is deterministic and uses the explicit formula, an analytic filter and exact decisions on earlier labels. It does not assume the Riemann hypothesis.

This is an asymptotic **height bound for a particular reconstruction**. It does not give a new distribution law for primes, an optimal height bound, or a fast method of finding primes. By the usual zero count the number of input zeros is of order $N$. The large constant was chosen for a transparent estimate. The bound is below $N$ only when $\log N>A$. The argument gives no practical crossover or guarantee for the finite ring experiments. A list of measured ordinates alone does not supply the hypotheses of the statement.

Write $b_m=\Lambda(m)/\log m$ for $m\ge2$ and zero for integers $m<2$. Here $\Lambda$ is the von Mangoldt function. Thus $b_m$ equals 1 at primes, $1/k$ at a prime power $p^k$ with $k\ge2$, and zero otherwise. Distinguishing primes from the other possibilities allows a fixed absolute error strictly below $1/4$ followed by a threshold at $3/4$.

## 1. A quantitative form of the local explicit formula

Let $W$ be complex, $C^4$ on the real line, supported in $[-1,1]$, and Hermitian, meaning $W(-v)=\overline{W(v)}$. Use

$$
K(y)=\frac{1}{2\pi}\int_{\mathbb R}W(v)e^{-ivy}\,dv,
\qquad W(v)=\int_{\mathbb R}K(y)e^{ivy}\,dy.
$$

In particular $K$ is real, but need not be even. Suppose $W(0)=W'(0)=0$. Put $M=\max_{0\le j\le4}\|W^{(j)}\|_\infty$. The modulus-one case of [the local Mellin formula](BRIDGE.md) gives

$$
\begin{aligned}
S_n(W)&=-\frac{1}{n\log n}\sum_\rho n^\rho
\left[W(\gamma/n)-\frac{i}{n}(\beta-1/2) W'(\gamma/n)\right],\\
\sum_{j\in\mathbb Z} b_{n+j}K(j)&=S_n(W)+O(M n^{-1/2}).
\end{aligned}
$$

The implicit constant is independent of the choice of $W$. Here is why the changes from the fixed even window in that proof are valid.

- The Fourier sign and the expansion of the Mellin test use linearity and differentiation, with no symmetry needed. The two vanishing conditions remove the pole terms through first order. The remaining contribution of the pole is $O(M/(n^2\log n))$. Conjugate zeros give conjugate terms in $S_n(W)$ because $W'(-v)=-\overline{W'(v)}$.
- Four integrations by parts bound $|K^{(j)}(y)|$ by $C M(1+|y|)^{-4}$ for $j=0,1,2$. Indeed the first four derivatives of each $v^jW(v)$ have $L^1$ norms bounded by a constant times $M$, using the fixed support. The Taylor remainder and its first two derivatives in the Mellin argument therefore have $L^1$ norms $O(M/n^2)$ after multiplication by $K$ and application of the product rule. This suffices for the summable decay $(1+|\gamma|/n)^{-2}$.
- The resulting zero-sum remainder and the logarithmic-to-integer coordinate error are each $O(M/n)$. The integral on the shifted line is $O(M n^{-1/2})$. All estimates use the same fixed spatial cutoff in the Mellin proof. Modulus one has no omitted Euler factors.

The sum for $S_n(W)$ is finite. If $W$ is supported on $[-\Omega,\Omega]$, it requires only the zeros through height $n\Omega$.

## 2. Building a filter whose unknown tail is small

Fix $0<\Omega\le1$. On the circle use coordinates $-\pi\le v\le\pi$ and Fourier coefficients

$$
\widehat f(j)=\frac{1}{2\pi}\int_{-\pi}^\pi f(v)e^{-ijv}\,dv.
$$

Take a nonnegative, even bump $b(x)=c(1-x^2)_+^8$, normalized to have integral 1 on the real line. The subscript $+$ means the positive part. The normalizing constant satisfies $c<4$ by integrating just over $[-1/4,1/4]$. This bump is unrelated to the arithmetic coefficients $b_m$. Define

$$
B(v)=\frac{8\pi}{\Omega}\, b(4v/\Omega),\qquad
\chi(u)=\int_{4|u|-3}^{\infty} b(x)\,dx.
$$

Extend $B$ periodically. It has mean one, support on the arc $|v|\le\Omega/4$, and maximum at most $32\pi/\Omega$. The even cutoff $\chi$ is one for $|u|\le1/2$, is zero for $|u|\ge1$, and has $|\chi'|\le16$.

For $|z|<1$ put

$$
G(z)=1+2\sum_{k\ge1}\widehat B(k)z^k,\qquad
F(z)=(1-z)^2\exp\!\big(20(G(z)-1)\big)=\sum_{k\ge0}a_k z^k.
$$

All coefficients are real and $a_0=1$. The Fourier coefficients of $B$ satisfy

$$
|\widehat B(k)|\ll \min(1,(|k|\Omega)^{-6})\qquad(k\ne0)
$$

by scaling and six integrations by parts. Thus the series for $G$ and its first four angular derivatives converge uniformly up to the circle. The boundary value has $\Re G(e^{-iv})=B(v)$ by evenness and Fourier inversion. The boundary function $F(e^{-iv})$ has no positive Fourier coefficients in our convention. Its coefficient at $-k$ is $a_k$ for $k\ge0$, by taking the radius to one in the power series identity.

Use the real-line window

$$
W_\Omega(v)=\chi(v/\Omega)F(e^{-iv}).
$$

It is supported on $[-\Omega,\Omega]$, is Hermitian, and has $W_\Omega(0)=W_\Omega'(0)=0$ because of $(1-z)^2$. Its integer transform samples are exactly the Fourier coefficients of its restriction to the circle.

### A uniform bound on the discarded coefficients

On the circle define $R(v)=(1-\chi(v/\Omega))F(e^{-iv})$. We will show

$$
\sum_{j\in\mathbb Z}|\widehat R(j)|<2\times10^{-6}
$$

uniformly in $\Omega$. On the support of the discarded part, $|v|\ge\Omega/2$, the real part of $G(e^{-iv})$ is zero. Its angular derivative there admits a useful bound. For $0<r<1$ the geometric series gives

$$
G(re^{-iv})=\frac{1}{2\pi}\int_{-\pi}^\pi
B(u)\frac{1+r e^{i(u-v)}}{1-r e^{i(u-v)}}\,du.
$$

For these $v$, the circular distance from $v$ to any $u$ on the support of $B$ is at least $|v|/2$. Thus we can take the boundary limit and differentiate inside the integral. The boundary kernel is $-i\cot((v-u)/2)$. Its derivative has modulus $\frac12\csc^2((v-u)/2)\le 2\pi^2/v^2$, by the elementary sine bound on $[0,\pi/2]$. Since $B$ is nonnegative with mean one,

$$
\left|\frac{d}{dv}G(e^{-iv})\right|\le \frac{2\pi^2}{v^2}.
$$

This is the reason for the quadratic factor. Its modulus $|1-e^{-iv}|^2\le v^2$ cancels the possible growth of this derivative. The derivative of the quadratic factor itself has modulus at most 4. The derivative of the cutoff occurs only where $|v|\le\Omega$, so its contribution is bounded by $16\Omega e^{-20}$. Consequently

$$
\|R\|_\infty\le4e^{-20},\qquad
\|R'\|_\infty\le (16\Omega+4+40\pi^2)e^{-20}.
$$

Cauchy–Schwarz and Parseval, with normalized measure on the circle, yield

$$
\sum_j|\widehat R(j)|
\le\left(\sum_j\frac{1}{1+j^2}\right)^{1/2}
\big(\|R\|_2^2+\|R'\|_2^2\big)^{1/2}
<2\times10^{-6}.
$$

For the last bound use $\sum_j(1+j^2)^{-1}\le1+\pi^2/3<5$ and $0<\Omega\le1$.

### The cost of the narrow window

The coefficient estimate for $B$ gives $\|\partial_v^j G(e^{-iv})\|_\infty\ll_j\Omega^{-j-1}$ for $0\le j\le4$, by splitting the series at $1/\Omega$. The exponential in $F$ has absolute value at most $\exp(640\pi/\Omega)$. Repeated differentiation of it to order $j\le4$ contributes products of at most $j$ derivatives of $G$ of total order $j$, hence at most a factor $O(\Omega^{-2j})$. Derivatives of order $j$ of the scaled cutoff cost $O(\Omega^{-j})$. Combining these estimates gives

$$
\|W_\Omega\|_{C^4}\ll \Omega^{-8}\exp(640\pi/\Omega).
$$

Thus the uniform small Fourier tail has a price in the size of the window and the past coefficients.

## 3. Sequential reconstruction

Use [the isolated smooth test](SMALL.md) to recover the prime labels through $\lceil\log N\rceil$. Its uniform error tends to zero for our choice of $T$. Whenever a prime is identified, its higher powers through $N$ can be marked with weight $1/k$ for the $k$-th power. In this way the exact values of all earlier $b_m$ are available by induction. The integer 1 has value zero.

Process the remaining integers in increasing order. At target $n$ choose

$$
\Omega_n=\min(1,A/\log n),\qquad W=W_{\Omega_n}.
$$

For large $N$ and $n>\lceil\log N\rceil$, monotonicity of $x/\log x$ for $x>e$ gives $n\Omega_n\le T$. The previous estimate for $M$ implies

$$
M\ll (1+\log n)^8 n^{640\pi/A}\ll n^{1/10}
$$

because $640\pi/32768<1/10$. The local explicit-formula error is therefore $O(n^{-2/5})$, uniformly tending to zero over this entire reconstruction segment.

Recompute $a_k$ for this target's bandwidth. From $W=F(e^{-iv})-R(v)$ on the circle and the coefficient convention above,

$$
\sum_{j\in\mathbb Z} b_{n+j}K(j)
=b_n+\sum_{m=2}^{n-1}a_{n-m}b_m-\sum_{j\in\mathbb Z}b_{n+j}\widehat R(j).
$$

Only the last sum can involve unknown future labels, and its absolute value is below $2\times10^{-6}$ since $|b_m|\le1$. It follows that

$$
D_n=S_n(W)-\sum_{m=2}^{n-1}a_{n-m}b_m,\qquad
|D_n-b_n|\le 2\times10^{-6}+O(n^{-2/5}).
$$

The past sum is finite. For example, the coefficients of the exponential alone satisfy $d_0=1$ and

$$
d_k=\frac{40}{k}\sum_{\ell=1}^k \ell\,\widehat B(\ell)d_{k-\ell},
\qquad a_k=d_k-2d_{k-1}+d_{k-2},
$$

with $d_j=0$ for negative $j$. This follows by differentiating the power series for the exponential. Thus the past correction uses only the chosen smooth filter and already recovered labels.

For all sufficiently large $N$, the total error bound is strictly below $1/4$ throughout this segment. Declare $n$ prime exactly when $D_n>3/4$. This supplies the next exact label, completing the induction. No errors from previous *approximations* need to be fed back into subsequent steps.

## 4. What data quality the argument needs

For the theorem we used exact mathematical quantities. The sensitivity to zero coordinates alone can also be bounded. Suppose every zero in the true list through $T$ is present once per multiplicity, with a matched approximate complex coordinate at distance at most $N^{-2}$. Use this same list without dropping terms near a moving band edge. For a fixed $n$, extend $W$ and $W'$ by zero as above. Along the short segment between a true and an approximate coordinate the factor $|n^\rho|$ is at most $n^{1+N^{-2}}$. Differentiating a single normalized summand of $S_n$ with respect to either real coordinate then costs $O(M)$, including differentiation of the phase and the weights. The unit-interval count in the Mellin proof gives $O(T\log(2T))=O(N)$ input entries, so the total change in $S_n$ is $O(M/N)=o(1)$ uniformly for $n\le N$ in this segment.

For the initial smooth tests, the derivative of $F_m(s)/\log m$ in [SMALL.md](SMALL.md) is uniformly bounded on the same coordinate segments for $2\le m\le\lceil\log N\rceil$, by differentiating the defining integral. Their total coordinate error is $O(1/N)$. Taking the real part of perturbed outputs is enough. These estimates say nothing about missing zeros, spurious detections, or the rounding cost of the remaining arithmetic. In particular they do not establish the accuracy of a physical sensor or a finite implementation.

## Context

The arithmetic input is the classical explicit formula. The analytic idea of arranging one-sided spectral coefficients is related to [Dokuchaev's work on prediction from past observations](https://arxiv.org/abs/1112.0100). [NIST DLMF §1.8](https://dlmf.nist.gov/1.8) gives Fourier-series background. This draft makes no claim of precedence for this combination of ideas. Independent review should check both the analytic argument and any novelty claim.
