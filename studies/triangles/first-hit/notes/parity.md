# How many parity correlations would suffice?

**Research draft.** We give two conditional tests for positive coverage at the conjectured radius. The first uses products of up to seven signs and the second uses up to five. Both also require a divisibility test on **all ten** readings. We have no proof of the required averages for prime scales. The degree thresholds are exact for the comparison model in §2.

## 1. A sign separates the two surviving cases

Use the [ten-prime setup](../README.md) on uniform eligible prime scales in $S^2<h\le4S^2$. Fix $t>0$, take $R=t(2\log S)^5$ and put $T=2C_{10}t^2$. Let $X$ count genuine starts in the box. For $\beta=1/3$ or $2/5$ retain a start if its ten readings $n_i$ are distinct, above seven, different from $h$, and every prime factor of each $n_i$ is **strictly greater** than $n_i^\beta$. Call this indicator $J_\beta$. The cutoff depends on the individual reading. It can be tested by integer comparisons.

Each surviving reading is either a prime or a product of exactly two primes counted with multiplicity. Indeed three permitted factors would have product greater than the reading itself. All primes pass the factor test. On retained starts let $D$ be the number of semiprimes. The Liouville function $\lambda(n)=(-1)^{\Omega(n)}$, where $\Omega$ counts prime factors with multiplicity, gives a sign of $-1$ on primes and $+1$ on semiprimes. Define

$$
 H_d=\mathbb E_h\sum_v J_\beta(v)\mathbf1_{D(v)=d},\qquad
 M_j=\mathbb E_h\sum_v \frac{J_\beta(v)}{\binom{10}j}
 \sum_{|A|=j}\prod_{i\in A}\lambda(n_i(v)).
$$

The outer sums range over starts in the box. Terms failing the test are zero. In particular $H_0=\mathbb E X$ and $M_0=\sum H_d$. The $M_j$ are unnormalized by the number of retained starts. For $j\le k$ they contain exactly the same information as the moments of $H_d$ through degree $k$, including total mass. Indeed $M_j=\sum_d H_d K_j(d)$ where

$$
 K_j(d)=\binom{10}j^{-1}\sum_{r=0}^j(-1)^{j-r}\binom dr\binom{10-d}{j-r}.
$$

This counts selections having $r$ positive signs. As a polynomial in $d$, $K_j$ has leading coefficient $2^j/(j!\binom{10}j)$.

## 2. A reference model and its limits

Use $q=\log((1-\beta)/\beta)$ and compare with the masses and signed averages

$$
 H_d^*=T\binom{10}d q^d,\qquad
 M_j^*=T(q-1)^j(1+q)^{10-j}.
$$

The second expression follows from expanding the product with weight one on each prime and $q$ on each semiprime. This comparison assumes a joint frequency pattern, including the total retained mass $T(1+q)^{10}$. It is **not** an asymptotic proved here.

