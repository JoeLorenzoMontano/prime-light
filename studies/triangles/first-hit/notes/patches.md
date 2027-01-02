# Where every reading is composite

**Analytic proof draft for review.** Even a square with no prime in any individual position would be consistent with the proposed waiting law. This note studies such squares directly on the integer grid. The probability space has just one source of randomness, the prime scale. There is no random shift, grid multiplier or permutation.

## 1. Two different radii

Use the [original readings](../README.md#definition-and-conjecture) at a fixed depth $q\ge0$, in particular $q=2$ for ten readings. Write $L=\log S^2$, $H=c+d\sqrt{-3}$ with $c,d>0$, $h=N(H)$ uniformly chosen over primes $1\bmod6$ in $(S^2,4S^2]$. Fix $u>0$ and put $w=\lfloor u\sqrt L\rfloor$. Call a square **blank** if for every start in it, every individual reading is composite. We impose no pairwise distinctness condition in this definition.

* **At the origin.** The probability that the entire square $|a|,|b|\le w$ is blank has strictly positive limit inferior.
* **Farther out.** Let the integer radius $R$ satisfy $R/\sqrt L\to\infty$ and $R\le L^B$ for fixed $B$. Pack the region $a>0$, $R/5<\max(a,|b|)\le R$ with the disjoint squares of side $2w+1$ specified below. For some $\eta=\eta(u,q)>0$, the probability that **at least a fraction $\eta$ of those squares are blank** tends to one.

In particular we may use $R=\lfloor tL^5\rfloor$ for any fixed $t>0$ and $q=2$. The patch radius is still $u\sqrt L$. These arguments give no useful numerical size for $\eta$, no prime hit elsewhere and no waiting law at radius $tL^5$. Letting $u$ grow with $S$ in either assertion is not justified.

## 2. List individual readings once

Write $\delta=\sqrt{-3}$, $Z=a+b\delta$ and $\|Z\|=\max(|a|,|b|)$. For all the boxes here, the readings are uniformly $(3r^2+o(1))h$ at position $(m,r)$. Discard $a+b$ odd and $3\mid a$. The corresponding norms have divisor 2 or 3 respectively, so these discarded readings are composite for large $S$. For every other start, label an individual reading by its center $X=mZ/r$. The element is $r(X+\delta H)$. All centers are nonzero. Clearing denominators by 3 gives integral differences of size $L^{O(1)}$.

**Outer region.** Let $\ell=2w+1$. Use consecutive intervals of length $\ell$ starting at 1 horizontally and intervals $[j\ell-w,j\ell+w]$ vertically for $j\in\mathbb Z$. Take only complete tiles inside the specified region. The boundary costs $O(R\ell)$ points. There are $M\sim(48/25)R^2/\ell^2\to\infty$ tiles covering asymptotically 96% of the original half-square. This percentage describes the tiling alone. In each tile take all surviving starts and all signed positions, with a separate label for each reading. The centers are distinct even across tiles.

* The signs of the real parts separate the signs of $r$.
* An equality between a center with $|r|=1$ and one with $|r|=3$ forces the latter start's real coordinate to be divisible by 3.
* At fixed $r$, two different multipliers have ratio at least 5, whereas the radii vary by a factor strictly less than 5. Equal multipliers require the same start.

**Origin.** Use the full symmetric square. Negating $Z$ absorbs the sign of $r$ up to negation of the reading element, so it suffices to use $r>0$. For $r=1$ the first multiplier is 1. For $r=3$ the first is 5, and this family is absent at depth zero. In each family take the whole square at the first multiplier. At each later multiplier keep only $w/5<\|Z\|\le w$. A dropped label at $m$ gives exactly the same element at $m/5$ and $5Z$, which passes the same two filters. Iteration terminates. The retained ranges of $m\|Z\|$ are disjoint within each family, and the test at 3 separates the two families. Thus this shorter list has no repeated center and detects exactly the same blank event.

## 3. Average over the labels

Use the [divisor moment calculation](holes.md#3-analytic-calculation-of-the-divisor-moments) for **one coordinate per label**. Write $\rho=\pi/(3\sqrt3)$ and use the following normalizations.

$$
\begin{aligned}
 D&=\frac{8u^2}{3\rho},\\
 \lambda_{\rm tile}&=D\left(2+4q\frac{25}{24}\right),\\
 \lambda_{\rm origin}&=D\begin{cases}1&q=0,\\2q+25/24&q\ge1.\end{cases}
\end{aligned}
$$

For a fixed number $d$ of ordered distinct labels in any one list, we claim
$L^{-d}\sum\mathfrak S\to\lambda^d$ with the specified normalization. Here $\mathfrak S$ is the product defined in §3 of the linked calculation, for the $d$ individual centers. For two different tiles with $d_1,d_2$ prescribed labels respectively, the analogous joint limit is $\lambda_{\rm tile}^{d_1+d_2}$. All errors are uniform in tile locations and tile pairs, including adjacent tiles.

To see this, prescribe the position of each label first. Truncate the product by rational primes at $z=c_0\log L$ with $c_0>0$ small enough that $P=\prod_{p\le z}p\le L^{1/8}$ for large $L$, by the Chebyshev bound. Include zero with the distinct centers when forming the product $\Delta$ of norms of all pairwise differences cleared by 3. Then $1\le\Delta\le L^{O(1)}$. For $p>z$ the combined factor over $p$ is $1+O(p^{-2})$ unless $p\mid\Delta$, when it is $1+O(1/p)$. Uniformly,

$$
 \sum_{\substack{p>z\\p\mid\Delta}}\frac1p
 \le\frac{\log\Delta}{z\log z}=o(1).
$$

Thus the tail changes the nonnegative truncated product by a relative $1+o(1)$, applied **after averaging** using the bounded truncated mean below. Zero truncated products remain zero.

The product through $z$ is bounded by $(1+\log L)^{O(1)}$ by the elementary product bound for primes, even when evaluated with replacement using $d$ formal slots. Dropping repeated labels costs $O(1/L)$ of tuples before weighting. Each coordinate pair in a square is uniform modulo $P$ to total variation $O(P/\sqrt L)$ by counting rows and columns. Subtraction gives the same bound in the fixed-ratio square annulus. These errors still tend to zero after weighting. We may therefore use independent uniform coordinate pairs for the different slots at the truncated primes, enforcing the two small-prime filters by indicators.

At 2 and 3 these indicators have combined mean $1/3$ per label. The omitted ideal factors contribute $(1-1/4)^{-1}(1-1/3)^{-1}=2$ per label. Away from 6, condition on any unit step residue. For $p\nmid m$ a uniform $Z$ gives a uniform element $mZ+r\delta H$ modulo $p\mathcal O$ because the suborder has index 2. The two residues over a split prime are independent. Each avoidance probability cancels its corresponding normalizing factor. For $5\mid m$, the reading is automatically a unit at the inert prime 5, leaving a factor $25/24$. The conditional averages are independent of the unit step, so they multiply for all prescribed labels even across tiles.

A full position has area asymptotic to $4u^2L$, supplying $D$ after the factors $2/(3\rho)$. A restricted position at the origin gets $24/25$ of this area, cancelling its $25/24$. Summing over positions proves both normalizations and the joint limit. No randomness of the true prime labels was assumed.

## 4. From one tile to many

Average over the four representatives of each prime step as in [the single-reading argument](holes.md#2-the-two-experiments-and-the-weights). Negation of the step permutes positions. Conjugation reflects the vertical coordinate and permutes positions, preserving the origin square and the collection of tiles. Thus the reported events have the desired probabilities also for $c,d>0$.

Apply that argument with $k=1$, $\tau=1/32$ and the appropriate $\lambda$ above. Fix the functions once and for all using [its cancellation calculation](holes.md#5-making-empty-squares-for-one-reading). The pointwise inequality (2) there gives $U_i^2V_i\le W_i$ for each list $i$, where $V_i$ counts **individual** prime readings. We will use

$$
 \mathbb E U_i^2\to b_2>0,\qquad
 \mathbb E W_i\to b_*<b_2/2,\qquad
 \mathbb E U_i^4\to b_4<\infty.
$$

The constants depend on which of the two experiments is being used. For different outer tiles we also have, uniformly for $X_i,Y_j$ each chosen from $U^2,W,U^4$ on its respective list,

$$
 \mathbb E[X_iY_j]-\mathbb E X_i\,\mathbb E Y_j=o(1).
$$

Here are details of the moment extension.

1. Each $W$ term involves two marked divisor sums and two spectator divisor sums. Up to eight sums suffice even for the squares of all three quantities. The joint ideal support has norm at most $\exp(8\tau L)=S^{1/2}$, in the same range as [the distribution estimate](../prior/BOUNDED_FACTORS.md#2-what-the-distribution-theorem-supplies). The number of variables per sum is fixed before $S$ tends to infinity.
2. Expand by the finitely many ways labels can be shared among the subsets and marks. Give the $d$ distinct labels temporary ordered names, counting each arrangement with its fixed multiplicity to undo the ordering. Equivalently, order each subset with a factor $1/j!$ for size $j$ and partition the slots by equality. There are $O(L^d)$ assignments. Distinct labels always have distinct centers, so formula (5) of [the moment calculation](holes.md#3-analytic-calculation-of-the-divisor-moments) has $b=d$, with a total error $O(L^{-1/3})$ after summing. Each fixed Fourier integral is finite. The average in §3 gives a finite limit for each type, proving uniform boundedness of all required second moments, even within one tile.
3. For single lists the evaluation of those integrals for $U^2,W$ is unchanged, giving $b_2=\|f\|_\lambda^2$ and $b_*=\lambda\|g\|_2^2\|f+Tf\|_\lambda^2$. For different tiles no group of equal centers can cross between the two expansions. Thus the incidence choices, ordering factors and Fourier integrals factor. Section 3 gives the product for the remaining arithmetic average. This proves the covariance estimate without assuming independence of prime events.

For the origin the pointwise inequality and Cauchy–Schwarz give
$\liminf\Pr(V=0)\ge(b_2-b_*)^2/b_4>0$.
For the outer region write bars for averages over its $M$ tiles. The variance of each average is $O(1/M)+o(1)$ by the diagonal bound and uniform covariance estimate. Thus $\overline{U^2},\overline W,\overline{U^4}$ converge in probability to $b_2,b_*,b_4$. Pointwise,

$$
 \left(\overline{U^2}-\overline W\right)_+^2
 \le \left(\overline{U^2\mathbf1_{V=0}}\right)^2
 \le \frac{\#\{i:V_i=0\}}M\,\overline{U^4}.
$$

Since $b_4\ge b_2^2>0$, every fixed $0<\eta<(b_2-b_*)^2/b_4$ works. This proves the second assertion. The same calculation applies to any deterministic subcollection of the tiles whose size tends to infinity.

## 5. Checks and a close-up

The [checker](../checks/check_patches.py) reconstructs the original and reduced center sets at the origin through depth three. At depth two and radius 25, 8,680 signed labels after the small-prime filters reduce to 4,208 centers. It checks all tile centers for five different patch sizes at outer radius 90 and verifies the exceptional factor at 5 by enumeration. [Recorded checks](../checks/check_patches.txt).

The [new sample](../third/README.md) also gives a concrete illustration. We deliberately centered a window of 63 by 45 lattice points on the **tile** of a known genuine hit at $(76783,-143157)$ on scale $111575588911$. Testing all 28,350 readings there gives 11 blank tiles, 303 with at least one prime but no complete hit, and one with a hit. These 315 tiles have radius one. This selected example supplies neither an estimate of the asymptotic fraction nor a test of its lower bound.
