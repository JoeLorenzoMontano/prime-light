# One integer at a time from a periodic sampling pattern

Fix any constant $\Omega>0$. A finite collection of smooth weights can isolate the prime signal at each sufficiently large integer $n$ using the Riemann zeta zeros through height $\Omega n$. The weight is selected by the residue of $n$ modulo a fixed integer. No previous prime indicators or local list of prime powers enter the formula.

The key observation is that most residue classes can be suppressed in advance. Numbers in those classes can still be prime powers, but their prime bases belong to a fixed finite set. Their normalized contribution tends to zero. We can therefore spend the available frequency range interpolating just the remaining classes and the center of the measurement.

This is a draft application of the [explicit formula bridge](BRIDGE.md) with $q=1$ and classical periodic non-uniform sampling. It concerns recovering information already encoded in the zeros. The argument assumes access to the full complex zeros in a finite band, counted with multiplicity. It gives no explanation for the locations of the zeros.

## 1. Precisely what the output is

Let $\Lambda(m)$ equal $\log p$ if $m=p^k$ for a prime $p$ and integer $k\ge1$, and zero otherwise. Use natural logarithms and angular frequencies. Given a real rapidly decreasing smooth kernel $K$, write

$$
W(\theta)=\int_{\mathbb R}K(v)e^{i\theta v}\,dv.
$$

Choose $W$ smooth with compact support strictly inside $(-\Omega,\Omega)$. For every nontrivial zero $\rho=\beta+i\gamma$ of the zeta function, use its actual real coordinate. Form

$$
S_K(n)=\frac{1}{\log n}\left[
W(0)-\sum_{|\gamma|\le \Omega n}n^{\rho-1}
\left(W(\gamma/n)-\frac{i(\beta-1/2)}{n}W'(\gamma/n)\right)
\right].
$$

A real kernel satisfies $W(-\theta)=\overline{W(\theta)}$ and $W'(-\theta)=-\overline{W'(\theta)}$. Conjugate zeros therefore give a real sum, even for an asymmetric kernel. The derivative term vanishes for zeros on the critical line. The construction makes no assumption that all zeros lie there.

**Claim.** For each fixed $\Omega>0$, there exist a fixed positive integer $M$ and kernels $K_0,\ldots,K_{M-1}$ of the specified kind such that, uniformly over integers $n$ tending to infinity,

$$
S_{K_{n\bmod M}}(n)=\frac{\Lambda(n)}{\log n}+o(1).
$$

In particular, for all sufficiently large $n$, the score exceeds $3/4$ exactly when $n$ is prime. The normalized target is 1 on primes, $1/k\le1/2$ on higher prime powers, and zero on all other integers. An absolute error strictly below $1/4$ separates these cases for the binary decision.

## 2. Which positions need a zero in the kernel?

If $\Omega\ge \pi$, carry out the construction with a smaller positive bandwidth below $\pi$ and extend the weight by zero. Take $M$ to be the product of the first several primes, large enough that

$$
\pi\frac{\varphi(M)+1}{M}<\Omega.
$$

Here $\varphi$ is Euler's totient. Such a choice exists because $\varphi(M)/M=\prod_{p\mid M}(1-1/p)$ tends to zero. Indeed, expanding the finite product of geometric series for its reciprocal includes every reciprocal integer up through the largest prime used. The harmonic sums diverge. This step fixes a finite collection of small primes, independently of the target $n$.

For $r=n\bmod M$, define the set of offsets in one period by

$$
A_r=\{a\in\{0,\ldots,M-1\}:\gcd(r+a,M)=1\}\cup\{0\}.
$$

The extra zero offset keeps the target even if $n$ shares a divisor with $M$. We have $|A_r|\le\varphi(M)+1$. For example, $M=30$ works for $\Omega=1$, since $9\pi/30<1$. For $r=7$ the set is $\{0,4,6,10,12,16,22,24\}$. The example describes the geometry of the weights. It supplies no threshold on how large $n$ must be.

## 3. Constructing the weights

Set $s(x)=\sin(x)/x$ with $s(0)=1$. Choose $\delta>0$ so that $\pi(\varphi(M)+1)/M+\delta<\Omega$. Let $H$ be the inverse Fourier transform of a real even smooth bump supported in $(-\delta,\delta)$, normalized so that $H(0)=1$. Define

$$
K_r(v)=H(v)\,s(\pi v/M)
\prod_{a\in A_r\setminus\{0\}}
\frac{\sin(\pi(v-a)/M)}{\sin(-\pi a/M)}.
$$

