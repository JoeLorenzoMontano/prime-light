# From pairs and triples to the ten positions

**Finite identities and an analytic draft.** Split each sign into the three positions with $m=1,5$ and the two with $m=25$. A comparison across four blocks keeps every relationship inside those groups. We can transfer this comparison between two screens even with genuine prime steps and genuine prime labels. We can also write the gap from actual coverage as three weighted swap scores. The transfer does not determine the sizes of the scores.

## 1. A four-block prediction survives a change of screen

Use the prime steps, screens, $M_{d,w}$ and $D_{J,w}=C_{J,w}/M_{|J|,w}$ in [the joint estimate](joint.md), with $s=2C_{10}t^2$, $w=z,x$. Let $A_w$ count geometrically eligible rows screened everywhere through $w$. Let $X$ count genuine rows. Prime readings are larger than both cutoffs for large $S$, so $X$ is unchanged. For a partition $\mathcal P$ independently permute the rows of each entire block and write $p_{\mathcal P,w}$ for the conditional probability of **no** complete row. Let $r$ be the number of blocks. The empty probability is one on an empty list.

For any partition into blocks of size at most three and $0<\alpha<1/14$,

$$
 \boxed{\mathbb E_h\left|p_{\mathcal P,w}
     -\exp\left(-s\prod_{J\in\mathcal P}D_{J,z}\right)\right|=o(1).} \tag{1}
$$

This includes the specified $3+2+3+2$ partition. If every block has size at most two we can take $\alpha<7/16$. The all-singleton case allows $\alpha<1$ by [the column estimate](columns.md).

For the proof put $N_w=n_R V(w)$. On a nonempty list the shuffled mean is

$$
 \lambda_w=A_w^{1-r}\prod_J C_{J,w}
  =N_w\theta_w^{10}(N_w/A_w)^{r-1}\prod_J D_{J,w}.
$$

The deterministic first factor tends to $s$. The second tends to one in probability by [screen concentration](columns.md#2-changing-the-screen-on-genuine-prime-steps). The last product differs from the one at $z$ by $o(1)$ in mean absolute value by Hölder and the joint estimate. The [finite intersection bound](columns.md#1-an-exact-finite-comparison) applies verbatim with $r$ groups. Every term $\lambda_w^2/C_{J,w}$, taken as zero for an empty block, is $O_{\Pr}(1/M_{|J|,w})$ after cancelling one factor of $D_{J,w}$. All these denominators diverge. Convergence in probability of the difference in (1), followed by boundedness, proves the claim.

## 2. A swap identity for a decreasing function

The finite calculation uses the [hypergeometric Stein operator, §8](https://www.eurandom.tue.nl/reports/1999/041-report.pdf#page=26). We derive the needed weights directly including all support boundaries. Let two binary columns on $A>0$ rows have totals $l,r$ and intersection $x$. Write $\pi$ for the overlap law after uniformly shuffling one column, supported on $a=\max(0,l+r-A)$ to $m=\min(l,r)$. Write $b_j=(l-j)(r-j)$ and $d_j=j(A-l-r+j)$.

For any decreasing function $f$ on this support let $\bar f=\sum_j\pi_j f(j)$. Set

$$
 q_j=\frac{\sum_{i=a}^j\pi_i(f(i)-\bar f)}{\pi_j b_j}
 \quad(a\le j<m),\qquad q_{a-1}=q_m=0.
$$

Then for every feasible $x$,

$$
 f(x)-\bar f=b_x q_x-d_x q_{x-1},\qquad
 0\le q_j\le \frac{\max_{a\le i<m}(f(i)-f(i+1))}{A}. \tag{2}
$$

Take an empty maximum as zero. This includes deterministic overlaps. The identity follows from $\pi_j b_j=\pi_{j+1}d_{j+1}$ and telescoping. Each numerator is nonnegative by comparing the average in the initial segment to the full average. At a maximizing $j<m$ subtract the identity at $j+1$ from that at $j$. This gives

$$
 f(j)-f(j+1)=Aq_j+d_j(q_j-q_{j-1})+b_{j+1}(q_j-q_{j+1})\ge Aq_j
$$

because $b_j+d_{j+1}-d_j-b_{j+1}=A$. Thus the two-row score from [the sign comparison](halfswap.md#1-the-two-marked-rows) works with these weights, using the number of other overlaps as index in $q$. A swap of the two right entries reverses the sign and preserves its weight.

## 3. Three swaps separate the alignment problem

Drop the subscript $w$. Let $l,r$ count successes of the two negative blocks and $u,v$ those of the two positive blocks. Let $B,C$ count the actual intersections within the negative and positive halves. Let $U,V$ be independent overlaps with the hypergeometric laws of $(l,r)$ and $(u,v)$ on $A$ rows. Set

$$
 H(i,j)=\binom{A-i}{j}/\binom{A}{j}.
$$

This is symmetric and decreasing in either argument. It is the chance that two uniform independent subsets of sizes $i,j$ miss each other. In particular $p_{\mathcal P,w}=\mathbb E H(U,V)$ because each intersection is uniform conditional on its size. Write

$$
 \begin{aligned}
 D_0&=\mathbf1_{X=0}-H(B,C),\\
 D_-&=H(B,C)-\mathbb E H(U,C),\\
 D_+&=\mathbb E H(U,C)-\mathbb E H(U,V).
 \end{aligned}
$$

The expectation signs here average the artificial draws only. The first score is [the direct sign swap](halfswap.md). The second is (2) for the negative blocks with $f(i)=H(i,C)$. The third uses the positive blocks with $f(j)=\mathbb E H(U,j)$. Adding one point to an avoided set changes its avoidance probability by at most the inclusion probability of that point. Thus each weight is bounded respectively by $1/A$, $C/A^2$, and $\mathbb E U/A^2=lr/A^3$. Use zero scores when $A=0$.

Put $D_w=D_0+D_-+D_+$. The exact identity and its analytic consequence are

$$
 \mathbf1_{X=0}=p_{\mathcal P,w}+D_w,\qquad
 \mathbb E_h|D_x-D_z|=o(1). \tag{3}
$$

The second follows from (1), even if the individual scores change. This puts all ten genuine readings into a **signed alignment statistic stable across the two screens**. Stability is an assertion about the sum. It gives no cancellation of the sum itself.

The ten-position law is equivalent, for every fixed $t>0$, to

$$
 \mathbb E_h\left[D_w+\exp\left(-s\prod_{J\in\mathcal P}D_{J,z}\right)-e^{-s}\right]\to0 .
$$

One sufficient route would prove the means and second moments of each of the four $D_{J,z}$ tend to one, followed by $\mathbb E_h D_w\to0$. Both steps remain open. Separately estimating all three swap scores is optional. The competitors counted by the first score still involve all ten primes.

[Lean](../../lean/BlockBalance.lean) verifies the rate identity, maximum argument under its adjacent balance and ordering hypotheses, weight scaling and telescoping with integer inputs. [Run record](../../lean/records/blockbalance.txt). The [finite replay](../halves/parts.py) checks (2) in rational arithmetic for all feasible sizes through $A=12$ and every avoidance count. It also cross-checks the nested expectations on twelve fresh boxes. The split inside each sign was exploratory. See [the results](../halves/README.md).
