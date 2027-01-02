# When seven moments determine the genuine count

**Finite result and research draft.** The first part below is integer arithmetic on a histogram. The final application uses the earlier upper sieve. It does not prove a lower bound on the chance of finding ten primes at the original location. This method retains the complete distribution of several quantities across scales. Averaging those quantities first loses information.

## 1. The measurements

At one prime scale use either of the [two divisibility cutoffs](parity.md). A start must have ten distinct readings $n_i>7$, different from the scale, with no prime factor at or below $n_i^\beta$, where $\beta=1/3$ or $2/5$. Hence each reading is a prime or a semiprime. Write $H_d$ for the **integer count at this scale** of surviving starts with exactly $d$ semiprimes. Define

$$
 A_j=\sum_{d=0}^{10}\binom dj H_d,\qquad
 F(z)=\sum_{d=0}^{10}H_d z^d .
$$

Then $A_j$ is the coefficient of $(z-1)^j$ in $F$. For example $A_0$ counts survivors and $A_2$ counts pairs of semiprime positions within each survivor, summed over survivors. A semiprime can be detected after the cutoff by testing for a divisor up to the square root. The quantities $A_0,\ldots,A_k$ and the per-scale signed sums through order $k$ in [the parity argument](parity.md) determine one another by an invertible triangular change of basis. All ten readings enter the initial test.

## 2. A sharp integer threshold

For **any** histogram of nonnegative integers on $0,\ldots,10$ the following thresholds suffice for exact recovery of the entire histogram, hence also $H_0$, the genuine count.

| Last known order $k$ | Sufficient total | First total allowing ambiguity about $H_0>0$ |
|---|---:|---:|
| 7 | $A_0\le55$ | 56 |
| 8 | $A_0\le125$ | 126 |
| 9 | $A_0\le511$ | 512 |

**Proof.** Suppose two different histograms share those measurements. Their difference polynomial is $P=(1-z)^{k+1}Q$ with $Q$ integral of degree at most $9-k$, by the expansion at one. Write $\|P\|_1$ for the sum of absolute values of coefficients. Each histogram has total $A_0$, so $\|P\|_1\le 2A_0$.

At order nine, $Q$ is a nonzero integer and $\|P\|_1\ge 2^{10}$. At order eight, if $A_0<126$, evaluation at $-1$ forces $Q(-1)=0$ since $2^9>2A_0$. Hence $P$ is a nonzero integer multiple of $(1-z)^9(1+z)$, of norm 252, again impossible.

At order seven suppose $A_0<56$. As $2^8>2A_0$, again $Q(-1)=0$. Write $P=(1-z)^8(1+z)(a+bz)$ for integers $a,b$. Reversing the eleven coefficients gives $P^*(z)=z^{10}P(1/z)$. Therefore

$$
 252|a-b|=\|P-P^*\|_1\le2\|P\|_1\le4A_0<224.
$$

Thus $a=b$. But $(1-z)^8(1+z)^2$ has coefficients

$$
 (1,-6,13,-8,-14,28,-14,-8,13,-6,1)
$$

of norm 112, contradicting the bound unless $P=0$.

For sharpness in the table, take the positive and negative parts of $(1-z)^{k+1}(1+z)^{9-k}$ as the two histograms. They have the stated equal mass and equal measurements. One has a genuine hit and the other has none. These are abstract histograms. This construction does not assert that both can arise from prime scales.

## 3. Computable bounds even above the threshold

There is an inexpensive way to certify counts in individual cases. For each $k$-element subset $B$ of $\{1,\ldots,10\}$ form $P_B(d)=\prod_{s\in B}(s-d)/s$. Each has value one at zero. If all ten other values are nonpositive this is a lower bound on $\mathbf1_{d=0}$. If all are nonnegative it is an upper bound. Expand by Newton differences,

$$
 \sum_d H_dP_B(d)=\sum_{j=0}^k \Delta^j P_B(0)\, A_j,\qquad
 \Delta P(x)=P(x+1)-P(x).
$$

Take the largest lower estimate including zero and round up, and the smallest upper estimate including $A_0$ and round down. Every estimate holds simultaneously so this selection is legitimate at each scale. Equal endpoints certify the exact count. Different endpoints are inconclusive. This quick procedure need not find every consequence of integrality. Exhaustive enumeration of nonnegative integer histograms with the given total is a finite fallback for the uniqueness theorem.

**Exploratory check.** After seeing the [holdout data](../density/README.md) we ran [this code](../density/moments.py) on the restricted sample, where every reading must also exceed a billion. At $\beta=2/5$, the 1,152 totals ranged from 41 to 111. Only 141 were below 56. Nevertheless every single interval at order seven collapsed to one integer. They gave 2,550 genuine starts at 1,030 scales, exactly matching the independently computed prime positions **in count**. At order six the coverage interval was 984 to 1,031 scales. At $\beta=1/3$ order nine sufficed in all 1,152 cases. [Full table](../density/moments.txt).

The code first computes the summaries from the measured histograms. The recovery routine sees only the summaries. This checks the information retained by them. It does not give a faster search, tell us the locations of the hits, or show that we can analytically estimate these summaries across scales.

## 4. Consequence near the origin of the probability curve

Now drop the extra billion cutoff and return to the actual first-hit problem at radius $tL^5$, $L=2\log S$. For $k=7,8,9$ let $m$ be the corresponding first ambiguous total. For each feasible vector $(A_0,\ldots,A_k)$ output one if **every** compatible integer histogram has $H_0>0$ and zero otherwise. Call the answer $G_k$. Pointwise,

$$
 0\le\mathbf1_{X>0}-G_k\le\mathbf1_{A_0\ge m}\le (A_0)_m/m!.
$$

Here $(A_0)_m$ is the falling factorial. Every genuine hit passes the initial test. The upper-sieve argument [RADIUS §§2–4](../prior/RADIUS.md#2-a-bound-for-multiple-successes) applies to $A_0$ in place of the genuine count. Indeed, all readings have size comparable with $S^2$ at fixed $t>0$, so either cutoff excludes every sieving prime through $S^{1/10}$. That is all the tuple upper bound needs. The argument counts a fixed number $m$ of starts, allows shared centers and uses only necessary congruences. Consequently for $0<t\le1$,

$$
 0\le \limsup_{S\to\infty}
 \left(\Pr(X>0)-\mathbb E G_k\right)
 \le C_m t^{2m}.
$$

In detail, $u=R^2/L^{10}=t^2$ in that bound. Terms with $b<m$ connected components have a factor $L^{-2(m-b)-2}$ and disappear for fixed $t$. The constants depend on the fixed order and pattern and may be enormous. The order-seven error is thus $O(t^{112})$ in the stated order of limits, **with no useful numerical error bar at the median**. This estimate gives no asymptotic for $\mathbb E G_k$. That expectation involves a nonlinear function of a vector measured separately on each scale, a substantially stronger input than a handful of averaged moments. Even a small ambiguity bound cannot establish the predicted law on its own.
