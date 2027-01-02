# Increasing the cutoff in order, on the rows still alive

**Analytic draft for review.** With four genuine primes in place, we can bound the accumulated error from shuffling the other six columns at each stage, in the original order, through the final primality test. This needs fine intervals and the **actual individual flag counts on each surviving list**. Predicting those counts remains open. The [wide-window argument](successive.md) uses theoretical local factors and needs averaging over the choice of interval.

## 1. Statement

Use the [ten readings](../README.md#definition-and-conjecture), uniform eligible prime step in $(S^2,4S^2]$, $L=\log S^2$, radius $\lfloor t L^5\rfloor$ for fixed $t>0$, and usual exclusions. Require $d$ specified prime readings with $0\le d\le9$ and put $r=10-d$. A remaining reading $v$ passes at exponent $b$ if no prime divisor is at most $v^b$. Fix $0<\alpha<1$ and let

$$
 b_0=L^{\alpha-1}<b_1<\cdots<b_N=1/2,
 \qquad M_i=(2b_i)^{-r}.
$$

$M_i$ sets the count scale. We assume no lower bound on the actual count. Use a deterministic mesh with $\log(b_{i+1}/b_i)\le\Delta$, $L^{-\alpha}\le\Delta\le1/4$, and $N\ll(\log L)/\Delta$. Include $a=10^{-6}$ as a boundary for all sufficiently large $L$. Equal spacing in $\log b$ on either side of $a$ works. Let $C_i$ count rows passing all requirements at $b_i$. Thus $C_N=X$ is the genuine count.

At stage $i$ record for each of the $C_i$ rows a vector of $r$ bits. A one means that reading has a divisor in $(v^{b_i},v^{b_{i+1}}]$. Let $f_{ij}$ count ones in column $j$, $P_i$ be the empirical joint distribution, and $P_i^\otimes$ the product of its own marginals. Put

$$
 q_i=\prod_{j=1}^r(1-f_{ij}/C_i),\qquad U_i=C_i q_i.
$$

For $C_i=0$ put $q_i=1$ and both distributions equal to a point mass at zero. $U_i$ is the expected count after independently permuting the columns at this one stage. **Always continue with the actual survivors.** Then

$$
 \boxed{\mathbb E_h\sum_{i<N}
 \frac{|C_{i+1}-U_i|}{M_{i+1}}
 \le \mathbb E_h\sum_{i<N}\frac{C_i}{M_{i+1}}
 d_{\rm TV}(P_i,P_i^\otimes)
 \ll (\log L)\sqrt\Delta.} \tag{1}
$$

Here $d_{\rm TV}$ is half the sum of absolute differences. The first inequality uses the probability of no flags. For $\Delta=(\log L)^{-4}$ the bound is $O(1/\log L)$. Absolute values are taken **before** summing stages. The estimate controls all flag patterns in aggregate. It gives little relative information on rare patterns. It also holds if one selects an arbitrary subset of the initial rows once and follows just those rows throughout, with $X$ then restricted to the selection.

## 2. A finite inequality and short lists

At one stage let $n=C_i>0$. Write $Q_i$ for the sum over rows of the number of unordered pairs of flagged columns on that row. Put $B_i=\sum_{j<k} f_{ij}f_{ik}$. Then

$$
 -B_i/n\ \le C_{i+1}-U_i\ \le Q_i,\qquad
 n\,d_{\rm TV}(P_i,P_i^\otimes)\le 2(Q_i+B_i/n). \tag{2}
$$

[Lean](../../lean/Successive.lean) checks both directional count bounds and the resulting absolute bound after clearing denominators. Each no-flag count lies above $n-\sum_j f_{ij}$, and its excess is bounded by its pair count, $Q_i$ for the actual list and $B_i/n$ in expectation under shuffling. For the second assertion compare each distribution in count units with the signed vector of mass $n-\sum_j f_{ij}$ at zero and mass $f_{ij}$ on singleton $j$. Its absolute errors at zero, on singletons together, and on all other patterns together are bounded by one, two and one times the corresponding pair count. Use the triangle inequality and divide by two.

Group stages into blocks with $2^\ell\le M_i<2^{\ell+1}$. For $0<\tau\le1$ take the first stage in each block where $C_i<\tau M_i$, if any. From there to the end of that block the total number of flags is at most $r\tau 2^{\ell+1}$, since each flagged row leaves once. Also $B_i/C_i\le r\sum_j f_{ij}$, with zero used on empty lists. Thus pathwise

$$
 \sum_{i:C_i<\tau M_i}\frac{B_i/C_i}{M_i}\ll_r \tau\log L. \tag{3}
$$

This step uses nesting. Counting the same small list afresh at every stage would lose a factor of order $1/\Delta$.

## 3. Pair estimates up to a small fixed exponent

For $b=b_i<b_{i+1}=b'\le a$ we claim

$$
 \mathbb E_h Q_i\ll M_i\Delta^2,\qquad
 \mathbb E_h B_i\ll M_i^2\Delta^2. \tag{4}
$$

Every reading is between $S^2$ and $144S^2$ eventually since the starts have polylogarithmic size. Drop the geometric exclusions for upper bounds. Every passing reading has no factor through $y=\exp(bL)$. Every flag supplies a prime in

$$
 y<p\le (144 S^2)^{b'} .
$$

The sum of $1/p$ on this range is $O(\Delta+1/(bL))=O(\Delta)$. There are $O(1+bL\Delta)$ dyadic blocks, each contributing $O(1/(bL))$ by the prime counting upper bound. Also $y$ exceeds every fixed power of $L$.

Use the [nonnegative polynomial weights and lattice comparison](late_windows.md#2-polynomial-envelopes-and-their-moments) with cutoff $P=S^{10^{-5}}$ for the step and each genuine prime, and cutoff $y$ for each other required screen. Both $y$ and the largest marked prime are below $P$ eventually. Divide each weight $W_D$ by its own $\log D$ to majorize a survival indicator. For each assignment of one or two marked primes omit those primes from all weight blocks. This preserves majorization of the required survivals and changes the independent upper estimate by at most a constant. Insert the mark conditions separately. In the lattice expansion of at most 21 weights the product of primes in each term is at most $P^{168+2}$, allowing two primes for marks. There are at most $P^2$ mark choices, so the $O(S^{-1/2})$ error per assignment from the cited tiling estimate is negligible after summing over starts, stages and marks.

For $m$ **distinct** tested centers other than the step, of which $e$ require primality, the upper estimate before inserting marks is

$$
 \ll \frac{W(\mathcal D)}{L^e (bL)^{m-e}}. \tag{5}
$$

This includes division by the number of eligible prime steps. The normalized step weight costs $O(1/L)$ before that division. The other denominators are logs of the weight cutoffs by [the split-prime product](https://people.math.carleton.ca/~williams/papers/pdf/057.pdf) and the block estimate. $W(\mathcal D)$ is the [exceptional factor](../prior/RADIUS.md#3-uniform-bounds-on-exceptional-prime-factors) for the distinct centers including zero. The omitted primes are independent of all weight factors in the residue calculation. At a marked prime one divisibility costs $O(1/p)$. If two marked centers are different, summing over both marks costs $O(\Delta^2)$. For different primes multiply the costs. At the same prime $p>y$ two distinct roots cannot occur in a single field component, since cleared nonzero difference norms are bounded by a fixed power of $L$. At a split prime they may occur in opposite fields, costing $O(1/p^2)$. This proves the estimate including coincidences of rational primes.

Apply (5) with $(m,e)=(10,d)$ for two positions in one row. The exceptional factor sums to $O(n_R)$ over starts, where $n_R=R(2R+1)\asymp L^{10}$. This proves the first bound in (4) and controls the same-row part of the second. For two starts with disjoint centers use $(20,2d)$ and the exceptional sum $O(n_R^2)$. This costs $O(M_i^2\Delta^2)$.

Two different starts sharing a center have only a fixed finite list of possible ratios. Their center sets cannot coincide completely. Indeed they are scalar multiples of the same finite set of nonzero real slopes, so equality would require ratio $1$ or $-1$, both impossible for distinct starts with positive first coordinate. Keep the full first row and one extra screened center from the second, retaining **only the first mark**. The exceptional factor for each fixed ratio sums to $O(n_R)$ by the single-start argument, since all center differences are fixed multiples of the start. Equation (5) with $(11,d)$ gives
$$
 \ll M_i\Delta/(bL)\ll M_i\Delta^2.
$$
This covers even a repeated marked center and finishes (4).

## 4. Final intervals and summation

For stages beginning at $b_i\ge a$, the rows are a subset of the rows screened at $a$ in [the two-mark estimate](flow.md#2-two-marks-from-any-fixed-positive-starting-exponent). Each flag on a still-live row marks that reading's **least** prime divisor. Both $Q_i$ and $B_i$ are bounded by the number of unordered pairs of distinct flagged positions on the larger list with marks in this interval. By that estimate the sum of their expectations over these stages is

$$
 \ll_a\sum_{b_i\ge a} (b_{i+1}-b_i+1/L)^2+O_a(L^{-4})+o(L^{-1})
 \ll_a \Delta + N/L^2 .
$$

Here the shared-center cost is paid once across all intervals. Bound $B_i/C_i$ by $B_i$ directly and use $M_{i+1}\ge1$.

For earlier stages $M_i/M_{i+1}\le e^{r\Delta}$. Use (4) on $Q_i$, use (3) when $C_i<\tau M_i$, and elsewhere bound $B_i/(C_i M_i)$ by $B_i/(\tau M_i^2)$. Thus the sum in (1) costs
$$
 \ll N\Delta^2(1+1/\tau)+\tau\log L+\Delta+N/L^2 .
$$
Taking $\tau=\sqrt\Delta$ proves (1). If starting at a fixed positive exponent instead, for example $1/3$ in the [experiment](../successive/README.md), the late estimate alone suffices. With $B$ equal intervals up to $1/2$, the expected **unscaled** sum of absolute count errors is $O(1/B+B/L^2+L^{-1})$ for $B\le L$. This is an asymptotic upper bound. It does not predict monotone improvement at finite sizes.

## 5. Accumulation and the remaining unknown

Set $p_i=M_{i+1}/M_i$. Telescoping (1) yields
$$
 \mathbb E_h \max_{j\le N}\left|
 \frac{C_j}{M_j}-\frac{C_0}{M_0}
 -\sum_{i<j}\frac{C_i}{M_{i+1}}(q_i-p_i)\right|
 \ll(\log L)\sqrt\Delta .
$$
Thus for a fine enough mesh the signed drift of the **individual conditional rates** accounts for the change on this scale, through the genuine endpoint. The reference $p_i$ is a normalization choice, with no assertion that it is the correct failure model near the end. The formula uses the real $C_i$ and the measured column rates at each stage.

For a run starting at a fixed positive exponent one can also multiply the empirical rates. Set $Y_0=C_0$ and $Y_{i+1}=q_iY_i$. Since $0\le q_i\le1$, $\max_j|Y_j-C_j|\le\sum_i|U_i-C_{i+1}|$. The fixed-start estimate above bounds its expectation without assuming a lower bound on the surviving count. It still uses rates measured **on that very scale's surviving rows**. Replacing them by rates transferred from other scales is a stronger forecast assumption, tested separately. Neither argument estimates the initial number of four-prime rows or proves the first-radius conjecture.

## 6. A product for the original search, starting without prime labels

Here is a stronger consequence for **$d=0$ with no extra selection**. All ten positions go through every stage. Take $\Delta=L^{-\alpha/2}$ and include $b_*=(\log L)^{-4}$ and $b_{\rm stop}=1/2-1/\log L$ in the mesh. Put $x=\exp(L^\alpha)$ and use the [local survival product](clock.md#1-statements) $V(x)$. Then

$$
 \boxed{n_R V(x)\prod_{b_{i+1}\le b_{\rm stop}} q_i-X
 \ \longrightarrow\ 0\quad\text{in probability over }h.} \tag{6}
$$

The multiplier $n_R V(x)$ is deterministic. Each $q_i$ uses only the ten separate column rates **on the true list that survived all earlier intervals** at that step $h$. None of these rates needs a primality mark up to the square root. The estimate does require tests very close to the square root and the actual successive lists. It does not justify replacing the rates by averages over other steps.

**A lower bound along the early path.** Write $A(w)$ for the usual geometrically admissible count with common cutoff $w$ instead of reading-specific powers. Set $z=\exp(2L b_*)$. The [screened count estimate](clock.md#1-statements) with $u=(\log L)^4/2$ and $s=2 C_{10}t^2$ gives $A(z)/(n_R V(z))\to1$ in probability. Here $n_R V(z)\asymp(\log L)^{40}$. We use this consequence of an earlier analytic draft as an input.

For any deterministic $x\le w\le z$ the [two-start argument](windows.md#5-controlling-the-matrix-on-actual-prime-steps) gives
$$
 \mathbb E_h\left|
 \frac{A(z)-(d_z/d_w)^{10}A(w)}{n_R V(z)}
 \right|^2\ll \frac1{n_R V(z)}. \tag{7}
$$
To see the scaling, keep only the prime-step upper weight. All label screens are below $Y$ in that argument. Expand the square and use independent residues through $Y$ with arbitrary inverse-logarithmic accuracy. For separated rows and fields above $w$, replacing the avoidance probabilities, conditional on step survival, by independent unit probabilities costs relative $O(1/w)$ for each of the four terms. The reference terms cancel. Even after polynomial losses in $L$ the remainder is negligible. For the $O(n_R)$ overlapping pairs, keep the first row's condition in each nonnegative term and drop the second row's. The first row either survives through $z$ or is weighted by $(d_z/d_w)^{10}$ on survival through $w$. In either case its cost after step normalization is at most a constant times $V(z)$ times the single-start exceptional factor. This uses $V(z)/V(w)=(d_z/d_w)^{10}(1+O(1/w))$ from the local factors. Summing proves (7). In particular the proof requires neither prime readings nor any assumption on the number of genuine hits.

Use (7) on a grid from $x$ to $z$ doubling the logarithm, with the final endpoint clipped at $z$, and also at $(144S^2)^{b_0}$. There are $O(\log L)$ entries. Chebyshev's inequality and a union bound give $A(w)/(n_R V(w))=1+o_{\Pr}(1)$ simultaneously there. Bracketing $C_0$ by the two initial common cutoffs gives $C_0/(n_R V(x))\to1$ in probability, since their logarithms have ratio tending to one. At every $b_i\le b_*$ choose the next grid point above $(144S^2)^{b_i}$. It is at most $z$, its logarithm is comparable to $b_i L$, and $C_i\ge A(w)$ there. Thus with probability tending to one, $C_i\ge c M_i$ for some fixed $c>0$ on this entire early part. At $b_*$ we also have $C_i=O_{\Pr}((\log L)^{40})$ by the grid point below $S^{2b_*}$.

**From ratios to absolute error.** Write $i_*$ for the index of $b_*$. Up to this point
$$
 \frac{C_0\prod_{i<i_*}q_i}{C_{i_*}}
 =\prod_{i<i_*}\left(1+\frac{U_i-C_{i+1}}{C_{i+1}}\right).
$$
On the lower-bound event the sum of absolute corrections is $O_{\Pr}((\log L)L^{-\alpha/4})$ by (1). The absolute product error relative to one is at most the exponential of that sum minus one. Multiplication by $C_{i_*}$ therefore leaves an absolute error tending to zero in probability. After $b_*$ use contraction as in §5, since the largest remaining $M_i$ is only $O((\log L)^{40})$. It follows that starting at $C_0$ gives $o_{\Pr}(1)$ absolute error at the stopping index. The [single-mark bound](flow.md#2-two-marks-from-any-fixed-positive-starting-exponent) from $b_{\rm stop}$ to $1/2$ costs $O(1/\log L)$ in expected lost rows. Finally $X=O_{\Pr}(1)$ by the fixed-screen first moment in the same argument. Thus the product starting at $C_0$ is tight and replacing that start by $n_R V(x)$ preserves the absolute approximation, proving (6).

**An equivalent open target.** Rounding the expression on the left of (6) before subtracting $X$ recovers the whole count with probability tending to one. The probability that this scaled product is below $1/2$ differs from the probability of no hit by $o(1)$ because $X$ is integer. Proving that this probability tends to $\exp(-2 C_{10} t^2)$ for every fixed $t>0$ would give the ten-position first-radius law. We have no such distributional estimate. A small error in reconstructing the count from observed rates is compatible with an unknown distribution of those rates.

The [early-rate argument](first_rates.md#6-what-this-removes-from-the-endpoint-reconstruction) replaces a growing initial portion of this product by a deterministic multiplier. The [calibration identity](calibration.md) separately measures the effect of dependence on coverage.
