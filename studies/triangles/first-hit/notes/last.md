# Changing one reading at a time

**Analytic proof draft for review.** A single independent vector supplies genuine replacement readings for arbitrary lists picked **after inspecting the whole original search**. For example, keep nine actual primes and change just the tenth reading on each eligible row. Conditional on the scale, the new successes then have an explicit law in total variation. The intensity still depends on how many nine-prime rows the original search provides. Section 5 gives a separate sufficient test for the unchanged law using an upper pair estimate and a one-sided comparison at one marked site, with no changes at any other site.

## 1. Setup and a conditional estimate

Use the [original scales and readings](../README.md#definition-and-conjecture) at any fixed depth with $k=4q+2$. Set $L=\log S^2$, $D=L^{k/2}$, $R(s)=\lfloor D\sqrt{s/(2C_k)}\rfloor$. Fix $T>0$ and work on $B_{R(T)}$. Use $H=c+d\delta$ in the positive quadrant, $\delta=\sqrt{-3}$, $h=N(H)$ and the constants $t_p,c_K$ of [bands §2](bands.md#2-which-tuples-need-the-prime-pattern-theorem).

Write $\delta=\sqrt{-3}$, $N(x+y\delta)=x^2+3y^2$ and $B_R=\{Z=a+b\delta:0<a\le R,\ |b|\le R\}$ with integer coordinates. Choose a small fixed $c_0>0$ and set

$$
 z=c_0\log L,\qquad B=\prod_{p\le z}p\le L^{1/8},\qquad
 \theta=\frac{\prod_{p\le z}t_p}{c_K L}\asymp\frac{\log z}{L}.
$$

For each display site $Z$ choose a different rational prime $d_Z$ in $[L^{k+4},2L^{k+4}]$, independently of $H$. There are enough by the prime number theorem. Draw one independent lattice vector $P=x+y\delta$ uniformly on $V/2<x\le V$, $|y|\le V$, where $V=S/L^{k+7}$. At each position $(m,r)$ the two choices of element are

$$
 E=mZ+r\delta H,\qquad E'=E+mBd_Z P.
$$

The replacement is the corresponding reading at $Z+Bd_ZP$. These sites are distinct, outside the short search and inside $B_{S/L}$ for large $S$. All original and replacement readings exceed $h$ and have size comparable to $S^2$. The two choices agree modulo every prime through $z$. Call a position eligible when its norm avoids these primes. Eligibility of a whole row means eligibility at all its positions.

**Uniform conditional estimate.** For each fixed $j$ there are sets of prime scales of probability $1-o(1)$ on which, simultaneously for **every** list of $j$ distinct eligible positions (even from the same row),

$$
 \Pr_P(\text{all }j\text{ replacement norms are prime}\mid H)
 =(1+o(1))\theta^j. \tag{1}
$$

The errors are uniform on those sets. All the original tests, including the genuine hit labels, are functions of $H$. Thus positions in (1) may be selected with this information. We allow repeated use of a reading only as the same position, counted once. Within any row of original and replacement readings the distinctness test can be included at negligible total cost as proved below.

## 2. Replacing primes by local tests with the scale held fixed

For a fixed list the linear parts of $H$ and the $j$ elements $E'$ have pairwise joint rank four over the rationals. Indeed the slopes $(m/r)d_Z$ are distinct, by the size and primality of the $d_Z$ and distinctness of $m/r$ within a row. The coefficients are all polynomial in $L$.

For the integral basis of $\mathcal O=\mathbb Z[(1+\delta)/2]$, let

$$
 U(X)=c_K^{-1}\prod_{p<Q}\left(t_p\mathbf1_{p\nmid N(X)}\right)
$$

be Kai's Cramér model. Use a common target cube of radius $S L^{O(1)}$ as in [the weighted comparison](squeeze.md#2-a-comparison-that-permits-arbitrary-vector-weights), with $Q$ from that cube. For all but a proportion $O_A(L^{-A})$ of the prime scales, simultaneously on every list of length $j$,

$$
 \mathbb E_P\prod_{\ell=1}^j\Lambda_K(E'_\ell)
 =
 \mathbb E_P\prod_{\ell=1}^j U(E'_\ell)+O_A(L^{-A}). \tag{2}
$$

Here and below constants may depend on fixed parameters. To prove (2), multiply the discrepancy by its sign as a function of $H$, restricted to the eligible prime steps in the shell, and extend that function by zero to the input cube. Use it as the bounded weight on the additional projection $H$. Telescope the reading factors by [Kai, Corollary 9.2](https://arxiv.org/pdf/2306.16983v5#page=37) and [Theorem D.3](https://arxiv.org/pdf/2306.16983v5#page=76). The cube error is smaller than every fixed inverse power of $L$, as the linear complexity is fixed, all coefficients are polynomial in $L$ and the prime and model weights are $O(L)$. The vector rectangle is convex. Give each function a bounded normalization on the common target cube and extend by zero outside it. In Theorem D.3 take the auxiliary $Y$ to be a sufficiently large fixed power of $L$ for the desired saving and $M=\sqrt Y$, then use Corollary 9.2 with a still larger logarithmic saving. The projection weight needs no uniformity estimate. Normalization to the shell of prime steps and to the rectangle costs only powers of $L$. Taking the larger error exponent first, Markov and the polynomial number of lists give (2). This use of arbitrary weights is important because an average over scales without the sign would not establish (2).

Uniformly at fixed $H$, prime-power exceptions for a given $E'$ occur for $O(S\log S)$ vectors by injectivity and the count of prime-power elements of norm $O(S^2)$ in this quadratic field. Their fraction is negligible to every logarithmic order. At the remaining prime elements the weights are $L+O(1)$.

For the fixed step in (2), let $b_p$ be the fraction of vector residues in $\mathbb Z[\delta]/p\mathbb Z[\delta]$ giving unit readings at all $j$ positions. Then

$$
 \mathbb E_P\prod_\ell U(E'_\ell)
 =c_K^{-j}\prod_{p<Q} t_p^j b_p+O_A(L^{-A}). \tag{3}
$$

If any listed position fails eligibility both sides vanish up to the error. Also discard steps with $d_Z\mid N(E)$ at any position. This costs $O(L^k L/L^{k+4})=o(1)$ by counting all lattice steps with a forbidden residue, then restricting to primes. For the remaining steps each prime $p>z$ excludes only $O_j(1/p)$ of vector residues, including at the $d_Z$ where the corresponding test is constant. Thus the inclusion-exclusion proof of [squeeze §3](squeeze.md#3-model-calculation-at-fixed-vectors) applies in the vector rectangle with period factor one and no signed terms. Explicitly, stopping just before $r_*=\lceil L^{1/5}\rceil$ intersections costs at most

$$
 L^{O(1)}\left((r_*+1)Q^{2r_*}/V+
 (C_j\log L)^{r_*}/r_*!\right).
$$

Indeed complete vector residues factor across primes, and the number of terms and their individual periods are each at most $(r_*+1)Q^{r_*}$ and $Q^{r_*}$ respectively. The order-$r_*$ intersections bound the remainder on both sides. The error is negligible since $\log Q\le(\log(S L^{O(1)}))^{1/3}$.

## 3. Uniformity of the local product

For eligible positions $b_p=1$ through $z$. At $p>z$ the normalized factor $t_p^j b_p$ is $1+O_j(p^{-2})$ except possibly at the $d_Z$ and at prime divisors of

$$
 N(F),\qquad F=m_2d_{Z_2}E_1-m_1d_{Z_1}E_2
$$

for a pair of distinct positions. This follows by counting distinct forbidden roots in each split field coordinate. Inert exclusions already have probability $O_j(p^{-2})$. At exceptions the factor is $1+O_j(1/p)$.

Write $F=a\delta H+b$ with $0\ne a\in\mathbb Z$, $b\in\mathbb Z[\delta]$, $|a|,|b|\le L^{O(1)}$. This includes pairs within a row, where $b=0$. Uniformly $0<N(F)\le S^{O(1)}$ for large $S$. The primes $p>z$ dividing $a$ cost $O(\log L/(z\log z))=o(1)$ in reciprocal sum. The primes $p>L^2$ dividing $N(F)$ cost $O(1/L)$. We claim

$$
 \max_{\rm pairs}\sum_{\substack{z<p\le L^2,\ p\nmid a\\p\mid N(F)}}1/p=o(1)
 \quad\text{in probability over }h. \tag{4}
$$

First sample $H$ uniformly on the whole lattice square $[-2S,2S]^2$. For $r=\lceil C\log L\rceil$, every squarefree product $e$ of at most $r$ of these primes satisfies $e\le (L^2)^r=o(S)$. By complete residues and tiling, the probability $e\mid N(F)$ is at most $O(1)2^{\omega(e)}/e$. In fact the affine coefficient is invertible and the fraction of zero norms at each prime is at most $2/p$. Expand the $r$th power of the sum in (4) for a fixed pair. Its mean is therefore at most a constant times the corresponding moment for $\sum I_p/p$ with independent Bernoulli variables of means $2/p$. At $\xi=2r/\epsilon$ for fixed $\epsilon>0$ the exponential moment of this latter sum is bounded by

$$
 \exp\left(\sum_{p>z}(2/p)(e^{\xi/p}-1)\right)
 \le \exp(O_{C,\epsilon,c_0}(\xi/z))=O_{C,\epsilon,c_0}(1).
$$

Thus the probability the given sum exceeds $\epsilon$ is $O_{C,\epsilon,c_0}(r!/(2r)^r)=O_{C,\epsilon,c_0}(2^{-r})$. Restricting to the eligible prime steps costs $O(L)$, and there are $O(L^{2k})$ pairs. Choosing $C$ large proves (4). This controls the reciprocal tail even after selecting the pair using the original labels.

It follows that the part of (3) above $z$ is $1+o(1)$ uniformly on sets of probability $1-o(1)$. Combining (2) and (3) proves (1). Original equalities within a row occur on $O(S)$ step points per pair by polynomial slicing. An equality involving a replacement at fixed $H$ cuts out $O(V)$ vectors per pair, since the polynomial in $P$ is nonzero by the distinct slopes or by its quadratic coefficient. Union over the short box still costs less than every fixed negative power of $L$.

## 4. A conditional Poisson approximation with nine genuine readings retained

For any subset of rows, choose which positions will be replaced, at least one per row, using $H$ but no knowledge of $P$. Keep only rows for which the retained positions are genuine primes and all remaining positions are eligible. Denote by $d(v)$ the number to replace in row $v$ and $\lambda_H=\sum_v\theta^{d(v)}$. For every fixed $M$, uniformly over **all** such choices with $\lambda_H\le M$, the conditional law over $P$ of the entire set of successful rows differs in total variation by $o(1)$ from independent Bernoulli trials of probabilities $\theta^{d(v)}$, in probability over $H$.

Indeed, for any fixed number $j$ of distinct rows their joint success probabilities differ by a uniform relative $o(1)$ by (1) through order $kj$. Consequently the sum of absolute differences over unordered $j$-subsets is $o(1)M^j/j!$. To pass to exact sets of size $m$, fix $J>m$ and use inclusion-exclusion on supersets through size $J-1$. Summed over the possible exact $m$-sets the error is bounded by $\binom{J}{m}$ times the sum of the size-$J$ inclusion probabilities in each law. In the limit these are bounded by $M^J/J!$. The lower-order discrepancies vanish for fixed $J$. Send $J$ to infinity and use Markov for the tail of $m$ from their bounded first moments. The count therefore has conditional Poisson law of mean $\lambda_H$ up to $o(1)$, since $\sum_v\theta^{2d(v)}\le M\theta$. Even without a bound on $\lambda_H$ the empty probability differs from $\exp(-\lambda_H)$ by $o(1)$ uniformly. For larger lists take a subset of mass between $M-\theta$ and $M$, then send $M$ to infinity.

In particular let $A_s(H)$ count the eligible rows through $R(s)$ whose first $k-1$ original readings are prime, in any fixed ordering of the positions. Change **only the last reading**, and write $X'(s)$ for the new hit count. Then

$$
 \mathbb E_h d_{\rm TV}\left(\mathcal L_P(X'(s)\mid H),
                         \operatorname{Pois}(\theta A_s(H))\right)=o(1). \tag{5}
$$

The required tightness follows from $\mathbb E_h A_T\ll_{q,T}L/\log z$. Here are details. For a fixed site, sieve the step and all $k$ readings through $z$ by complete residues. The number of admissible classes modulo $B$ is at most
$O_q(B^2(\log z)^{-(k+1)}W(\Delta))$
using the split-prime factors of [the step bound](../prior/RADIUS.md#4-step-counts-for-a-fixed-tuple), with the usual product of exceptional factors $W$ on center differences including zero. Inside each class write $H=H_0+BH'$. Above $z$ apply the same upper-bound sieve through $(S/B)^{1/10}$ to the step and the $k-1$ retained readings. Outside the exceptional primes these forbid exactly $k$ roots per split coordinate. The count per class is at most
$O_q((S/B)^2(\log z/L)^k W(\Delta))$.
Equivalently the usual sieve denominator loses at most $O_q((\log z)^k)$ on omitting the small primes, by separating those prime factors in its squarefree sum. Divide by $\asymp S^2/L$ eligible scales, and sum over $O_{q,T}(L^k)$ sites using the bounded mean square of $W$ from [RADIUS §3](../prior/RADIUS.md#3-uniform-bounds-on-exceptional-prime-factors). This proves the claimed tightness, hence (5) by truncation.

For $k=10$ the rate in (5) requires information on nine-prime rows. It need not be deterministic by anything proved here. The result also implies a conditional distribution statement for the rank of the first successful replacement among those rows. Through rank $m$, its survival probability is $\exp(-\theta\min(m,A_T))+o(1)$ uniformly, in probability over scales, using the original order.

## 5. A one-sided test at a marked site for the original law

Fix $s>0$. Let $X$ be the original genuine count through $R(s)$ and use all eligible rows there. Write $I_{v,j}$ for the indicator of a successful row using the first $j$ original readings and the remaining $k-j$ replacement readings, including the distinctness tests. Thus $I_{v,k}$ is the original indicator. Let $Y_v=X-I_{v,k}$ always count the **unchanged** hits at all other sites. The two experiments in the following difference change just one reading at the marked site.

For each fixed integer $r\ge0$, put

$$
 D_r=\mathbb E_{h,P,J}\sum_{v\ \mathrm{eligible}}
    \left(I_{v,J}-I_{v,J-1}\right)\mathbf1_{Y_v\ge r}
$$

where $J$ is independent uniform on $1,\ldots,k$. A random ordering of the positions, shared by the two experiments, is also allowed.

**Sufficient conditions.** The following one-sided inputs at a single $s$ imply $X\Rightarrow\operatorname{Pois}(s)$.

* $\limsup \mathbb E X(X-1)\le s^2$.
* $\liminf D_r\ge0$ for each fixed $r\ge0$.

Consequently these inputs for every $s$ imply the conjectured first-hit law. There is no assumption of a triple asymptotic, of agreement of any void probability, or of a sign for each separate position. The signs concern the total advantage of retaining one additional original reading at a random stage. The $r=0$ sign contains the open mean lower bound. The signs for large $r$ still test high-order dependence.

For the proof, let $A_0^*$ denote the number of eligible rows in the box with no primality required. Uniformly in $H$,

$$
 \theta^k A_0^*=s+o(1).
$$

Indeed complete residues of $Z$ modulo $B$ give the fraction $\prod_{p\le z}v_p$ by division by the unit step. The boundary error in the count is $O_T(DB+B^2)$ and the Euler product for $C_k$ gives the assertion. The contribution from $I_{v,0}$ in the telescoped sum is therefore

$$
 \mathbb E_h\sum_{v\ \mathrm{eligible}}
       \Pr_P(I_{v,0}=1\mid H)\mathbf1_{Y_v\ge r}
 =s\Pr(X\ge r)+o(1).
$$

To justify averaging over exceptional steps here, one does not need any rate in (4). The conditional complete-product factor above $z$ is bounded by a fixed constant for a **single row** directly. In that case every $F$ is a fixed integer multiple of $d_Z\delta H$, so above $z$ the only possible exceptions are $d_Z$ and $h$, with $h>Q$. At $d_Z$ failure of any position can only lower the product. More explicitly if such a test fails the conditional probability is zero. Otherwise (3) applies to that row. The exceptional steps in (2) can cost arbitrarily small inverse powers of $L$. This proves uniform integrability. Replacing $Y_v$ by $X$ in this sum costs at most $O(\theta^k\mathbb E X)+o(1)=o(1)$ by the original upper sieve.

Telescoping now gives the useful simplification

$$
 kD_r=\mathbb E[X\mathbf1_{X\ge r+1}]-s\Pr(X\ge r)+o(1). \tag{6}
$$

In particular one can compute the limiting diagnostic without actually simulating vectors. For $r=0$ it gives $\liminf\mathbb E X\ge s$. Take any subsequential distributional limit $N$. Tightness and uniform integrability of $X$ follow from the pair bound. Fatou gives $\mathbb E N(N-1)\le s^2$. By (6) the differences
$\mathbb E[N\mathbf1_{N\ge r+1}]-s\Pr(N\ge r)$
are all nonnegative. Summing over $r\ge1$ gives

$$
 s^2\ge\mathbb E N(N-1)\ge s\mathbb E N\ge s^2.
$$

Thus all differences vanish, including the one at zero. Subtract adjacent equalities to obtain $(r+1)\Pr(N=r+1)=s\Pr(N=r)$ for every $r\ge0$. This proves the claim. Monotonicity and a finite mesh give uniformity of the first tail on compact intervals when the hypotheses hold at every $s$.

The unconditional result (5) and the one-sided test serve different purposes. The test would still work with a synthetic coin at the marked site if calibrated exactly, and (6) explains the dependence it requires. Equations (1) and (5) instead establish a genuine arithmetic comparison on any selected list, using the same vector for every replacement. They do not establish any of the open signs.

## 6. An alternative keeping every other reading unchanged

One can trade extra information on the partial count for a comparison of the original search with a search differing at **just one reading overall**. Keep the pair upper bound of §5 and suppose that for every $\epsilon>0$

$$
 \Pr_h(\theta A_s<s-\epsilon)\longrightarrow0. \tag{7}
$$

This lower estimate concerns $k-1$ genuine readings plus the very small cutoff at the remaining one. No upper asymptotic for $A_s$ is required. Suppose also for each fixed $r\ge0$ that

$$
 \liminf\mathbb E_{h,P}
 \sum_{v\in A_s}\mathbf1_{Y_v\ge r}(I_{v,k}-I_{v,k-1})\ge0, \tag{8}
$$

where $v\in A_s$ denotes the rows counted by $A_s$. Then $X\Rightarrow\operatorname{Pois}(s)$.

In fact the replacement half of (8) is at least $s\Pr(X\ge r)-o(1)$ in the sense of a nonnegative limiting lower difference. Use (1) at order one on the good scales, ignoring all others by nonnegativity. When $X\ge r$ at least $A_s-X$ of the rows in question have $Y_v\ge r$. By (7), $\theta(A_s-X)\ge s-\epsilon$ with probability tending to one, using also tightness of $X$. Take expectations and let $\epsilon$ decrease to zero. The original half of (8) is exactly $\mathbb E[X\mathbf1_{X\ge r+1}]$. The argument after (6) finishes the proof.

Both (7) and (8) are open. This version tests the original $k$th reading against a genuine replacement while every other original test stays fixed. In particular it never requires two displaced readings in a row.

## 7. Finite calculations

The [finite checker](../checks/check_last.py) tests the preserved congruences, generic split and inert pair counts, telescoping a single position at a time, and the two distributional identities. [Recorded output](../checks/check_last.txt). The finite tests do not establish the analytic hypotheses or the limiting estimates.
