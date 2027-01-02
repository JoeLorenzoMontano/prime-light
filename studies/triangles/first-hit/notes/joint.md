# Two or three prime readings together on a genuine prime step

**Analytic draft for review.** We compare simultaneous prime counts in specified positions when the remaining positions undergo two different divisor screens. The step is prime in both counts. The estimate transfers a correlation to a much smaller modulus. It leaves its size open, even whether the normalized count has a positive lower limit on average.

## 1. Statement

Use [the ten-position notation](cycles.md#1-statement-for-genuine-prime-steps), with a uniform eligible prime $h=N(H)$, $H$ its positive representative, $R=\lfloor tL^5\rfloor$ for fixed $t>0$ and $L=\log S^2$. Fix a set $J$ of $d=2$ or $3$ distinct positions. Let $C_{J,w}$ count geometrically admissible starts with genuine primes at every position in $J$ in the **same row** and all other readings screened through $w$. Put

$$
 M_{d,w}=n_R V(w)\theta_w^d,\qquad
 z=\frac{\log L}{\sqrt{\log\log L}},\qquad x=\exp(L^\alpha).
$$

For any fixed $1\le p<\infty$ the claim is

$$
 \boxed{\left\|\frac{C_{J,x}}{M_{d,x}}-\frac{C_{J,z}}{M_{d,z}}\right\|_{L^p(h)}=o(1)}
 \qquad
 \begin{cases}
 0<\alpha<7/16 & (d=2),\\
 0<\alpha<1/14 & (d=3).
 \end{cases}\tag{1}
$$

One may weight each row by a product of arbitrary real functions of the individual prime elements $E_j$ for $j\in J$, each bounded by one. Use the same weights at both cutoffs. All estimates are uniform in those functions. The result does not establish independence of the prime events.

## 2. Removing one or two genuine prime conditions by squaring

Let $s=d-1$. Renumber the specified positions $1,\ldots,s+1$, with slopes $\sigma_i=m_i/r_i$. Assign slope $\sigma_0=0$ to the step. For independent lattice offsets $T_1,\ldots,T_{s+1}$ in $[0,R)^2$ and $T_0$ in $[-bR,bR]^2$, set

$$
 H=C-\sum_{j=1}^{s+1}m_jT_j,\qquad
 Z=T_0+\delta\sum_{j=1}^{s+1}r_jT_j,\qquad
 D_\sigma=H+\sigma Z/\delta
 = C+\sigma T_0/\delta+\sum_{j=1}^{s+1}(\sigma-\sigma_j)r_j T_j .
$$

Here $\delta=\sqrt{-3}$, $b=2+3\sum_j |r_j|$ and $C$ is independent uniform in the lattice annulus $S-b'R<|C|\le2S+b'R$ for $b'=2+2\sum_j m_j$. Thus every target $(H,Z)$ has exactly $R^{2(s+1)}$ representations. We have $H=D_0$, $E_j=r_j\delta D_{\sigma_j}$, and each of these $s+2$ distinguished labels ignores its own offset $T_j$.

Write $F_j$ for $L/c_*$ times the prime-norm indicator at distinguished label $j$, including any allowed bounded weight. For $F_0$ impose the original positive step shell and insert any sign depending on $H$. Write $K$ for the box indicator $Z\in B_R$ times the indicators of screening through $z$ at the $9-s$ remaining readings, divided by $d_z^{9-s}$. Write $P$ for their indicators of avoiding divisors in $(z,x]$ times $(d_z/d_x)^{9-s}$, and $B=K(P-1)$. Drop the norm equality exclusions with negligible normalized cost by [the polynomial slicing estimate](cycles.md#2-two-prime-endpoints). All norms are comparable to $S^2$. Our target is

$$
 \mathbb E B\prod_{j=0}^{s+1}F_j=o(1). \tag{2}
$$

Indeed the multiplicity, the $\asymp S^2/L$ prime steps and the arbitrary sign give
$\mathbb E_h |C_{J,x}-(d_x/d_z)^{9-s} C_{J,z}|=o(n_R d_x^{9-s}/L^{s+1})$.
We return to the normalization below.

Fix a sufficiently large even $n$ as in §4, take $u=(\log\log L)^{1/(100n)}$, $y=\exp(L/u)$. Write $\nu_j$ for the indicator of screening distinguished label $j$ through $y$, divided by $d_y$. Thus $|F_j|\ll u\nu_j$. First apply Cauchy–Schwarz in all variables except $T_0$, using measure $\nu_0$ and pulling out $F_0/\nu_0$ (zero on zero weight). The square in $T_0$ gives two independent copies of that offset. For $s=2$ repeat with the two copies of $F_1$ using their two $\nu_1$ as product measure and squaring in $T_1$.

The resulting inequality bounds the $2^s$-th power of the absolute value in (2) by
$O(u^{s2^s})$ times the expectation of the following product.

* The first $s$ offsets have pairs $T_i^0,T_i^1$ for $0\le i<s$. Call this collection the context. The last two offsets and $C$ are still single.
* The factors $B,F_s,F_{s+1}$ occur at all $2^s$ choices of the context bits.
* For each $i<s$ include $\nu_i$ at the $2^{s-1}$ choices of the other context bits. Its own bit has no effect.

The pulled-out masses $\mathbb E\nu_0$ and, if needed, $\mathbb E \nu_1^0\nu_1^1$ are bounded by the residue estimate in §4 for one and two distinct formal labels. In particular two applications cost $u^8$, and one costs $u^2$.

## 3. Separate exceptional contexts before taking a long cycle

For a given slope call the part of $D_\sigma-C$ involving only the context offsets its translation. Call the context bad if two translations at the **same** slope coincide, ignoring the irrelevant bit if that slope is one of the first $s$. This costs $O(R^{-2})$ in probability by solving one nonzero linear equation. We bound its contribution to the squared or fourth-power expression directly.

Outside an additional event of conditional probability $O(R^{-2})$ over the last two offsets, labels of different slopes cannot have equal centers. Indeed the coefficients of the last two offsets distinguish the slopes, so each such equality fixes one last offset given the other. On this additional event use the trivial pointwise bound $L^{A+o(1)}$ after replacing $F$ by $O(u\nu)$, where

$$
 A=2\cdot2^s+s2^{s-1}+(9-s)2^s\alpha .
$$

This costs $L^{A-20+o(1)}=o(1)$ including the bad context probability. Otherwise retain one strongest test per coincident center, paying at most $O(L)$ per lost distinguished test and $O(L^\alpha)$ per lost remaining test. At least one center per slope survives. The distinct-center estimate in §4, using only a pointwise bound $L^{o(1)}$ for the low part, gives total cost

$$
 L^{-10+A-(s+2)-(9-s)\alpha+o(1)}.
$$

The loss before subtracting 10 is at most $2+8\alpha$ for $s=1$ and $8+21\alpha$ for $s=2$, both strictly below 10. Expand the differences in $B$ when making these estimates. Omitting tests only reduces the cost of repeats. These savings absorb any fixed power of $u$.

## 4. The long cycle with several translations per slope

Fix a good context and $C$. Use the last two offsets as opposite sides of a kernel. Each side carries $v=2^s$ translated copies of one prime requirement, because $F_s$ depends on $T_{s+1}$ alone and $F_{s+1}$ on $T_s$ alone among these offsets. Weight each side's probability measure by the product of its $v$ corresponding $\nu$ factors. The kernel consists of the $2^s$ factors $B$ and the $s2^{s-1}$ factors $\nu_i$ with $i<s$ on that edge. Denote its operator by $T$.

As in [the cycle argument](cycles.md#3-averaging-around-a-cycle), bound the inner product by the operator norm times the norms of the endpoint vectors. After averaging, the contribution of good contexts to the expectation in §2 is bounded in absolute value by

$$
 O(u^{2v})\left(\mathbb E[\mathbf1_{\rm good}\operatorname{tr}((TT^*)^{n/2})]\right)^{1/n}. \tag{3}
$$

Indeed each vector divided by the corresponding measure density is $O(u^v)$. The remaining mass factor is the square root of the product of the two side masses and has bounded second moment over good contexts and $C$. Its square averages at most $2v\le8$ normalized tests in the sense of a product with that many factors. On good contexts, the only possible repeats have different slopes, of probability $O(R^{-2})$, which absorbs $L^8$. For distinct centers use the next residue estimate. The same reasoning with at most two tests handles the earlier mass factors.

Expand the trace around an alternating cycle of $n$ independent last-offset variables, keeping the **same** context throughout. Rescale the variables on the two sides to $X=(\sigma_{s+1}-\sigma_s)r_s T_s$ and $Y=(\sigma_s-\sigma_{s+1})r_{s+1} T_{s+1}$. Then each center on an edge is

$$
 \lambda X+(1-\lambda)Y+\text{translation},\qquad
 \lambda=\frac{\sigma-\sigma_s}{\sigma_{s+1}-\sigma_s}.
$$

The endpoints use $\lambda=0,1$. All edge slopes have mutually different parameters away from zero and one. Each has several distinct translations by goodness.

**Residue estimate.** Expand the $2^s n$ differences. For fixed offsets the [block estimate in the cycle argument](cycles.md#3-averaging-around-a-cycle) applies unchanged to each term. Each high test is a shifted condition on $C$ with invertible multiplier outside a fixed finite set. The number of tests per field is bounded in terms of $n$. Keeping all low factors through $z$ exactly, block order $\lfloor u/16\rfloor$ gives ideal norm support at most $S^{1/2+8/u}$ and relative error $O_n(\exp(-c_n u\log u))$ in the independent high-prime product, plus negligible absolute error after powers of $L$. For distinct centers each normalized high product is $1+O_n((\log\log L)^{-1/2})$, uniformly, since the product of all cleared nonzero difference norms is $L^{O_n(1)}$. For repeats keep only the strongest cutoff at each center, paying for discarded tests as in §3.

The common low factor is pointwise $L^{o(1)}$ and bounded on average. For the latter bound drop offset box indicators, goodness restrictions and coincidence exclusions by positivity. Average all independent offsets, **including the context**, and the low residues of $C$ modulo the small modulus from the cycle argument. The offset residue distributions are uniform up to a multiplicative $1+o(1)$ by tiling. Every formal label is $C$ plus a different linear form in these independent offsets. Different slopes have different coefficient pairs on a given edge. Different edges involve different variables with nonzero coefficients at both ends, and distinct bit choices differ in a nonzero coefficient. The vertex labels occur just once per vertex and relevant bit choice. Thus outside finitely many primes each two forms including $C$ are linearly independent in each residue field, since both have coefficient one at $C$. The local survival probability on a field of size $q'$ for $m$ tests is $1-m/q'+O_n((q')^{-2})$ by the first two inclusion-exclusion bounds. Normalization cancels the linear term. This argument also works for the smaller products in the mass estimates.

On offsets with no exact coincidences the constant terms cancel in the expansion of the differences. Their total contribution to the trace expectation is therefore $O_n((\log\log L)^{-1/2}+\exp(-c_n u\log u))$.

**Coincidences.** For a fixed good context each equality is affine in at most four cycle variables. A nonempty system of actual coincidences has positive rank $r$ in the variable coefficients over $\mathbb Q(\delta)$ since equal coefficient vectors with different translations cannot coincide. Each fixed rank-$r$ system costs $O_n(R^{-2r})$ by pivoting. There are only boundedly many systems for fixed $n$.

The [cut argument](cycles.md#4-repeated-centers-and-long-cycles) now uses the weights

$$
 v=2^s,\qquad w=v+s2^{s-1}+(9-s)2^s\alpha.
$$

Indeed quotient the formal vertex coefficient space by the span of the linear parts of the relations. Equality of actual centers implies equality of projected coefficient vectors. Visit the vertices along a path after cutting an edge. Whenever a vertex increases the affine span, its $v$ tests and all incoming marks are new. Their projected coefficients are outside the previous span and distinguish different slopes on that edge. The distinct translations distinguish copies with the same slope. The first vertex supplies its $v$ tests. The $r$ dependent vertices and their incoming marks can therefore cost at most $wr$ powers of $L$. If $n>8r$, cut an edge whose two endpoints avoid the support of a basis of the relations. All its marks are unique by their two surviving coefficients and their translations. Otherwise pay at most $w-v$ more for the cut.

We have $w=3+16\alpha$ or $8+28\alpha$, respectively. Choose $n$ even with $n\ge4$ and $(10-w)n>8(w-v)$, possible in exactly the indicated open ranges. Total loss is strictly less than $10r$ in either case. Hence all coincidence terms are smaller by a power of $L$. Finally $u^{(2v+s2^s)n}(\log\log L)^{-1/2}\to0$. Equations (3) and §2 now prove (2).

## 5. Normalization and the open alignment question

Since $V(w)L_w^{10}\to C_{10}$, we have $M_{d,w}\asymp n_R d_w^{10-d}/L^d\to\infty$ and $M_{d,x}/M_{d,z}\sim(d_x/d_z)^{10-d}$. The [moment upper bound argument](cycles.md#6-transferring-fluctuations) works for these counts. For a fixed moment retain one row per connected component of overlapping centers. With $a$ representatives, the upper sieve has $1+10a$ labels through $w$ and $1+da$ labels beyond. Conditional on a prime step it gives $O(W(\Delta)(d_w^{10-d}/L^d)^a)$, and the exceptional factor has bounded average. Thus every fixed normalized moment is bounded. Equation (2) gives (1) first for $p=1$, then by interpolation for all finite $p$.

For instance, let $D_{J,w}=C_{J,w}/M_{|J|,w}$. For $|J|=2,3$ and the indicated cutoffs,

$$
 \left(D_{J,x}-\prod_{i\in J} D_{\{i\},x}\right)
 -
 \left(D_{J,z}-\prod_{i\in J} D_{\{i\},z}\right)\longrightarrow0
 \quad\text{in mean absolute value}.
$$

Use (1), the [single-position comparison](cycles.md) and Hölder. Thus even the deviation from multiplying separate counts is preserved after normalization. Nothing here forces that deviation to vanish. A further direct squaring for four prime readings would give $v=8$ and $s2^{s-1}=12$ before counting any screened readings, exceeding the rank budget of ten. In fact [the averaged trace grows](trace_limit.md) for every fixed cycle length for four prime readings. This argument stops short of ten-position alignment.

[Arithmetic check](../checks/check_joint.py) · [Output](../checks/check_joint.txt). The code checks distinct formal labels for all 45 pairs and 120 triples on a four-vertex cycle, then checks sample exponents and rank inequalities. See [the four-block argument](blocks.md) for an application preserving relationships within groups of two and three.

## 6. A mixed half with two primes and three composite readings

The [calibrated divisor interval](band_marks.md#1-a-rare-outcome-for-each-screened-position) lets us test the step from two to five requirements in a controlled example. Take $x=\exp(L^\alpha)$, choose $y$ there with $\epsilon=1-\alpha$, and put $p=1-d_y/d_x\sim\theta_x$. We call a reading marked if it has a divisor that is a prime in $(x,y]$. This forces it to be composite. The probability scale $p$ is chosen by construction.

Fix two positions $J$ required to be prime. Fix $b=1,2$ or $3$ other positions $I$ required to be marked. Let $G_{J,I}$ be the number of rows counted by $C_{J,x}$ satisfying those extra requirements. Then

$$
 \frac{\mathbb E_h|G_{J,I}-p^b C_{J,x}|}{p^b M_{2,x}}\to0
 \qquad\text{if}\qquad 0<\alpha<\frac{7-2b}{16-2b}. \tag{4}
$$

In particular $\alpha<1/10$ permits two genuine primes and three marked composites in either sign half, at the scale of rarity of five primes. There is no assertion that the two genuine positions occur at the predicted rate.

For the proof take $s=1$ in §§2–4 and replace $B$ by the box indicator times

$$
 \frac{\mathbf1_{\text{other eight screened through }x}}{d_x^8}
 \left(\frac{\mathbf1_{\text{all of } I\text{ marked}}}{p^b}-1\right).
$$

Take $u=(\log L)^2$ and upper cutoff $Y=\exp(L/u)>y$ for all distinguished weights. Constants from the Cauchy–Schwarz and operator bounds are powers of $u$. The two-stage residue calculation of [the interval comparison](band_marks.md#3-keeping-a-genuine-prime-column) applies with all distinguished labels through $Y$. On distinct centers, first condition on the screens. In each field over $(x,y]$ only a fixed number of distinguished residues is excluded. The probability of marking $l$ selected centers is $p^l+O_n(1/x)$ by inclusion-exclusion. The constant terms cancel and block, lattice, and marking errors beat every power of $L$ even after normalization.

For repeats, a mark overlapping a distinguished label has zero contribution in terms requiring that mark. Otherwise discard duplicate tests as in the interval comparison, costing one exponent per distinguished or marked label, and $\alpha$ per unmarked screen. In §3 the total exponent is now $A=5+2b+2(8-b)\alpha<12$, and the bad-context loss without cross-slope repeats is at most $2+b+(8-b)\alpha<11/2$. The two probability savings there still suffice. On good contexts the incoming weight in §4 becomes $w=3+2b+2(8-b)\alpha<10$. Taking the length with $(10-w)n>8(w-2)$ handles all ranks. The endpoint masses require the same four tests as for two primes alone. This proves (4).

If both sign halves are treated this way with $b=3$, their mixed five-position counts divided by $M_{5,x}$ differ in mean absolute value from $D_{J,z}$ for the respective prime pairs by $o(1)$, using (1) and $p\sim\theta_x$. Thus the conditional **shuffled** empty probability differs in mean absolute value from $\exp(-2C_{10}t^2 D_{J_-,z}D_{J_+,z})$ by $o(1)$, by the argument of [the four-block comparison](blocks.md#1-a-four-block-prediction-survives-a-change-of-screen). The alignment of the original, unshuffled mixed halves remains open.
