# Recovering genuine hits from upward changes of one radial sum

**Research draft.** Keep the original box at the origin. A positive increment in the sum below certifies a genuine ten-prime hit. For almost every scale the increments at integer radii recover **every** hit count up to the predicted distance, even when the initial divisor cutoff grows more slowly than every positive power of the scale. The open task is to estimate the positive increments. The [start-norm variant](norm.md) further lowers the initial cutoff by using finer groups. The result uses a nonlinear statistic of divisor sums, so it does not settle the law.

## 1. A first-order statistic on each radial interval

Use the [ten-prime setup](../README.md#definition-and-conjecture). Choose a uniform eligible prime scale $S^2<h\le4S^2$, put $L=2\log S$, and take $R=\lfloor tL^5\rfloor$ with $0<t\le T$ for a fixed $T$. Each start $v=(a,b)$ has radius $\rho(v)=\max(a,|b|)$ and readings $n_i(v)$. Keep the distinctness and size tests, including exclusion of $h$.

Let $Y\to\infty$, $Y\le\log S$. Initially retain starts with no prime divisor of any reading at or below $y=e^Y$. Write $J_v$ for this indicator including the distinctness and size tests. For each retained start set

$$
 D_v=\sum_{i=1}^{10}\sum_{y<p\le\sqrt{n_i(v)}}\mathbf1_{p\mid n_i(v)},\qquad
 F_h(r)=\sum_{\rho(v)\le r}J_v(1-D_v).
$$

The inner sum runs over rational primes. A genuine start contributes $+1$. Every other retained start contributes zero or a negative integer. Genuine starts pass the initial cutoff for all large $S$ since every reading is comparable to $S^2$. One may also use the individual cutoffs $n_i^{1/3}$ or $n_i^{2/5}$ in both places, taking $Y$ to be a common lower bound for their logarithms. For those cutoffs $D_v$ counts semiprimes including squares.

Divide the integer radii $1,\ldots,R$ into consecutive intervals of width at most $w$ with $1\le w\le R$. Let $\Delta_B F$ be the change over an interval, $X_B$ its genuine hit count, $X=\sum_B X_B$ and $Q=\sum_B(\Delta_B F)_+$, with $x_+=\max(x,0)$. Then

$$
 0\le X_B-(\Delta_B F)_+,\qquad
 \boxed{\mathbb E(X-Q)\ll_T w L^5/Y^{10}.} \tag{1}
$$

In particular the probability of **any** wrong interval count, even at a single radius, is at most the same bound, since the losses are nonnegative integers. The proof below does not assume independent primes.

## 2. Why this gives a different test

* With $Y=L^{3/5}$ and unit intervals, (1) gives $O_T(1/L)$ probability of any error. For any $Y/\sqrt L\to\infty$ unit intervals suffice asymptotically. In particular the subpower cutoff $Y=\log S/\log\log S$ used in the [earlier initial sieve](../prior/transfer.md#1-normalized-candidates-at-the-genuine-radius) works. At unit width the same good event gives correct counts **simultaneously at all radii** up to $TL^5$ by taking the largest box.
* With the cutoff $n_i^{1/3}$ or $n_i^{2/5}$ we have $Y\asymp L$. Use $M$ roughly equal intervals, width at most $\lceil R/M\rceil$ for each fixed $M$ and large $S$. Then the error in (1) is $O_T(1/M+L^{-5})$. Thus the conjectured survival probability at fixed $t$ is equivalent to

$$
 \lim_{M\to\infty}\limsup_{S\to\infty}
 \left|\Pr\{F_h(0),F_h(\lfloor R/M\rfloor),\ldots,F_h(R)
        \text{ is nonincreasing}\}-e^{-2C_{10}t^2}\right|=0,
$$

where the endpoints are $\lfloor jR/M\rfloor$ for $0\le j\le M$. In fact the probability of no genuine hit is at most that of no positive increment, and their difference is bounded by (1). This also gives a criterion for **positive coverage**. At fixed $t>0$ a strictly positive limiting lower probability of a genuine hit holds if and only if for some fixed $M$ the probability of at least one positive increment has strictly positive lower limit. Each positive increment certifies coverage. In the other direction choose $M$ large enough to make the error smaller than half the lower limit for genuine coverage.

Equivalently, choose **one** of these $M$ intervals uniformly, independently of the prime scale. Positive coverage in the limit inferior is equivalent to a positive limiting lower probability that the following inequality holds on this single random interval, for some fixed $M$:

$$
 \#\{\text{retained starts in the interval}\}
 >
 \#\{\text{semiprime readings in those starts, counted with multiplicity}\}.
$$

Indeed the single-interval probability is between $1/M$ and one times the probability of any positive increment. This equivalence uses the two specified power cutoffs, for which the divisor count is exactly the number of semiprime readings.

For the mean, $2Q=F_h(R)+\sum_B|\Delta_B F|$. A positive lower limit for the expectation of this single expression for any fixed partition would suffice for positive coverage by [the second moment upper bound](../prior/PRIME_UPPER.md#1-result-and-its-use). A positive lower limit for genuine coverage also implies one for some fixed $M$ by the probability criterion.

Each increment is linear in tests of **one further divisor at a time** beyond the initial cutoff. At either fixed power cutoff it is just the total retained count minus the total semiprime count over the interval. The [earlier recovery method](recovery.md) keeps higher moments at a single radius. Here we keep changes with radius and take positive parts. The initial gate still examines all ten readings. The distribution of the changes can encode high-order dependence. Knowing the mean of $F_h$ alone is insufficient. The constants in (1) need not be small at accessible scales.

## 3. Proof of (1)

A lost genuine hit requires a different retained start in the same interval. Thus $X-Q$ is at most the number of ordered pairs $(v,u)$ with $v$ genuine, $u\ne v$ retained and $|\rho(v)-\rho(u)|<w$. This bound holds for any such partition.

**A mixed upper sieve.** For two starts sharing no center $(m/r)Z$, the probability of this pair of successes is at most

$$
 \ll W(\Delta)L^{-10}Y^{-10}, \tag{2}
$$

using the product of cleared center differences including zero and the exceptional-prime weight of [RADIUS §3](../prior/RADIUS.md#3-uniform-bounds-on-exceptional-prime-factors), with a sufficiently large fixed coefficient in $W$. For clarity, use the [sieve square of §4](../prior/RADIUS.md#4-step-counts-for-a-fixed-tuple) in the step coordinates with $D_0=\lfloor S^{1/10}\rfloor$. At regular split primes $p\le D_0$ outside $\Delta$ require the step and the ten genuine readings to survive. At $p\le y$ also require the ten retained readings to survive. All these are necessary tests. The forbidden fraction is $1-(1-\kappa_p/p)^2$ with $\kappa_p=11+10\mathbf1_{p\le y}$. Every center excludes one distinct residue in each split field.

The same orthogonal expansion bounds the number of possible steps by $O(S^2/G+S D_0^4)$, with $G$ the sum up to $D_0$ of squarefree weights whose local increment is $(1-\kappa_p/p)^{-2}-1$. For $z=D_0^{1/(8\cdot21)}$ at least half the product mass up to $z$ is on indices at most $D_0$ since the mean logarithm is at most $4\cdot21\log z$. Mertens in the split progression as in RADIUS gives

$$
 G\gg (\log z)^{11}\big(\log\min(y,z)\big)^{10}/W(\Delta)
 \gg L^{11}Y^{10}/W(\Delta).
$$

For the second inequality $\log z$ is a fixed positive multiple of $L$ up to a vanishing error and $Y\le L/2$. Divide by the number of eligible prime scales, of order $S^2/L$, bounding positive representatives by the full step box. This proves (2).

**Averaging on fixed boundaries.** For fixed positive radii $r,s$ the sum of $W(\Delta)$ over the pairs in (2) with those radii is $O(rs)$ uniformly. Each boundary is covered by the vertical segment $(r,b)$ and the two horizontal segments $(a,\pm r)$, and likewise for $s$. Allowing corners to occur twice gives an upper bound. For each difference of centers, fix the free coordinate on one segment if necessary and vary a coordinate on which the difference depends. A difference within one start, including a difference with zero, depends on that start's free coordinate. After clearing denominators the difference is $A x+B$, where $x$ runs on an interval of length $O(r)$ or $O(s)$ and $A$ is a fixed nonzero integer or integer multiple of $\sqrt{-3}$. Enlarge the finite excluded set so $N(A)$ is invertible at regular primes.

Write $l$ for the length parameter $r$ or $s$ on the varying segment. For squarefree $d\le l$ on regular primes, $d\mid N(Ax+B)$ restricts $x$ to at most $2^{\omega(d)}$ classes modulo $d$ by the quadratic leading coefficient. Thus the fraction is $O(2^{\omega(d)}/d)$ relative to all points of the segment. On pairs under consideration no difference is zero. For a cross difference one may vary the coordinate on the **longer** segment, so every nonzero norm under consideration is $O(l^2)$. This bound also holds for a difference internal to one start.

For any fixed power of the individual weight, majorize each local factor by $1+C/p$. In the squarefree expansion the terms $d\le l$ have bounded average by convergence of $\sum_d (2C)^{\omega(d)}/d^2$. At $d>l$, each individual nonzero norm $n\ll l^2$ contributes at most

$$
 l^{-1}\sum_{d\mid n,\ d\ {\rm squarefree}} C^{\omega(d)}
 =l^{-1}(1+C)^{\omega(n)}\ll_C 1.
$$

Indeed $(1+C)^{\omega(n)}\ll_C n^{1/2}$ by absorbing finitely many small primes. Hölder over the fixed list of differences proves the asserted weight bound. Summing (2) over radii with $|r-s|<w$ now costs $O(w R^3 L^{-10}Y^{-10})$.

**Shared centers.** By [RADIUS §2](../prior/RADIUS.md#shared-centers) these require $u=\lambda v$ with $\lambda$ in a fixed finite set of positive rational numbers excluding one. The radius constraint then forces $\rho(v)\ll w$. For each genuine $v$ there are boundedly many choices of $u$. The one-start upper bound in RADIUS therefore gives $O(w^2/L^{10})$ in expectation, absorbed into (1) since $w\le T L^5$ and $Y\le L$. This completes the proof.

## 4. Exploratory finite check

We reused the [restricted 1,152-scale sample](../density/README.md#4-a-separate-route-to-a-lower-bound), including its extra billion cutoff. For integer radii the positive increments at the stricter cutoff recovered **2,544 of 2,550 starts** and confirmed hits on **1,028 of 1,030 covered scales**. The first recorded hit radius disagreed on three scales, counting misses as disagreements. The weaker cutoff recovered 2,500 starts and confirmed 1,023 covered scales. Wider intervals allowed more cancellation. At width 700 the stricter cutoff recovered only 2,059 starts. These are retrospective checks of the method, with no claim about the size of its asymptotic error constant.

[Checker](../checks/check_radial.py) · [Output](../checks/check_radial.txt). Run the checker with the trace from the roughness scan as argument. Without arguments it verifies only the 12,288 small signed-sum cases.
