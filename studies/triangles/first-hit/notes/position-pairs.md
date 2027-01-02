# Recovering the hit count from single positions and pairs

**Finite result and analytic proof draft.** On [two sets of 1,024 scales](../probe/README.md), after a strong divisor screen, keeping separate counts by reading position and position pair recovered the number of genuine hits at every scale. This was a retrospective test. The same summaries can be ambiguous on larger inputs. We give a bound for the probability of ambiguity, leaving the distribution of the summaries themselves open.

## 1. An interval from three totals

At a scale keep all starts passing the usual size, step exclusion and distinctness checks and the cutoff $n_i^\beta$ for each of the ten readings. Here $1/3\le\beta\le1/2$, and in the finite tests we also remove proper prime divisors through 997. Each remaining reading is prime or a product of exactly two primes with multiplicity. A genuine start always survives.

Write $A$ for the number of survivors, $d_v$ for the number of composite readings at survivor $v$, and

$$
 D=\sum_v d_v,\qquad P=\sum_v\binom{d_v}2,\qquad X=\#\{v:d_v=0\}.
$$

The three totals alone impose $X\ge A-D$ and $X\ge A-D+P/5$ by the [first two polynomial bounds](frontier.md). Integrality can improve both. Decompose $P$ as a sum of triangular numbers $\binom d2$ with $2\le d\le10$. For each decomposition let $m$ be its number of terms and $c$ the sum of $d-1$ over them. It leaves $D-c-m$ starts with one composite reading and $A-D+c$ genuine ones. Thus the **exact possible values** under these three constraints are

$$
 \{A-D+c : c+m\le D,\ c\ge D-A\}.
$$

Necessity follows by accounting and sufficiency by filling in these remaining counts. For each cost $c$ only the smallest $m$ is needed. The [recursion](../probe/integers.py) tries the last triangular number, reducing to a smaller $P$. With $P=0$ the only pair is $(c,m)=(0,0)$. It agrees with exhaustive enumeration of [75,582 histograms](../probe/integers.txt) through $A=8$. At $A=3$, lists $(0,3,3)$ and $(1,1,4)$ both give $D=P=6$ and disagree on coverage.

## 2. Keeping the positions

Instead of pooling, keep $A$, the ten counts $s_i$ of survivors with position $i$ composite, and the 45 counts $c_{ij}$ with positions $i,j$ both composite. Sum the singles for $D$ and the unordered pairs for $P$. Write $c_{ji}=c_{ij}$. The missing correction is

$$
 E=A-D+P-X=\sum_{v:d_v\ge3}\binom{d_v-1}2.
$$

It satisfies

$$
 \boxed{
 \max\left(0,\max_i\left[\sum_{j\ne i}c_{ij}-s_i\right]\right)
 \le E\le
 \sum_{i<j<k}\min(c_{ij},c_{ik},c_{jk}).} \tag{1}
$$

For the left side each survivor with $i$ composite contributes $d_v-2$ to the bracket. This is at most its contribution to $E$. For the right side $\binom{d-1}2\le\binom d3$ when $d\ge3$, and any count of simultaneous failures at a triple is at most each of its three pair counts.

If the graph of positive pair counts has no triangle, the right side is zero and $X=A-D+P$. Even with a triangle, a position with more pair incidences than individual occurrences can force the correction. Intersect (1) with the feasible set in §1. The [finite check](../probe/positions.py) determined $X$ in all 2,048 cases at $\beta=0.49$, including seven ambiguous with the pooled totals. No individual start or hit count enters the solver. Building its input still requires information about which readings are composite. The guarantee pertains to the retained information, with no speedup claimed.

## 3. A sharp size guarantee at any order

