# How much can the last interval change genuine coverage?

**Analytic draft for review.** This gives an explicit cost of stopping at a fixed exponent strictly below $1/2$. The remaining lower bound in §3 is open. The constants are deliberately large. In particular this is an asymptotic result with no practical claim about how much computation it saves.

## 1. Last-interval bound with leading constants

Use the [original ten positions](../README.md#definition-and-conjecture) on the uniform eligible prime shell. Write $L=\log S^2$, $R=\lfloor t L^5\rfloor$, $s=2C_{10}t^2$ for fixed $t>0$. Let $A_b$ count starts after the size, step and distinctness exclusions with no prime divisor of a reading $v$ through $v^b$. Write $X=A_{1/2}$. For $1/3\le b<1/2$ fixed, $j=1,2$, $d=10j+1$, use falling factorials. Then

$$
 0\le\limsup_{S\to\infty}\mathbb E[(A_b)_j-(X)_j]
 \le (d-1)\,4^d d!\,s^j\log\frac1{2b}. \tag{1}
$$

In particular $\Pr(A_b>0)-\Pr(X>0)$ lies between zero and $\mathbb E(A_b-X)$. This sharpens the specification of the constant in the [annulus argument](../notes/annulus.md) for a fixed last interval. That argument addresses varying intervals too.

## 2. Proof from the ideal sieve

A lost ordered tuple has one of its $10j$ positions composite. The least prime factor $p$ there satisfies
$$
 S^{2b}<v^b<p\le\sqrt v\le12S
$$
eventually. The step has prime norm $h>S^2$ and all other readings still pass the cutoff. If $p$ is inert the entire reading argument belongs to $p\mathcal O$. For each position this fixes one class for the step. Packing costs $O((1+S/p)^2)$ lattice points, so after summing over $p$, dividing by the prime-step count and multiplying by the polylogarithmic tuple count, this contribution is $o(1)$. Ramification is impossible. A split $p$ offers two choices of prime ideal $\mathfrak p$ above it, each fixing one class for the step. Counting both remains an upper bound if both occur.

Use [PRIME_UPPER §§2–5](../prior/PRIME_UPPER.md) with the following modifications. For separated tuples use the same fixed small tests through $z$, the same $d$ forbidden classes per regular ideal (including zero for the step), and the same product $\Delta$ of cleared differences. Take square support $D_0=S^{1/2-\eta}$ for $0<\eta<1/2$. Every exclusion is necessary on the tuple being counted because $D_0<S^{2b}$. The extra congruence modulo $\mathfrak p$ is disjoint from every test since $p>D_0$ and $p>z$. At fixed $z$, the area term for each choice of $\mathfrak p$ consequently gains the factor $1/p$ by the Chinese remainder theorem.

Here is the error check, including summation over the marked primes. For a pair of ideals in the square with least common multiple $\mathfrak l$ and $l=Q(\mathfrak l)\le D_0^2$, expanding into indicator products on $\mathfrak f\mid\mathfrak l$ costs at most $C^{\omega(\mathfrak l)}Q(\mathfrak f)/l$ per term as in PRIME_UPPER §3, for a constant $C$ depending on $d$. With the marked class, the boundary error per residue becomes $O_z(1+S/\sqrt{pQ(\mathfrak f)})$. After absorbing classes, subsets and ideal pairs into the exponential weight, the total is bounded by a constant times
$$
 \sum_{p\le12S}\sum_{Q(\mathfrak l)\le D_0^2}
 C_1^{\omega(\mathfrak l)}\left(1+\frac S{\sqrt{pl}}\right)
 \ll_{\epsilon,z,d} S^\epsilon(SD_0^2+S^{3/2}D_0).
$$
This saves a power of $S$ for sufficiently small $\epsilon$. The square's denominator is at least one. The bound survives summation over starts and division by the number of prime steps.

Thus in equation (4) of PRIME_UPPER, $L/\log D_0$ is now $4/(1-2\eta)$ and the area term is multiplied by
$$
 10j\,\sum_{\substack{S^{2b}<p\le12S\\p\equiv1\bmod6}}\frac2p
 = 10j\left(\log\frac1{2b}+o(1)\right).
$$
This is the [reciprocal sum for the split progression](https://people.math.carleton.ca/~williams/papers/pdf/057.pdf). The exponent $d$ in the denominator estimate counts the step and the distinct reading centers. The averaged local product for separated tuples is unchanged. The argument in PRIME_UPPER §5 removes the exceptional-prime factor by taking $S\to\infty$ and then $z\to\infty$.

For $j=2$, a shared center forces a rational dilation between the two starts. Survivors have real coordinate prime to 3. Thus equal centers have equal absolute offsets and the possible distinct positive dilations are nonidentity powers of five. Such a pair has at least fourteen distinct reading centers. There are only $O(R^2)$ choices. Keeping one position per center and applying the original **unmarked** upper sieve at support $S^{1/2-\eta}$ costs $O(R^2 L^{-14})=o(1)$ by the same one-variable exceptional-factor estimate. Now let $\eta\downarrow0$ in the separated contribution. This proves (1).

## 3. Concrete sufficient conditions for the median

Choose $t=1/\sqrt{C_{10}}$, hence $s=2$, and take $b=1/2-10^{-20}$. By (1) and $-\log(1-x)\le x/(1-x)$, the upper limiting loss in coverage or mean is at most **0.000067**. For the second factorial moment the direct error bound at this width is enormous. A width $10^{-42}$ puts that error below $10^{-6}$. For a one-sided pair **upper** bound one can just use $X(X-1)\le A_b(A_b-1)$ at the original width.

Any one of the following estimates for the original prime step would suffice. Each remains unproved.

1. $\liminf\Pr(A_b>0)\ge0.5001$.
2. $\liminf\mathbb E A_b\ge1.8$ and $\limsup\mathbb E[A_b(A_b-1)]\le4.3$. Apply the [integer two-moment inequality](../placement/MOMENTS.md) with integer 3 after subtracting the mean error. This gives a lower limiting coverage above 0.54.
3. $\limsup\mathbb E[J_1(b)-0.49 J_2(b)]\le0$, using the [center crossings](../notes/levels.md) stopped at $b$. The same proof uses a partition ending at $b$ with no terminal error for $A_b$. The missing fraction is at most $0.49+o(1)$ there since $\mathbb E J_2(b)\le1+o(1)$.

For the opposite direction choose $s=1/(4\cdot2^{11}11!)$. The [genuine upper sieve](../prior/PRIME_UPPER.md) gives limiting upper coverage at most $1/4$. Two fixed coefficients bracketing half would prove median order. They would leave the proposed exponential curve undecided.

[Exact rational checks](terminal.py) · [Output](terminal.txt). The truncation in this note is much closer to $1/2$ than the experimental one. None of these error bars can be used to extrapolate a finite scan. In particular, for small enough numerical inputs the cutoff may already settle essentially every label.
