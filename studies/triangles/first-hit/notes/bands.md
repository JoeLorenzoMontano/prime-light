# One vector can reorder whole annuli

**Proof draft for review.** One two-dimensional lattice vector determines the entire rearrangement below. It preserves the number of genuine hits, the number of screened candidates and all relative positions inside each transported annulus. Even so, the reordered search has the predicted Poisson limit for genuine hits. The unchanged first-radius law is still open.

## 1. An involution and two conditional limits

Use the [prime steps and positions](../README.md#definition-and-conjecture), with $k=4q+2$ at any fixed depth. Write $\delta=\sqrt{-3}$, $L=2\log S$, $D=L^{k/2}$, $\rho(Z)=\max(a,|b|)$ for $Z=a+b\delta$, and $R(s)=\lfloor D\sqrt{s/(2C_k)}\rfloor$. Let

$$
 w=\lfloor D/\sqrt L\rfloor,\quad i(Z)=\lfloor(\rho(Z)-1)/w\rfloor,\quad
 V=S/L^2,\quad W=\lfloor S/L\rfloor.
$$

Choose one vector $P=x+y\delta$ uniformly on the lattice in $V/2<x\le V$, $|y|\le V$, independently of the uniform eligible prime scale $h$. In $B_W$, swap the entire band $i(Z)=i$ with its translate by $iP$ for $1\le i\le\lfloor L^{3/4}\rfloor$. Fix every other point. All bands being moved lie in a square of radius $O(D L^{1/4})$. The gaps in the translated first coordinates are at least $V/2-O(DL^{1/4})$. The copies lie inside $B_W$ for large $S$. Thus these swaps define an involution, with the innermost band fixed.

At display position $Z$, test the actual readings of the start occupying this position after the swaps. Throughout every fixed interval $0\le s\le T$, the start displayed at $Z\in B_{R(s)}$ is

$$
 Y=Z+i(Z)P .
$$

Let $X(s)$ count genuine hits displayed in $B_{R(s)}$. Its increments on any finite list of disjoint intervals converge jointly to independent Poisson variables with means the interval lengths. There are two ways to hold one variable fixed.

* For a typical choice of the single vector $P$, use the same rearrangement for the entire shell of prime scales and vary only $h$.
* For a typical eligible prime scale $h$, fix the scale and vary only $P$.

More precisely each conditional probability for fixed increment counts converges in probability over the choice being held fixed. In particular the first-hit tail tends to $e^{-s}$, uniformly on compact intervals in probability. The same conclusion holds for the first genuine rank divided by $m$ in the [screened list](clock.md#1-statements) ordered by display position. The transformation changes the order alone. It neither creates prime tuples nor reassigns the primality labels inside a band independently.

## 2. Which tuples need the prime-pattern theorem?

Put $H=c+d\delta$ with $c,d>0$, $N(H)=h$ and use the $k$ positions $(m',r)$ with slopes $\lambda=m'/r$. In a mixed factorial moment fix $j$ distinct displayed starts $Z_l$ in prescribed radial intervals, and put $i_l=i(Z_l)$. Call a tuple regular here if all $i_l>0$ and the $kj$ numbers $\lambda i_l$ are pairwise distinct. For every fixed band there are $O_{q,T}(D^2/\sqrt L)$ possible points. Specifying one index restricts a conflicting one to a fixed finite list. Hence the total number of irregular tuples is $O_{q,j,T}(D^{2j}/\sqrt L)$.

For a regular tuple use the genuine prime-element forms

$$
 H,\qquad m' i_l P+r\delta H +m'Z_l . \tag{1}
$$

Any two linear parts have joint rank four over the rationals. Indeed the two-by-two determinant over $\mathbb Q(\delta)$ is nonzero by regularity. The same holds in both doubled systems used to compute the conditional second moments below.

1. Two independent steps $H_1,H_2$ and a shared $P$, including both step forms.
2. Two independent vectors $P_1,P_2$ and a shared $H$, including the step form only once.

Across copies use the nonzero coefficient of the independent variable in each reading. No restrictions between the two regular tuples are needed. These rank conditions give the finite-cokernel hypothesis in [Kai, Theorem 12.1, p. 54](https://arxiv.org/pdf/2306.16983#page=54).

For clarity, take a system with $a$ step variables and $b$ vector variables and $n$ readings. The three cases have $(a,b,n)=(1,1,kj),(2,1,2kj),(1,2,2kj)$. Let $\mathcal R=\mathbb Z[\delta]$, $\mathcal O=\mathbb Z[(1+\delta)/2]$, $c_K=\pi/(3\sqrt3)$ and $t_p=p^2/|(\mathcal O/p\mathcal O)^\times|$. At a rational prime $p$ take each step independently uniform in $(\mathcal R/p\mathcal R)^\times$ and each vector independently uniform in $\mathcal R/p\mathcal R$. Write $b_p$ for the probability that every reading is a unit, including the offsets $Z_l$ in its argument. Define

$$
 \mathfrak S=c_K^{-n}\prod_p t_p^{\,n} b_p .
$$

In each case the probability over the indicated prime steps and vectors of the simultaneous genuine tests is

$$
 L^{-n}(1+O_{q,j,T}(1/L))\mathfrak S+O_{q,j,T,A}(L^{-A}) \tag{2}
$$

for arbitrary fixed $A$. To justify this, apply Kai on the products of the vector rectangles and the positive-quadrant elliptical shells, expanding each shell as a difference of convex sets. Its bounding parameter is $\lceil3S\rceil$. Coefficients are $O_{q,T}(\sqrt L)$, offsets $O_{q,T}(D)$, and the error exponent may be arbitrarily large. After volume normalization the loss from the vector rectangles is only $O(L^{4b})$. Each independent step supplies the local factor $2/3$ at 2, since only half of its suborder residues are units and $t_2=4/3$. Elsewhere its normalized factor is one. Its area $\pi\sqrt3 S^2/4$ times $2/(3c_K)$ is $3S^2/2$, agreeing with $L$ times the count of positive prime representatives up to relative $O(1/L)$ by the prime number theorem in fixed progressions with its classical logarithmic error. Equivalently one may use $1+o(1)$ throughout by the qualitative theorem. This is the [broad count normalization](shifted.md#5-fixing-one-translation-and-varying-the-prime-scale).

All readings exceed $h$ for the relevant step and have size comparable to $S^2$. Remove nonzero weights at composite prime-power norms as in [the broad count](shifted.md#2-broad-counts-supply-the-mean). Fixing other variables and varying the relevant step gives $O(S\log S)$ such points per form by injectivity. Within each start, equality of two readings cuts out a nonzero polynomial in the step, hence $O(S)$ choices. These losses are negligible even with the fixed powers of $L$ from all weights. The remaining weights equal $L+O(1)$, giving (2).

## 3. Averaging the local factors across offsets

For one or both regular tuples, the sum of $\mathfrak S$ equals $C_k^{n/k}$ times the number of tuples, up to $o(D^{2n/k})$. Radial restrictions remain in force. Here are details to handle the growing integer coefficients.

First fix the band indices. Outside a fixed finite set and the prime divisors of an integer $\Delta_0\ne0$ of size $L^{O_{q,j,T}(1)}$, every pair of linear parts retains joint full rank in the residue fields. Take the product of norms of one nonzero two-by-two minor per pair over $\mathbb Q(\delta)$, clearing any fixed denominators. At those good primes, $t_p^n b_p=1+O_{q,j}(p^{-2})$ uniformly in every offset. At split primes each form excludes one residue per field coordinate with probability $1/p$, and two exclusions coincide with probability $1/p^2$ for independent uniform inputs before step conditioning. The two field coordinates are independent. Divide by the step unit probabilities. At inert primes any one vanishing already has probability $O(p^{-2})$. At the exceptional primes greater than 3 the individual forms still surject by the coefficient $r\delta$ in the step, giving $1+O_{q,j}(p^{-1})$.

Truncate at $z=c\log L$ with a sufficiently small fixed $c>0$. The tail is $1+o(1)$ uniformly since

$$
 \sum_{p\mid\Delta_0,\ p>z}1/p\ll_{q,j,T}\frac{\log L}{z\log z}=o(1).
$$

The truncated product is nonnegative and at most $(\log L)^{O_{q,j}(1)}$ by Mertens. Take $c$ so that $M=\prod_{p\le z}p\le L^{1/8}$ eventually. A band clipped by a prescribed shell is a difference of two boxes of radius $O_T(D)$. For any fixed residue pair modulo $M$ its count differs from the total divided by $M^2$ by $O_{q,T}(1+D/M)$. Thus replacing each offset by independent uniform residues in the truncated product costs $o(D^{2n/k})$ in total. For one offset the sum of absolute discrepancies over residues and $O_T(\sqrt L)$ bands is $O_{q,T}(\sqrt L DM)$, which is $o(D^2)$ even after the polylogarithmic factor since $D\ge L$. Use telescoping over the fixed list of offsets. Regularity depends only on the indices, and already implies distinct displayed starts within a copy.

At fixed step and vector residues, translating the independent offset residues by $i_lP$ and dividing by the corresponding unit step leaves them independent uniform. The complete mean of the product therefore gives

$$
 c_K^{-n}\prod_{p\le z}t_p^n v_p^{n/k}\ \longrightarrow\ C_k^{n/k}.
$$

The uniform tail estimate applies to this bounded aggregate as well. This proves the claimed average. The same proof works with the product truncated at any larger growing cutoff.

## 4. Removing irregular tuples

Fix a possible vector $P$. For a tuple use the distinct centers $\lambda Y_l$ in the step plane. If all $kj$ centers are distinct, the [step sieve](../prior/RADIUS.md#4-step-counts-for-a-fixed-tuple) gives an upper bound $O_{q,j}(L^{-kj}(\log L)^{C_{q,j}})$ for the genuine probability. Indeed the cleared product of center differences has size $S^{O_{q,j}(1)}$, so the exceptional weight is bounded by a power of $\log L$ by splitting at $\log S$ in the Mertens product. The sieve proof applies because all $Y_l=o(S)$, which is all the lower bound on reading sizes needs. Using just one quadrant costs at most a constant. The total from irregular tuples of this kind is $o(1)$.

When centers are shared, the [component count](../prior/RADIUS.md#shared-centers) still works because the displayed map is injective and each $Y_l$ has positive first coordinate. With $a<j$ components there are $O_{q,j,T}(D^{2a})$ choices by choosing a root per component and using one of finitely many positive dilations along each edge. There are at least $ka+2(j-a)+2$ distinct centers for $q\ge1$. Retaining one form per distinct center, the same sieve then gives $o(1)$ for their total. For $q=0$ sharing is impossible.

By (2) and §3 the sum over regular tuples has the limiting mixed factorial moments of independent Poisson counts, since a display shell of area-time length $s$ has $D^2s/C_k+O_{q,T}(D)$ points. For either conditioning, its conditional expectation has second moment tending to the square of the limit by applying the doubled calculation. Thus the regular contribution converges in probability to that limit. The omitted contribution tends to zero in conditional probability by Markov on its unconditional mean. This proves conditional convergence of every fixed mixed factorial moment. For the claimed conditional distributions, from any subsequence take a further one on which all orders for the prescribed intervals converge almost surely, then use moment determinacy of independent Poisson counts. For the uniform first tail, use a fixed finite mesh and monotonicity.

## 5. Retaining the actual early list

Take $u,y_0=\exp(L/u), V(y_0),m$ as in [the rank argument](clock.md#1-statements). Thus $m=L^k V(y_0)/C_k\to\infty$ and $m=L^{o(1)}$. Write $A(s)$ for the number of displayed early survivors through $R(s)$ with the original distinctness and size tests. We need only

$$
 A(s)/m\ \longrightarrow\ s\quad\text{in probability over }(h,P). \tag{3}
$$

This also implies the corresponding conditional convergence in probability in both directions by Markov. We prove (3) by the first two factorial moments. No conditional independence of labels is assumed.

For $j=1,2$ we first compare the joint screen to its local model, averaged over both variables. In the sum for a factorial moment we may average $H$ over all four representatives. Negation permutes the readings, and conjugation combined with conjugating $P$ and every $Z_l$ preserves the shell counts and domain. Then, fixing $P$, the [prime-step block comparison](../prior/BOUNDED_FACTORS.md#3-a-uniform-comparison-for-tuples) replaces step residues by independent uniform units through the rational primes $p\le y_0$. Its proof for a fixed tuple applies to the actual $Y_l$ since each position still excludes at most one unit class per field. Use $r=\lfloor u/16\rfloor$ as in [the rank proof](clock.md#3-mixed-moments-on-actual-prime-scales). This gives multiplicative bounds $1\pm o(1)$ on the model mass plus absolute errors $O_A(L^{-A})$ for every fixed $A$ per tuple, including the inert correction. Removing equalities costs a negligible additive error by the same slicing in the step as before.

Next average the model over the actual vector rectangle. For each $p$, after averaging the step, let $1-b_p(P)$ denote the probability that at least one test fails. Here $b_p(P)$ is the local success probability for this fixed vector. For every $P$ and $p>3$ the failure probability is $O_{q,j}(1/p)$ by the same unit-step constraint. Thus we can again use block inclusion-exclusion now with rational primes and factors $1-b_p(P)\in[0,1]$ in place of failure indicators. The inequalities hold pointwise by introducing auxiliary independent Bernoulli variables at fixed $P$ with those probabilities and taking their expectation. Small primes are handled exactly. For a squarefree selected product $d$, each term has magnitude at most $C_{q,j}^{\omega(d)}/d$ including the bounded small-prime factors after increasing $C_{q,j}$. Its period divides $d$ in both coordinates. Its rectangle average therefore differs from the complete residue average by $O_{q,j}(C_{q,j}^{\omega(d)}/V)$ since $d\le S^{1/2+o(1)}<V$. Summing over the support and the $O(1+\log\log y_0)$ block products still gives $S^{-1/2+o(1)}$. The independent-prime upper and lower estimates again have relative gap $o(1)$, now comparing to independent uniform residues for **both** the vector and the unit step.

For regular tuples this independent mass is $\prod_{p\le y_0} b_p$ with the averaged $b_p$ of §2. The truncated version of §3 gives total $(ms)^j+o(m^j)$ at radius $R(s)$. To see the normalization directly, after the complete average of offsets at small primes the local factors are $v_p^j$, and the tail of $\prod t_p^{kj} v_p^j$ beyond $y_0$ tends to one.

For irregular tuples an upper bound suffices. At fixed $P$, before averaging its residues, the independent step mass is
$\ll_{q,j}(\log y_0)^{-M'}(\log L)^{O_{q,j}(1)}$
where $M'$ counts distinct centers of the actual $Y_l$. This is the [congruence bound](../prior/RADIUS.md#4-step-counts-for-a-fixed-tuple) with the same size estimate on the exceptional weight as in §4. Applying the first block comparison alone, the two irregular-tuple counts from §4 give a total $o(m^j)$ since $\log y_0=L^{1-o(1)}$, $D^2=L^k$ and $m\asymp u^k$. This proves (3).

Order the screened list in $B_W$ by display radius, breaking ties lexicographically at the display positions. Let $K$ be the rank of its first genuine hit, with infinity if none exists. In the broad box every genuine hit is screened in for large $S$. For $s>0$ and $0<\epsilon<s$, with probability tending to one,

$$
 A(s-\epsilon)\le ms\le A(s+\epsilon).
$$

On this event the absence of genuine hits through $R(s+\epsilon)$ implies $K>ms$, and $K>ms$ implies absence through $R(s-\epsilon)$. Use (3), the two conditional Poisson limits and then $\epsilon\downarrow0$ to obtain the $e^{-s}$ tail in both conditional senses. Monotonicity gives uniformity over compact intervals including zero.

## 6. Scope

The vector has only $O(S^2/L^4)$ possible choices. Within each displayed band, distances between any two points are unchanged. A uniformly selected point in $B_{R(T)}$ has its entire lattice neighborhood of radius $o(w)$ inside the same band with probability tending to one, by counting the strips at band boundaries and the axis. The displacement between successive bands is generally much larger than the search radius. This added variable is what makes the pairwise rank condition available. The identity transformation and the law for the unmodified origin remain outside the proof.

The [finite checker](../checks/check_bands.py) tests a small involution, ranks for the doubled systems and local residue counts. [Output](../checks/check_bands.txt). These checks do not prove the asymptotic estimates.

## 7. Bands can approach the search radius in size

We can in fact take $w=\lfloor D/J\rfloor$ for **any** $J=J(S)\to\infty$ with $J\le\sqrt L$. This lets the arrangement preserve all neighborhoods up to any prescribed size $r=o(D)$ away from a vanishing fraction of band boundaries, by choosing $J$ with $rJ=o(D)$. The outermost band moved still has radius $O(D L^{3/4})$, negligible compared with $V$. For the compact-time calculation only $O_T(J)$ indices occur. The regular-tuple proof is unchanged. For the irregular count replace $1/\sqrt L$ by $1/J$. The crude weight bound of §4 for a tuple **without shared centers** now needs a replacement, as $J$ could grow arbitrarily slowly.

Extend each clipped band to its full band in upper bounds. This leaves $O_{q,T,j}(D^{2j}/J)$ irregular tuples before imposing any distinctness conditions, since each full band has size $O_{q,T}(D^2/J)$. Conditional on any fixed list of band indices and fixed $P$, the exceptional weight averaged over independent uniform offsets in their respective full bands is bounded by a constant, counting zero for tuples with any center coincidence. We prove the assertion by adapting the [short-offset calculation](shifted.md#4-averaging-the-bad-prime-factors-over-short-offsets).

By Hölder it suffices to bound a fixed power of the weight for one nonzero cleared center difference $F$. Choose one of the offsets with nonzero coefficient. Holding all others fixed, $F$ is a fixed nonzero integer multiple of this offset plus a constant depending possibly on the band indices and $P$. This includes the case of two positions at the same offset, after combining coefficients. Omit the fixed primes dividing that coefficient. Each full band decomposes into at most three rectangles with both side lengths at least $w$ (skip empty pieces). Consequently for squarefree $d\le w$ on the regular primes the chance that $d\mid N(F)$ is $O(2^{\omega(d)}/d)$ by counting complete residues as in the linked proof. For $p>w$ the chance is at most $O(1/w)$, by fixing the second coordinate and counting at most two roots in the first coordinate modulo $p$ in each rectangle.

Absorb the chosen power of the weight into factors $1+C/p$. For primes through $w$, terms of the squarefree expansion indexed by $d\le w$ have bounded total expectation by convergence of $\sum (2C)^{\omega(d)}/d^2$. For $d>w$ select a subproduct $e\in[\sqrt w,w]$, using one prime in this interval or multiplying smaller primes until reaching it. The remaining product costs at most $O((\log w)^C)$ by Mertens. Thus the expected tail is $O_C((\log w)^C w^{-1/4})$ as in the short-offset calculation.

For nonzero $F$, the whole product is $O((\log L)^C)$ after adjusting $C$ since $N(F)\ll S^{O(1)}$. By telescoping, the increase from primes larger than $w$ is bounded by this maximum times $\sum_{p>w,\ p\mid N(F)} C/p$. The latter has mean $O_C((\log L)/w)$ by the single-prime bound and Mertens through $S^{O(1)}$. Hence the expected increase tends to zero, since $w\gg\sqrt L$. This proves the asserted bounded mean.

Apply this estimate instead of the maximum weight in §§4–5. The irregular contribution without sharing is now $O(1/J)$ for the genuine moments and $O(m^j/J)$ for the screen moments apart from the negligible transfer errors. The argument with shared centers still has a power saving in $L$ and needs no change. This proves the extension.