For $1\le k<10$, retain for every subset $I$ of up to $k$ labeled positions the number of survivors on which all those positions fail, including $A$ for the empty subset. The full histogram over failure **sets** is uniquely determined whenever $A<2^k$. This is the classical minimum volume result for a nonempty combinatorial trade, discussed by [Ghorbani, Kamali, Khosrovshahi and Krotov](https://doi.org/10.37236/8367). Here is a proof allowing repeated rows.

Subtract two different nonnegative integer histograms with matching data. The signed difference has zero total. For $k=0$ it has positive mass at least one. For $k\ge1$ choose two distinct failure sets in its support and a coordinate where they differ. The restrictions to zero and one in that coordinate are both nonzero. On the one side each subset constraint through order $k-1$ follows by adding the coordinate to the subset, and on the zero side by subtraction. Inductively each side has positive mass at least $2^{k-1}$, so the original total of either histogram must have been at least $2^k$.

At equality take the even and odd subsets of a fixed set of $k+1$ positions, once each. Their counts agree on all requested subsets by toggling a free position. Only the even family contains the empty failure set. This proves sharpness even for the yes-or-no question in the abstract histogram setting. For pairs the first possible ambiguity is four survivors. For summaries of all subsets of up to seven positions it is 128, compared to 56 for the [pooled order-seven data](recovery.md). These examples are constraints on available information, without any assertion that specific ambiguous lists occur in the prime problem.

## 4. A bound for the whole first-radius curve

Use uniform eligible prime scales in $(S^2,4S^2]$, $L=2\log S$, $R=\lfloor tL^5\rfloor$, $0<t\le T$ fixed, and fixed $\beta\in[1/3,1/2]$. Partition the box into $J$ shells by radii $r_i=\lfloor R\sqrt{i/J}\rfloor$, $0\le i\le J$. Keep the order-$k$ data separately on each shell. Define its certified count as the minimum genuine count among all compatible integer histograms. This minimum always exists by finiteness. The cheap interval in (1) is a separate procedure and need not give the full minimum.

With $m=2^k$, the following bound holds with a constant independent of the fixed number of shells $J$.

$$
 \limsup_{S\to\infty}
 \Pr\{\text{any cumulative certified count at a boundary differs from the true count}\}
 \ll_{k,T} (1/2-\beta)t^{2m}J^{1-m}. \tag{2}
$$

In particular, with pairs the power of $J$ is $-3$. The error concerns reconstruction of the boundary counts. It does not estimate the probability of success from the model.

**Proof.** For one shell let $A_i,X_i$ be the surviving and genuine counts. An ambiguous genuine count requires $A_i\ge m$ by §3 and at least one false survivor, since all singles zero forces every start to be genuine. Thus its indicator is at most

$$
 ((A_i)_m-(X_i)_m)/m!.
$$

Here $(x)_m$ denotes a falling factorial. Each ordered tuple is lost at a marked reading between $\beta$ and $1/2$. The [endpoint proof](endpoint.md#2-proof) bounds the split part for a fixed tuple by $O_{k,T}((1/2-\beta+1/L)W(\Delta)L^{-M})$, where $M$ is the number of distinct centers. The inert error summed even over the entire box tends to zero. For tuples sharing centers the [overlap count](../prior/RADIUS.md#shared-centers) gives $M\ge10b+2(m-b)+2$ for $b<m$ components, with total weight $O_k(R^{2b})$ over the full box. Their contribution vanishes. For all other tuples $M=10m$.

For completeness, for each fixed shell the sum of $W$ over these separated tuples is at most $(C_{\rm wt}+o(1))(|B_R|/J)^m$, with $C_{\rm wt}$ independent of $J$. First truncate the weight to regular primes through fixed $z$. Each shell is the difference of two boxes with area fraction tending to $1/J$, hence equidistributed modulo their fixed product. In a full residue tuple each cleared center difference vanishes in norm with probability at most $2/p$ by varying a start with nonzero coefficient. By a union bound the local mean of the factor $1+(A_0/p)\mathbf1_{p\mid\Delta}$ is $1+O_k(p^{-2})$. Include even nonseparated tuples in this truncated upper bound. The resulting product is bounded independently of $z,J$. To remove the truncation on separated tuples, the weight difference is bounded by $W$ times the minimum of one and $A_0\sum_{p>z,\ p\mid\Delta,\ p\ {\rm regular}}1/p$. Cauchy–Schwarz, the bounded second moment of $W$ and [the full-box tail estimate](../prior/RADIUS.md#3-uniform-bounds-on-exceptional-prime-factors) make its sum $o_{z\to\infty}(|B_R|^m)$ uniformly as $R$ grows. Take $S\to\infty$ and then $z\to\infty$ at each fixed $J$. This proves the asserted estimate. Since $|B_R|\sim 2t^2 L^{10}$, summing the $J$ shell bounds proves (2).

**Consequence.** Positive lower limiting genuine coverage at a fixed $t$ is equivalent to a positive lower limiting probability of at least one certified shell for some fixed $J$. One direction is pointwise. For the other take $J$ large enough to absorb less than half the positive lower limit in (2). The complete conjectured void law is likewise equivalent to the certified void probabilities approaching the target in the iterated limit, first $S$ then $J$. The missing step is control of these nonlinear statistics of the labeled counts on actual prime scales. Ordinary pooled expectations alone do not give it.