Every denominator is nonzero. The product equals 1 at the center. At any other integer $j$ whose residue belongs to $A_r$, a sine factor vanishes, or the sinc factor vanishes if $j$ is a nonzero multiple of $M$. Therefore

$$
K_r(0)=1,\qquad
K_r(j)=0\quad(j\ne 0,\; j\bmod M\in A_r).
$$

The sinc factor is a uniform average of exponentials of frequencies between $-\pi/M$ and $\pi/M$. Each additional sine factor is a linear combination of exponentials of frequencies $\pm\pi/M$. Multiplying by $H$ gives a real Schwartz kernel with a smooth transform supported in

$$
[-\delta-\pi |A_r|/M,\ \delta+\pi |A_r|/M]\subset(-\Omega,\Omega).
$$

The kernel generally lacks reflection symmetry because $A_r$ need not be invariant under $a\mapsto -a$. This is why the complex transform in Section 1 matters.

## 4. Why the remaining interference vanishes

Put $b_m=\Lambda(m)/\log m$ for integers $m\ge 2$ and $b_m=0$ otherwise. The $q=1$ case of [the bridge](BRIDGE.md) gives

$$
S_{K_r}(n)=\sum_{j\in\mathbb Z}K_r(j)b_{n+j}+O(n^{-1/2}).
$$

For clarity, the non-even version of the bridge used here follows by the same Mellin expansion. All the decay and summation estimates there use absolute values of a kernel and its derivatives, without any parity condition. At the pole $s=1$ we must now keep $W(0)-iW'(0)/(2n)$ in place of $W(0)$ in the expansion of $G_n(1)\log n$. Dropping the additional term costs $O(1/(n\log n))$ in the score. At the nontrivial zeros we retain the first derivative as in Section 1. For the final integer-coordinate comparison the pointwise mean value bound applies to the real kernel as before. Because the family is finite the error is uniform in $r$. In particular, replacing logarithmic displacement by integer offset is an asymptotic step. The cardinal identities of Section 3 apply on the integer lattice.

Take $r=n\bmod M$. The term at $j=0$ gives the desired target. At any remaining offset with a nonzero kernel, $n+j$ shares a prime factor with $M$. Thus $\Lambda(n+j)$ is either zero or at most $\log P$ whenever $n+j\ge2$, where $P$ is the largest prime dividing $M$. This includes arbitrarily large powers of the small primes. Put

$$
C_M=\max_{0\le r<M}\sum_{j\ne0}|K_r(j)|<\infty.
$$

For $0<|j|\le n/2$, we have $\log(n+j)\ge\log(n/2)$. For $|j|>n/2$ use $|b_{n+j}|\le1$ and the rapid decrease of the kernels. For $n>2$ this gives

$$
\left|\sum_{j\ne0}K_r(j)b_{n+j}\right|
\le\frac{C_M\log P}{\log(n/2)}+O(n^{-2}).
$$

This proves the claim with an error of order $1/\log n$ for fixed weights, without subtracting any nearby prime powers.

## Scope and prior work

- The product of sines implements classical periodic non-uniform interpolation. See Al-Hammali and Faridani, [Section 3.2, equations (20)–(21)](https://link.springer.com/article/10.1007/s43670-022-00041-7). Rescaling their periodic set and dividing its generating function by the central linear factor gives the cardinal function used here. A smooth multiplier supplies decay.
- [Ford and Zaharescu, Lemma 1](https://ford126.web.illinois.edu/wwwpapers/fz.pdf) describe a nearest-prime-power response of a finite zero sum. [Sakhr, Bhaduri and van Zyl](https://doi.org/10.1103/PhysRevE.68.026206) study spectral lines at prime powers and the resolution of Gaussian smoothing. This note uses a residue-dependent family of kernels to suppress off-target integer positions. Publication priority for this specific combination is unverified.
- The wheel is mathematical input. It uses a fixed set of small primes and the residue of the query. There is no claim of extracting every arithmetic fact from an unlabeled waveform. No primality labels at or around the query are used.
- A very small fixed $\Omega$ can require an enormous $M$. Products of inverse sines, the constants in the bridge, and the onset of reliable rounding can all be large. The proof supplies no practical advantage over a sieve, no guarantee for noisy heights, and no license to let $\Omega$ shrink with $n$ without new bounds. A cutoff linear in $n$ still includes order $n\log n$ individual zeros for fixed $\Omega$.
