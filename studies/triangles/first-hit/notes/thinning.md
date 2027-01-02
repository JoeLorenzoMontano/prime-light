# Following every candidate through two divisor cutoffs

**Analytic draft for review.** This concerns actual prime scales and a weaker test on their readings. In a suitable range, after seeing the entire first list of survivors, one can simulate the next divisor tests by independent draws, with a small error averaged over the first list. This includes the candidate positions and the prime divisors that eliminate them. It gives a waiting-time law for the **rank** of the first remaining start. It leaves a separate arithmetic question at full primality.

## 1. The experiment and the error

Use any fixed depth in the [original family](../README.md#definition-and-conjecture) with $k=4q+2$ readings per start. Write $\delta=\sqrt{-3}$, $\mathcal R=\mathbb Z[\delta]$, $\mathcal O=\mathbb Z[(1+\delta)/2]$, $Z=a+b\delta$. Use a uniform eligible prime $h$ in $(S^2,4S^2]$ and a uniform choice among its four representatives $H=\pm c\pm d\delta$. The readings are $N(mZ+r\delta H)$. Reflections and sign changes preserve the radial counts. The four-way randomization matters for the full labeled array.

Take a large fixed real $v$, then let $S$ grow. Put

$$
 z=S^{1/v},\quad w=\log v,\quad y=z^{1/w},
 \qquad V(x)=\prod_{p\le x}v_p,\quad \ell_x=(C_k/V(x))^{1/k}.
$$

Here $v_p$ is the [fraction of starts surviving at a unit step](../prior/RADIUS.md#1-counts-and-normalizations), and $\ell_x\sim e^{\gamma_E}\log x$ with Euler's constant $\gamma_E$. Write $R=\lfloor t\ell_z^{k/2}\rfloor$ with $t>0$ fixed. A start is in the **early list** if all its readings pass the usual distinctness, size and step-exclusion tests and have no prime divisor through $y$. For each such start and reading record every rational prime $y<p\le z$ dividing it, once per prime. Call this the observed array.

Compare it to the following simulation.

1. Keep the actual early list, including the coordinates of each survivor.
2. For each survivor and each reading, independently across positions, starts and split primes $p\in(y,z]$, make two independent trials of probability $1/(p-1)$. Record $p$ if either succeeds. Record no inert primes.

**Claim.** For some $c>0$ and all sufficiently large fixed $v$ depending on depth and $t$,

$$
 \limsup_{S\to\infty}d_{\rm TV}
 (\text{observed array},\text{simulated array})
 \le \exp(-c v\log\log v). \tag{1}
$$

The two laws have the same first-list marginal. Thus (1) bounds the average conditional total variation distance over that marginal. It permits any statistic of the two lists and intervening marks, including all intermediate cutoffs simultaneously. It does not condition on the value of $h$ or the residues that produced the first list. Those could reveal the answers. No uniform starting value of $S$ as a function of $v$ is claimed.

## 2. Consequences for waiting time

Conditional on the first list, the simulation keeps starts through $z$ independently with probability

$$
 p_{y,z}=\prod_{\substack{y<p\le z\\p\equiv1\bmod 6}}
       (1-1/(p-1))^{2k}
 =(1+o_S(1))\,V(z)/V(y)\longrightarrow w^{-k}.
$$

The ratio follows by comparing factors outside the fixed exceptional primes, with logarithmic error $O_k(\sum_{p>y}p^{-2})$. The last limit uses Mertens in the split progression. Consequently the index $K$ of the first late survivor, ordered by radius and then lexicographically among early starts, behaves like a geometric draw censored at the list length. For an empty result use $K=\infty$. With $A$ the early count, simultaneously in integers $m\ge0$,

$$
 |\Pr(K>m)-\mathbb E(1-p_{y,z})^{\min(A,m)}|
 \le d_{\rm TV}.
$$

Use $T=2C_kt^2$. In the order $S\to\infty$ then $v\to\infty$, $A/w^k\to T$ in probability by the first two moment estimates below. Hence for fixed $x\ge0$,

$$
 \Pr(K>x w^k)\longrightarrow e^{-\min(x,T)},\qquad
 \Pr(K=\infty)\longrightarrow e^{-T}. \tag{2}
$$

All iterated convergence assertions mean that the limit superior in $S$ of the absolute error tends to zero in $v$. Letting $t$ grow afterward removes the censoring for each fixed $x$. The argument applies to any ordering computed from the early list alone.

## 3. Prime-step transfer with specified later tests

Write $N$ for the number of starts in the box. Use the [prime-step distribution estimate and block sieve](../prior/BOUNDED_FACTORS.md#2-what-the-distribution-theorem-supplies), obtained from [Pollack, Lemma 2.3](https://www.pollack-math.net/titchmarsh-final.pdf#page=4). All orders below are fixed while $S$ grows. No distribution theorem with a growing divisor weight is needed.

For an ordered tuple of $j$ distinct starts, let $W$ be its early survival probability for independent uniform unit steps modulo the prime ideals over the tested primes. Primes 2 and 3 use the deterministic tests of the linked proof. We may work with ideal norms through $y$ for the early tests and split ideals in $(y,z]$ for the marks. The probability that any start in the entire box has an omitted inert divisor $\sqrt y<p\le z$ is $o_S(1)$, even multiplied by any fixed power of $N$. Indeed the ideal norm is $p^2\le z^2$, each position excludes at most one unit class and the main probabilities sum to $O(1/\sqrt y)$. Apply the distribution estimate with arbitrary logarithmic savings since $N$ grows only polylogarithmically. The same omission in $W$ costs a relative $O_{k,j}(1/\sqrt y)$. Within-start equalities can likewise be discarded before expanding, by [quadratic slicing](../prior/RADIUS.md#6-what-is-missing-for-primes). All readings exceed $h$ for large $S$.

From here through the two expansions we use the reduced experiment on both sides, dropping these inert tests and the distinctness test. Couple the complete arrays before and after this change by using the same step and the same independent draws for common slots. The preceding error is charged once per array. In particular (3) below has no extra omission error for each specified mark.

For each split ideal in the marking interval record the slot it divides, if any. A slot is a start and a position in that start. For **separated** tuples all $kj$ centers $(m/r)Z$ are distinct and nonzero. Every cleared norm difference including zero as a center is nonzero and $O_{k,t}(R^2)<y$, so a given split ideal hits at most one slot, and each possible hit specifies one unit class. For independent unit steps, the categorical law at that ideal gives probability $1/(p-1)$ to each slot and the remaining probability to no mark. The choices are independent from ideal to ideal.

Choose

$$
 r=\lfloor v/16\rfloor,\quad b=\lfloor v/8\rfloor,\quad
 J=\left\lfloor\frac{v\log\log v}{\log v}\right\rfloor.
$$

For $1\le j\le J$ and any $l\le b$ specified marks at distinct split ideals put $a=\prod_{\rm specified}(p-1)^{-1}$. For separated tuples the actual probability of surviving early and having all these marks differs from $Wa$ by at most

$$
 \Delta Wa+\text{distribution error},\qquad
 \Delta\le e^{-c_1 v\log\log v}. \tag{3}
$$

The case $l=0$ holds even for nonseparated tuples. At every fixed $v$, the sum of the absolute distribution errors over tuples, orders and choices of marks is $o_S(1)$.

Use the [block polynomials](../prior/BOUNDED_FACTORS.md#3-a-uniform-comparison-for-tuples) at the early cutoff $y$ with the above $r$, treating norms through a sufficiently large fixed $Q_0=Q_0(k,J)$ exactly. Above $Q_0$ each block has total failure probability at most $B=2kJ$ by [Mertens in progressions](https://people.math.carleton.ca/~williams/papers/pdf/057.pdf). The independent relative gap is bounded by a fixed multiple of

$$
 e^{20 B/19}\sum_{i\ge0}\frac{B^{2(r+i)}}{(2(r+i))!}.
$$

Here $B/r=O_k(\log\log v/\log v)$, so the factorial bound gives the stated $\Delta$. Multiply both sieve bounds by the required mark indicators. Their ideals are disjoint from the early tests and their main factor is $a$. The total support has norm at most

$$
 C_0 y^{4r+4}z^b=C_0 S^{(4r+4)/(v w)+b/v}\le S^{0.9}
$$

eventually. Each combined squarefree ideal separates uniquely into early and marked parts by norm of its prime factors. For each tuple the number of ways to assign its classes and marks is at most $(1+kj)^{\omega(\mathfrak d)}$ times a logarithmic factor for the block polynomials. The weighted distribution estimate with fixed $v$ absorbs this, all $N^J$ tuples, and the finitely many expansion coefficients. This proves (3).

## 4. From intersections to arbitrary observations

For fixed $j$, the total independent early mass on ordered distinct tuples satisfies

$$
 \sum W\longrightarrow \lambda^j,\qquad
 \lambda=T w^k .
$$

This is the [averaged singular-series formula](../prior/RADIUS.md#5-averaging-the-singular-series-and-the-congruence-limit) at the early cutoff. Tuples sharing centers contribute $o_S(1)$ by the overlap bound, since $t,w,j$ are fixed. In particular (3) without marks gives upper and lower factorial moments of $A$ within $\Delta\lambda^j+o_S(1)$ of $\lambda^j$. This proves the concentration used in §2 and bounds the mass of nonseparated tuples under the true distribution.

Here is the inclusion-exclusion device used twice below. For a function $g$ of subsets with $|g|\le1$, define $c(D)=\sum_{E\subseteq D}(-1)^{|D|-|E|}g(E)$. On an observed set $F$ we have $g(F)=\sum_{D\subseteq F}c(D)$ and $|c(D)|\le2^{|D|}$. If we retain only $|D|<b$, the error is zero for $|F|<b$ and otherwise bounded by $3^b\binom{|F|}b$. Indeed $\binom{|F|}i\le\binom{|F|}b\binom bi$ for $i<b\le |F|$. The argument also works for sets of points carrying marks by restricting marks to the retained points.

**First expansion, over marks.** On a fixed separated tuple let $g$ be any test of its late marks with $|g|\le1$. Expand over the set of marked ideal-slot pairs up to order $b-1$. In the actual and categorical models inconsistent subsets contribute zero. The sum of $a$ over all consistent subsets of size $l$ is at most $B_1^l/l!$, where we may take

$$
 B_1=kJ(\log w+1)\ge kj\sum_{y<p\le z,\ p\ {\rm split}}\frac2{p-1}
$$

for sufficiently large $S$. By (3) the error comparing the actual joint expectation of early survival times $g$ to $W$ times the categorical expectation is at most

$$
 W\left(\Delta e^{2B_1}+(2+\Delta)\frac{(3B_1)^b}{b!}\right)
 +\text{summable distribution errors}.
$$

The second term inside parentheses bounds the two truncation errors using (3) at order $b$. Since $B_1/b=O_k((\log\log v)^2/\log v)$, the parentheses are at most $e^{-c_2 v\log\log v}$ for large $v$. Replacing $W$ by the actual early intersection probability costs (3) at $l=0$. The categorical law can be replaced by independent Bernoulli marks at a total cost per tuple of $O((kj)^2\sum_{p>y}p^{-2})$ times its early probability, by comparing the no-hit, one-hit and multiple-hit probabilities at each ideal. This is negligible after summation at fixed $v$. Forgetting the orientation of the two split ideals produces exactly the rational-prime simulation of §1.

**Second expansion, over early survivors.** Apply the same device to any bounded test of the entire marked array, expanding in subsets of the early survivors up to order $J-1$. Both experiments have the same early count. Their combined truncation error is bounded by

$$
 2\cdot3^J\mathbb E\binom AJ
 \le 2(1+\Delta)\frac{(3\lambda)^J}{J!}+o_S(1).
$$

Since $\log(J/\lambda)\sim\log v$, this is $O(e^{-c_3 v\log\log v})+o_S(1)$. At order $j<J$ the magnitude of the coefficient is at most $2^j$. Nonseparated tuples have negligible total mass even with these factors. For separated tuples sum the preceding marked-test bound with the unordered tuple factor $1/j!$. The exponential error is multiplied by at most $\exp(2\lambda)$, absorbed because $(\log v)^k=o(v)$. This is uniform in the bounded test and proves (1).

## 5. The limit of this argument

The box in (1) has radius of order $(\log S/v)^{k/2}$. To keep the conjectured radius while $v$ grows, $t$ here would have to grow like $v^{k/2}$. Then $\lambda$ outgrows $J$ and the last truncation bound fails. Also the sieve support used to follow the late marks would exceed the level of distribution near the square root of the readings. The proof justifies neither continuation. The [rank reduction at the original radius](clock.md) treats the early count there separately.
