# Calibrating the early intervals on the original prime scales

**Analytic proof draft for review.** We can estimate the conditional probe in [the divisor flow](flow.md#3-a-scalar-test-for-the-original-first-radius) on its early intervals, at the full conjectured radius. The error is proportional to the interval width, so the accumulated error stays bounded even as the mesh becomes arbitrarily fine. For the same early survivors we can also test for a prime divisor **all the way up to the square root**. This latter experiment leaves the intervening divisors unrestricted. It does not estimate the probe among rows that survived all those intervening screens.

## 1. Two results

Use the original prime scales and $R(s)=\lfloor L^{k/2}\sqrt{s/(2C_k)}\rfloor$ of [flow §1](flow.md#1-marginal-count-reconstruction), at fixed depth and $0<s\le T$. Write $A_b$ for the rows passing the screen at exponent $b$, $N_b=|A_b|$, and put

$$
 a(b)=(e^{\gamma_E}b)^k,\qquad \Lambda=s/a(b),\qquad
 D(b)=\exp\{-c\,b^{-1}\log\log(1/b)\}
$$

for a sufficiently small constant $c>0$. In this note $b>0$ is sufficiently small depending on depth and $T$. First let $S\to\infty$ at fixed parameters. An error written $O(E)$ below means the limit superior of the absolute error is at most a constant times $E$. The constants are uniform in the displayed parameters after that limit, with $k,T$ fixed.

Independently select each row of $A_b$ with probability $u$, where $0<u\le 2^k a(b)$. Condition on **exactly one** selection and probe one uniformly chosen position in that row. Denote its reading by $n$. This is exactly the conditional probe of flow §3, because each scale and surviving row receives weight proportional to $(1-u)^{N_b-1}$. Write $\Pr_I,\mathbb E_I$ for the resulting experiment. The selection coins never change a reading.

**Early calibration.** We have

$$
 \frac{\mathbb E N_b}{\Lambda}=1+O(D(b)),\qquad
 \frac{\Pr(\text{exactly one selection})}{u\Lambda}
     =e^{-u\Lambda}+O(D(b)).
$$

For $b<d\le 2b$,

$$
 \boxed{\displaystyle
 \Pr_I(\exists\,p\mid n,\ n^b<p\le n^d)
 =(1-b/d)(1+O(D(b))).} \tag{1}
$$

Letters $p$ in divisor tests denote rational primes. With $u=a(d)$ this estimates the actual $q_i$ of flow after multiplication by $k$. For any fixed $0<a_0<b_0$ in the early range, the limit superior of the sum of **absolute** local defects on $[a_0,b_0]$, as the mesh tends to zero after $S\to\infty$, satisfies

$$
 \limsup_{\rm mesh}\limsup_{S\to\infty}
   \sum_{[b,d]}\left|q_i-\left(1-(b/d)^k\right)\right|
 \ll D(b_0). \tag{2}
$$

Indeed $k(1-b/d)-(1-(b/d)^k)=O_k((1-b/d)^2)$, and the summed first-order errors cost at most a constant times $\int_0^{b_0} D(x)\,dx/x\ll D(b_0)$. The constant does not depend on $a_0$.

**Late factors on the early list.** For $0<w\le1/6$ let $M_w(n)$ count distinct prime factors in $(n^{1/2-w},\sqrt n]$. Then

$$
 \boxed{\begin{aligned}
 \mathbb E_I M_w(n)&=\log(1/(1-2w))+O(b),\\
 \Pr_I(M_w(n)>0)&=2w+O(w^2+b),\\
 \Pr_I(\text{any of the selected row's }k\text{ positions has such a factor})
   &=2kw+O(w^2+b).
 \end{aligned}} \tag{3}
$$

In particular the leading terms hold relatively if $w\to0$ with $b=o(w)$ in the successive limits. The factors counted here need not be the *least* prime factors. Their presence certifies a composite. Their absence does not certify a prime.

## 2. Marking one position in a fixed tuple

We use the [weighted distribution and block estimates](../prior/BOUNDED_FACTORS.md#2-what-the-distribution-theorem-supplies), with any fixed distribution exponent $c_0<1$, based on [Pollack, Lemma 2.3](https://www.pollack-math.net/titchmarsh-final.pdf#page=4). Average over all four representatives of a prime scale. The box counts and the uniform-position quantities are invariant under signs and reflection, so this does not change them. Write $y=\exp(bL)$. The row-specific cutoff $n^b$ can be replaced by $y$ in the fixed-order sums below. Indeed the possible discrepancy uses a factor in $[y,144^b y]$. The one-mark argument of [flow §2](flow.md#2-two-marks-from-any-fixed-positive-starting-exponent) costs $o(1)$ over the box, starting the screen at $b/2$. All fixed moments of $N_{b/2}$ are bounded at fixed $b$, so Cauchy–Schwarz also permits any fixed polynomial weight in these counts. The same argument replaces the upper early endpoint $n^d$ by $e^{dL}$ for the designated position. One may simply count every prime factor in $[e^{dL},144^d e^{dL}]$ of that position on rows passing $b/2$. Fixing the split prime ideal and sieving the other necessary small tests uses no least-factor condition there. The late factor endpoints can be adjusted by bounded multiplicative constants using the single-factor sieve in §4 below. Negligible equality events are removed by slicing as in [the rank proof](clock.md). For any fixed exponent the inert tests with prime ideal norm above the early cutoff have vanishing total effect by the lattice estimate of flow §2, starting at $b/2$.

In an ordered $j$-tuple of distinct rows, designate a position in the first row. Let $W$ be the independent unit-step residue probability of early survival. Its sum over tuples tends to $\Lambda^j$ by [the singular-series calculation](../prior/RADIUS.md#5-averaging-the-singular-series-and-the-congruence-limit) and the normalization in [clock §1](clock.md#1-statements). Shared-center tuples have negligible total mass at every fixed $b,j$ even in the true experiment, by the step sieve at a sufficiently small fixed power. It is enough to treat separated tuples.

Before expanding (1), omit inert ideals of norm above $y$ from the early tests. Their rational characteristics exceed $\sqrt y$ and the lattice count just given makes the cost negligible. For (1) order the split prime ideals of norms in $(y,e^{dL}]$ by increasing norm, breaking ties deterministically. Sum over the **first** one dividing the designated element. A term requires that ideal to divide, and earlier ones in this order to miss the designated element, together with all early row tests. At every ideal in the ordered interval the designated test has unit-residue probability $1/(p-1)$ because the start has nonzero norm of polylogarithmic size. Thus the independent marked mass is

$$
 W\left(1-\prod_{y<p\le e^{dL},\ p\ {\rm split}}
          (1-1/(p-1))^2\right)
 =W(1-b/d+o_S(1))
$$

by [Mertens in the split progression](https://people.math.carleton.ca/~williams/papers/pdf/057.pdf#page=4).

Take $v=1/b$, $r=\lfloor v/64\rfloor$, $J=\lfloor v\log\log v/\log v\rfloor$. For $j\le J$ apply the [block bounds](../prior/BOUNDED_FACTORS.md#3-a-uniform-comparison-for-tuples) through $e^{dL}$, using the actual set of forbidden classes at each ideal. Above $y$ at most one class per ideal is excluded. Multiply by the indicator of the required ideal. The support in ideal norm is at most $C_0 S^{2d(4r+5)}<S^{0.9}$ eventually. In each expanded modulus the required ideal is the **last** one in the order above $y$. This ensures the weighted distribution error remains summable after adding all possible first ideals. Assignment multiplicities cost only $(1+kj)^{\omega(\mathfrak d)}$ times logarithmic factors per modulus, exactly as in [thinning §3](thinning.md#3-prime-step-transfer-with-specified-later-tests). Here $\omega$ counts distinct prime ideal divisors. All tuple counts and the fixed choices of position are absorbed by the arbitrary logarithmic saving at each fixed $b$.

The relative error of the block bounds is at most a fixed multiple of

$$
 e^{20B/19}\sum_{i\ge0}\frac{B^{2(r+i)}}{(2(r+i))!},
 \qquad B=2kJ.
$$

This is $\ll D(b)$ by $B/r\ll_k\log\log v/\log v$ and the factorial bound. Thus, up to vanishing errors in the fixed-parameter limit, the marked tuple sum is $\Lambda^j(1-b/d)(1+O(D(b)))$. The unmarked sum is $\Lambda^j(1+O(D(b)))$ by the same proof omitting the later tests. The proportionality to $1-b/d$ follows from the disjoint first-ideal expansion. Subtracting two estimates for avoidance alone would lose it.

## 3. Isolation at the full radius

For a row statistic $F$ equal to one, the average flag over its $k$ positions, or the average late factor count, the relevant numerator before division by the conditioning mass is

$$
 u\,\mathbb E\sum_{Z\in A_b} F(Z)(1-u)^{N_b-1}.
$$

Interpret an empty sum as zero. Expand the power through order $J-2$ in $u$ with absolute remainder at most $\binom{N_b-1}{J-1}u^{J-1}$ by Bonferroni. The term of degree $j-1$ uses exactly the marked ordered $j$-tuple sum divided by $(j-1)!$. Thus after division by $u\Lambda$ the model sum for the first two choices of $F$ is $e^{-u\Lambda}$ times respectively $1$ or $1-b/d$. The block error costs at most $O(D(b)e^{u\Lambda})$ times the corresponding multiplier. The two truncation errors cost $O((u\Lambda)^{J-1}/(J-1)!)$ times that multiplier. For the flagged numerator the remainder uses the marked tuple estimate at order $J$ and for the unmarked denominator it uses the unmarked estimate at that order. After division by $u\Lambda$ the denominator is bounded below by $e^{-2^kT}/2$ for sufficiently small $b$. These bounds suffice because $u\Lambda\le2^kT$ and the factorial tail is $\ll D(b)$ for small enough $c$. This proves (1) and the two normalizations. The raw survivor mean $\Lambda$ itself may be much larger than $J$. The same expansion starting at degree zero gives $\Pr(\text{no selected row})=e^{-u\Lambda}+O(D(b))$. In particular the empty probability after thinning at $u=a(b)$ already equals $e^{-s}+O(D(b))$ in the stated limit.

For the late-factor mean, first take an arbitrary fixed interval of exponents $(f,g]\subset[1/3,1/2)$, with $v=(1/2-g)/b$ sufficiently large depending only on $k,T$. Impose divisibility by each chosen split ideal in that interval separately together with the early tests. There are no intermediate exclusions. The independent multiplier is the sum of $2/(p-1)$ over the split primes in the interval, tending to $\log(g/f)$.

With $r,J$ defined from this new $v$ as in §2, the support is at most $C_0 S^{2g+2b(4r+4)}<S^{1-bv}$ eventually. The required ideal is again unique above $y$. The block and isolation estimates now give a conditional mean

$$
 \log(g/f)\left(1+O\left(\exp(-c v\log\log v)\right)\right).
$$

In the denominator one may still use the stronger unmarked estimate from §2, since $v\le1/b$. Counting ideal divisors instead of distinct primes costs a negligible amount because repeated rational prime factors here force membership in an ideal of norm $p^2$ at $p>S^{2/3}$, as in [the repeated-factor bound](../prior/BOUNDED_FACTORS.md#4-keeping-the-number-of-factors-bounded).

For a large fixed $v_0$, divide the window of (3) by distances from $1/2$ in the ranges $[v_j b,2v_j b)$ with $v_j=2^j v_0$, $j\ge0$, clipping at $w$. Use half-open exponent intervals $(f,g]$ as above. Each contributes at most $O(v_j b\exp(-c v_j\log\log v_j))$ in absolute error. Their sum is $O(b)$ since the series converges. The omitted terminal strip has width at most $v_0 b$. Section 4 bounds its mean by $O(b)$ and controls the double flags needed for probabilities.

## 4. A uniform sieve near the square root

Here and below the constants in the limiting bounds must remain bounded as $b\downarrow0$. Use the elementary [sieve square](../prior/RADIUS.md#4-step-counts-for-a-fixed-tuple) with support $d_0=\lfloor S^{1/200}\rfloor$. On the regular split primes $\ell$ outside the fixed row's exceptional product $\Delta$, impose all necessary tests through $S^{2b}$, and only the indicated prime tests above it. A survival fraction $(1-j/\ell)^2$ in the first range and $(1-i/\ell)^2$ in the second gives denominator

$$
 G\gg_k L^i (bL)^{j-i}/W_*(\Delta)
$$

for fixed $1\le i\le j\le k+2$. Here $W_*$ denotes the exceptional product weight, distinct from the earlier residue probability. Indeed retain primes through $d_0^{1/(8(k+2))}$ in the lower bound for $G$ from the cited proof. Explicitly take $2b<1/[1600(k+2)]$. Then the retained range eventually exceeds $S^{2b}$. The identical log-product argument keeps at least half the weight, and split-prime Mertens gives the two powers. The same conclusion holds for local survival fractions agreeing with these through $O_k(\ell^{-2})$ and exclusion probabilities at most $2(k+2)/\ell$. Throughout the section divide the lattice counts by $\asymp S^2/L$ scales, sum $W_*$ over $O_{k,T}(sL^k)$ rows by [RADIUS §3](../prior/RADIUS.md#3-uniform-bounds-on-exceptional-prime-factors), and note that inserting the isolation weight costs at most $O_{k,T}(1/\Lambda)$ by §3.

**One position and one factor.** For a factor interval of width $h$ in $[1/3,1/2]$, write the element $E=\pi x$ with $N(\pi)=p$ split. Count $x$ in a box of length $O(S/\sqrt p)$, retaining the step prime and $k$ rough readings. The affine substitutions are invertible in both split coordinates off the exceptions. Thus $j=k+1,i=1$, with zero among the excluded roots at the small primes. The count per $\pi$ is

$$
 \ll_k \frac{S^2W_*(\Delta)}{p L(bL)^k}.
$$

Indeed the box scale is $\gg\sqrt S$, making the $O((S/\sqrt p)d_0^4)$ sieve boundary negligible. The sum of $1/p$ is $O(h+1/L)$ by dyadic blocks. The bound before inserting isolation holds unconditionally, so the endpoint adjustments in §2 use no conditioning estimate. Hence the selected-row mean is $O_{k,T}(h)$ in the limit. In the first line of (3) this also allows the sharper error $O(\min\{b,w\})$, since the main term is itself $O(w)$. This covers the missing strip of width at most $v_0 b$ and proves the first line of (3). It also justifies negligible endpoint adjustments of width $O(1/L)$ in a single row. For fixed tuple sums use the bounded moments of $N_b$ and Cauchy–Schwarz, since a reading has only boundedly many prime factors of exponent at least $1/3-o(1)$.

**Two distinct factors in one position.** Write $E=\pi x y$ with $N(\pi)=p$, $N(x)=p'$ distinct primes in the window of (3). The cofactor $y$ has

$$
 1<N(y)\le (144 S^2)^{2w}
$$

since the product of two distinct factors both at most $\sqrt n$ is strictly below $n$. All its rational prime factors exceed $S^{2b}$. If $2w\le b$, the original inequalities already preclude the pair. Otherwise

$$
 \limsup_{S\to\infty}\sum_y\frac1{N(y)}\ll w/b.
$$

To see this, sum over ideals supported on primes of rational characteristic in $(S^{2b},(144S^2)^{2w}]$, with a factor six for units. The split-prime Euler product is $O(w/b)$ by Mertens, and inert factors are bounded.

Fix $\pi,y$. In the $x$ plane the box scale $U=S/\sqrt{p N(y)}$ is $\gg S^{1/3}$ whenever feasible, by the lower bound on $p'$. Sieve $x$ and the step for primality together with $k-1$ other early readings. Here $j=k+1,i=2$. In each split coordinate zero is excluded by $x$ and the remaining roots are the step and the other readings. Above $S^{2b}$ omit primes dividing $N(y)$, which costs a factor $1+o_S(1)$ at fixed $b$ since they are all large and bounded in number at that $b$. Thus the count is

$$
 \ll_k \frac{S^2W_*(\Delta)}{p N(y)L^2(bL)^{k-1}}.
$$

The first prime contributes $O(w+1/L)$ in reciprocal sum. After normalization the remaining factor $b$ cancels the $1/b$ from the cofactor sum. The expected ordered pair count at a selected position is therefore $O_{k,T}(w^2)$ in the limit. This proves the second line of (3) by the first two Bonferroni inequalities.

**Two different positions.** Apply [two marks §§2–4](two-marks.md#2-fix-one-divisor-and-change-variables) within one row, with the smaller of the two specified factors first. The congruence and completion argument requires only their sizes and the distinction of centers. They need not be the least factors. In the notation there, $E_1=\pi u_1$ and $E_2=xy$ with $x$ prime and $u_1,y$ rough. Use full dyadic boxes, since the width is fixed in the large-shell limit. The local survival fraction through $S^{2b}$ is $[(1-1/\ell)(1-(k+1)/\ell)]^2$ as in that proof. Above $S^{2b}$ require only $x$ and the step to be units. At a nonzero $x$ this excludes one $y$ per field coordinate, giving $(1-1/\ell)^4$. Thus $j=k+2,i=2$ in the denominator bound. The completion error remains absorbable since $d_0^{10}p^{-1/4}\ll S^{1/20-1/6}$. The resulting count per $\pi$ and dyadic block is

$$
 \ll_k\frac{S^2W_*(\Delta)}{p L^2(bL)^k}.
$$

The reciprocal prime sum $O(w+1/L)$ and $O(1+w L)$ blocks give $O_{k,T}(w^2)$ after normalization in the limit. Inert divisors and squares throughout §4 are negligible by the repeated-factor argument. Summing the single and double bounds over the fixed positions gives the last line of (3).

The estimates calibrate the early part of the original flow and an additional frequency of genuine divisibility on the same early list. The step from that list to one conditioned on survival almost to the square root remains open.

The [finite checker](../checks/check_early.py) verifies the first-ideal expansion, the weighted inclusion-exclusion bound and the two split-field counts. [Output](../checks/check_early.txt). These are algebraic checks, without a test of the asymptotic estimates.