**Why those odds?** Consider a single *unconstrained* norm $n=x^2+3y^2$ with positive integer coordinates and $Y<n\le2Y$, counting representations. Prime norms have count $\sim Y/(2\log Y)$ by the prime number theorem in the progression $1\bmod 6$ and [uniqueness of the positive representation](../prior/geometry.md#1-when-shared-primes-force-a-chain). Existence also follows by splitting in the Euclidean Eisenstein integers. A split prime has two conjugate prime factors up to units. Of the six associates of an odd-norm generator, exactly two belong to $\mathbb Z[\sqrt{-3}]$ since the units reduce two-to-one onto the three nonzero residues modulo 2, and membership for odd norm requires residue 1. Conjugation and negation give one positive representative. The same argument gives **two** positive representations of a product of two distinct split primes, by the four independent choices of conjugates. An inert prime dividing the norm forces a square divisor. Squares give only $O(\sqrt Y)$ representations here by the same factorization argument.

For distinct factors write $n=p\ell$ with $p<\ell$. The smaller split prime ranges from $Y^\beta$ to $\sqrt{2Y}$. Replacing this interval by $((2Y)^\beta,\sqrt Y]$ affects only $O(Y/\log^2 Y)$ cases, since each endpoint band has bounded ratio and the other prime is in a corresponding bounded-ratio band. In the interior the cutoff and ordering hold automatically. For each $p$ the count of eligible $\ell$ is asymptotic to $Y/(2p\log(Y/p))$ uniformly by the same prime number theorem. Multiplying by two representations and summing over split $p$ by partial summation gives the limiting ratio to the prime count

$$
 \int_\beta^{1/2}\frac{du}{u(1-u)}
 =\log((1-\beta)/\beta)=q.
$$

The starts here constrain a common prime step and all ten positions. The calculation for a free norm gives no independence theorem in that setting. Even the rough cutoff alone for ten positions lies far beyond the [small-divisor transfer](divisors.md).

## 3. A sufficient one-sided estimate

For the two rows below use $P(d)=\prod_{r\in A}(1-d/r)$.

| $\beta$ | Roots $A$ | $k$ | Coefficients $(c_0,\ldots,c_k)$ | $B$ |
|---|---|---:|---|---:|
| $1/3$ | 1, 3, 4, 5, 6, 7, 8 | 7 | 5, 40, 135, 450, 315, 756, 105, 210 | 896 |
| $2/5$ | 1, 3, 4, 5, 6 | 5 | 2, 13, 36, 54, 42, 21 | 8 |

The root at one gives a nonpositive factor at every positive integer. The remaining factors occur in consecutive pairs with nonnegative products there. Since $P(0)=1$, direct expansion on $d=0,\ldots,10$ yields

$$
 \mathbb E X\ \ge\ \sum_d H_dP(d)
 =-\frac1B\sum_{j=0}^k c_j M_j.
 \tag{1}
$$

Thus for **either** row, a strictly negative limit superior of the single combination $\sum_j c_j M_j$ suffices for positive coverage. More precisely, if the right hand side of (1) has lower limit at least $a>0$, the [second moment bound](../prior/PRIME_UPPER.md#1-result-and-its-use) and Cauchy–Schwarz give

$$
 \liminf\Pr(X>0)\ \ge\ \frac{a^2}{a+2^{21}21!\,T^2}>0 .
$$

This is an asymptotic existence criterion. The constant is too small to serve as a forecast.

In the reference model the right hand side of (1), divided by $T$, is

$$
 \begin{aligned}
 1-\tfrac{45}{28}q^2-\tfrac{20}{7}q^9-\tfrac94q^{10}
     &\approx 0.06471503 &&(\beta=1/3),\\
 1-3q^2-48q^7-105q^8-80q^9-21q^{10}
     &\approx 0.31739244 &&(\beta=2/5).
 \end{aligned}
$$

As an example of sufficient precision, suppose $\limsup |M_j-M_j^*|/|M_j^*|\le\epsilon$ for each required $j$, including zero. The possible loss in the ratio is at most $\epsilon\sum_j c_j(1-q)^j(1+q)^{10-j}/B$. The multiplier is below 4.29046 and 73.902 respectively. Thus $\epsilon=1\%$ in the first row or $0.4\%$ in the second would suffice, with lower limits above $0.0218T$ and $0.0217T$ for the mean. These are sufficient bounds on limiting signed averages, not expected accuracies in samples. The larger cutoff uses fewer signs but requires a more restrictive common test.

## 4. Sharpness for the comparison moments

Assume only nonnegative masses with $M_j=M_j^*$ through degree $k$. The bounds from (1) are best possible. Write $b_d=H_d^*/T$ and $U=\{0\}\cup A$. Move the mass to $U$ by polynomial interpolation, giving node $s\in U$ the weight

$$
 w_s=\sum_{d=0}^{10}b_d\prod_{r\in U\setminus\{s\}}\frac{d-r}{s-r}.
$$

Every moment through degree $k$ is unchanged by interpolation. All these weights are positive by the rational check below. At these nodes $P$ equals the indicator of zero, so the bound is attained.

With even **one fewer degree**, the exact comparison moments permit zero mass at $D=0$. Remove the unit mass at zero from $b$ and add the following shifts on the indicated nodes.

| $\beta$ | Nodes | Signed shifts |
|---|---|---|
| $1/3$ | 1, 2, 3, 4, 5, 6, 7 | $7,-21,35,-35,21,-7,1$ |
| $2/5$ | 1, 2, 3, 5, 7 | $35/8,-7,35/8,-7/8,1/8$ |

The shifts interpolate evaluation at zero on those $k$ nodes. The modified masses are nonnegative and match all moments through $k-1$. Assigning positive signs uniformly among subsets of size $d$ conditional on $D=d$ matches every separate product of at most $k-1$ signs as well. The two modified examples can even be nested. The modified mass for $1/3$ dominates the modified mass for $2/5$ at every $d$. For each sign pattern retain the latter amount inside the former. Thus using both sets of lower-degree moments and the nesting condition together still permits zero all-prime mass. These are examples of abstract count distributions. They make no assertion about their realizability by prime scales. In particular, this result differs from the [artificial prime weights](nine.md), which have no common ten-reading roughness test.

## 5. An alternative needing only odd orders

If ninth-order products are accessible, subtract the indicator of ten semiprimes from the indicator of ten primes. Expanding $\prod_i(1-\lambda(n_i))-\prod_i(1+\lambda(n_i))$ and dividing by $2^{10}$ gives

$$
 \mathbb E X\ge H_0-H_{10}
 =-\frac{10M_1+120M_3+252M_5+120M_7+10M_9}{512}.
$$

The comparison value is $(1-q^{10})T$. This test avoids $M_0$ and the even orders. It still tests all ten for roughness. No estimate here settles the sign on genuine scales or the stronger first-radius distribution.

[Exact checker](../checks/check_parity.py) · [Recorded output](../checks/check_parity.txt). Run `python3 -I -B checks/check_parity.py` from the first-hit directory. The checker uses rational bounds from the positive series for $2\operatorname{atanh}((x-1)/(x+1))=\log x$, verifies the eleven possible values in each identity, and checks the interpolated masses and tolerances. It does not verify prime correlations.
