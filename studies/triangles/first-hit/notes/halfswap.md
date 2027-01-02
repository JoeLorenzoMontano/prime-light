# A swap test for the last two groups of five

**Finite identity and conditional reduction.** Divide the ten columns into five negative and five positive signs of $r$. This preserves all dependencies inside each half. The remaining alignment problem has an exact formulation using two marked rows and a weight unchanged by swapping their right halves. The required cancellation on prime scales is open.

## 1. The two marked rows

On one scale let $A$ be the number of eligible screened rows. Put a left flag on a row if all five negative positions are prime, and a right flag if all five positive positions are prime. Let $B,C$ be the respective flag totals and $X$ the actual number of doubly flagged rows.

Keep the left side fixed and permute the right rows uniformly as whole blocks. The resulting number $Z$ of complete rows has probabilities

$$
 \pi_j=\frac{\binom{B}{j}\binom{A-B}{C-j}}{\binom{A}{C}},
 \qquad p_0=\pi_0.
$$

For each unordered pair carrying exactly one left flag and one right flag, score $+1$ if they fall on different rows and $-1$ if they fall on the same row. Count the double successes **outside** that pair, calling the result $k$. Swapping the right sides reverses the score while keeping $A,B,C,k$ fixed.

Let $m=\min(B,C)$. Use the following counts and weights for $B+C\le A$.

$$
 b_j=(B-j)(C-j),\quad d_j=j(A-B-C+j),\quad
 q_k=\frac{p_0\Pr(Z>k)}{\pi_k b_k}\quad(0\le k<m),\quad q_m=0.
$$

Keep the same pair counts and use zero weights when $B+C>A$, since then the actual and shuffled boxes are always covered. Write $D$ for the sum of scores multiplied by $q_k$. For every matrix,

$$
 \boxed{\mathbf1_{X=0}-p_0=D=b_X q_X-d_X q_{X-1}.} \tag{1}
$$

Omit terms with zero multipliers. Indeed there are $b_X$ ways to choose a left-only and a right-only row, and $d_X$ ways to choose a doubly flagged and a blank row. In the first case $k=X$, in the second $k=X-1$. For $B+C\le A$ the binomial formula gives $\pi_{j-1} b_{j-1}=\pi_j d_j$ for $1\le j\le m$. Substituting in the right side of (1) gives $-p_0$ when $X>0$ and $1-p_0$ when $X=0$. Empty halves also give (1) immediately.

## 2. Controlling the dependence on other hits

The total positive and negative weights **separately** are at most one on each scale. Indeed the ratios $\pi_{j+1}/\pi_j=b_j/d_{j+1}$ decrease, hence $\pi_{k+j}/\pi_k\le\pi_j/p_0$ for $j\ge1$ whenever $p_0>0$. Summing proves $b_k q_k\le 1-p_0$, and (1) gives the negative bound. Also $0\le q_k\le 1/[A(k+1)]$ for $A>0$. To see this, expand

$$
 q_k=\frac{p_0}{d_{k+1}}\left(1+\frac{b_{k+1}}{d_{k+2}}+
 \frac{b_{k+1} b_{k+2}}{d_{k+2}d_{k+3}}+\cdots\right).
$$

For $k<m$ the bracket is at most the bracket at zero and $d_{k+1}\ge(k+1)d_1$. Now $q_0=(1-p_0)/(BC)\le1/A$ if both halves are nonempty, by $\Pr(Z>0)\le\mathbb E Z=BC/A$.

Retain only pairs with $k<K$ for an integer $K\ge1$, calling this signed sum $D_K$. The exact remainder is

$$
 D-D_K=\mathbf1_{X=K} b_K q_K-\mathbf1_{X>K}p_0,
 \qquad |D-D_K|\le\mathbf1_{X\ge K}. \tag{2}
$$

Take $b_K q_K=0$ for $K>m$. This is an error bound after **signed** aggregation. Testing if a pair contributes can stop once $K$ other hits are found. Certifying fewer may require the entire box.

In the [prime experiment](../README.md#definition-and-conjecture) with $q=2$ and fixed $t>0$, either screen in the [column draft](cycles.md#1-statement-for-genuine-prime-steps) preserves every hit for sufficiently large $S$. The [upper sieve](../prior/RADIUS.md#2-a-bound-for-multiple-successes) gives $\mathbb E X^j\ll_{j,t}1$ for each fixed positive integer $j$, by expressing ordinary powers in terms of factorial moments. Thus (2) costs at most $O_{j,t}(K^{-j})$ on average, with no hypothesis on the five-position counts. In particular

$$
 \mathbb E_h[\mathbf1_{X=0}-p_0]=o(1)
 \quad\Longleftrightarrow\quad
 \lim_{K\to\infty}\limsup_{S\to\infty}|\mathbb E_h D_K|=0.
$$

A sufficient, possibly stronger condition is cancellation for each fixed value of $k$. The displayed criterion allows cancellation between different values.

## 3. An alternative using random inspection

Put $\lambda=BC/A$, with zero for $A=0$. Replace $q_k$ by $J_k(\lambda)/A$, where

$$
 J_k(u)=\int_0^1 v^k e^{-uv}\,dv.
$$

This is a bounded test. Choose $v$ uniformly in $[0,1]$, independently inspect each other row with probability $1-v$, and keep the score only if none inspected is a hit. Multiply by $e^{-\lambda v}/A$. The expected weight is the specified integral divided by $A$.

Call the new signed sum $D^*$. For $A>0$ integration by parts gives $\lambda J_X-XJ_{X-1}=\mathbf1_{X=0}-e^{-\lambda}$. Expansion of $b_X,d_X$ now gives

$$
 D^*=\mathbf1_{X=0}-e^{-\lambda}
 +\frac{X(B+C-X)}{A}\big(J_{X-1}-J_X\big). \tag{3}
$$

The correction is zero at $X=0$. Otherwise $0\le X(J_{X-1}-J_X)\le1/(X+1)$ by integrating $Xv^{X-1}(1-v)$. In particular the correction lies in $[0,(B+C)/(2A)]$. Under the block shuffle the signed sum has expectation zero since each marked swap preserves its weight and reverses its score. Therefore $e^{-\lambda}-p_0$ lies in the same interval. Subtraction yields

$$
 |D-D^*|\le (B+C)/(2A).
$$

For $A=0$ both sums and the bound are taken as zero.

[Lean](../../lean/HalfSwap.lean) checks the scaled balance algebra in (1) given the adjacent-mass and weight recursions, and the polynomial rearrangement in (3) for integer inputs. [Run record](../../lean/records/halfswap.txt). The counting, integral calculations and asymptotic estimates are separate.

## 4. What this gives on genuine prime steps

Use $L=\log S^2$, $R=\lfloor tL^5\rfloor$, $s=2C_{10}t^2$ and the [screen notation](cycles.md#1-statement-for-genuine-prime-steps). For $w=z,x$ let $N_w=n_R V(w)$ and $T_w=N_w\theta_w^5$. The [screen concentration argument](columns.md#2-changing-the-screen-on-genuine-prime-steps) gives $A/N_w\to1$ in probability. Also

$$
 \mathbb E_h(B+C)\ll T_w\asymp n_R d_w^5/L^5 .
$$

Indeed for a fixed start, sieve the step and the five prime readings through $S^{1/10}$, the other five readings through $w$. At the regular split primes off the exceptional product there are eleven excluded roots per field through $w$ and six above. The [tuple sieve](../prior/RADIUS.md#4-step-counts-for-a-fixed-tuple) uses a fixed power of $S$ in the denominator estimate, which eventually exceeds $w$. The resulting upper bound in unconditioned steps is $O(W(\Delta)d_w^5/L^6)$. Divide by prime-step density of order $1/L$ and sum using the [bounded average of the exceptional product](../prior/RADIUS.md#3-uniform-bounds-on-exceptional-prime-factors). The same argument applies to either half.

Since $B,C\le A$ and $\theta_w\to0$, the two signed tests have $\mathbb E_h|D-D^*|=o(1)$ and $\mathbb E_h|e^{-\lambda}-p_0|=o(1)$. At $z$ both errors are $O(\theta_z^5)=L^{-5+o(1)}$. Indeed tiling by the product modulus $L^{o(1)}$ gives $A\sim N_z$ uniformly. For each fixed step the norm equalities cost $O(R)$ starts by slicing the nonzero coordinate polynomials, negligible against $N_z$.

Thus one sufficient route to the ten-prime law is to prove, for every fixed $t>0$,

* $\mathbb E_h e^{-BC/A}\to e^{-s}$, a question about the sizes of the two five-position sets,
* $\lim_{K\to\infty}\limsup_{S\to\infty}|\mathbb E_h D_K|=0$, a question about their alignment.

For the first condition, $B/T_w,C/T_w\to1$ in probability would suffice since $T_w^2/N_w\to s$. Both conditions remain open. The second still includes a genuine ten-prime test whenever a marked pair is aligned. Bounded weights and the tail estimate do not imply mean cancellation.

## 5. Retrospective replay

Using the [4,096 archived boxes](../columns/README.md), the sign halves passed at 47,163 and 47,249 rows respectively. Under the block shuffle the expected coverage was 2,310.97 boxes against 2,285 found. The observed excess of empty boxes over the reference expectation is the sum in (1). These are totals over the sample.

| Other hits on the scale | Split weight | Aligned weight | Signed difference |
|---|---:|---:|---:|
| 0 | 927.363 | 917.154 | +10.209 |
| 1 | 285.352 | 270.414 | +14.939 |
| 2 or more | 72.382 | 71.560 | +0.822 |
| Total | 1,285.097 | 1,259.127 | +25.969 |

A Poisson variable at each block mean predicts only 2,209.92 covered scales. The finite correction matters here. The cube-root screen in this replay lies outside the mathematical cutoff range. This exploratory decomposition reuses previous data and was selected after the original test.

[Checker](../checks/check_halfswap.py) · [Results](../checks/check_halfswap.txt). Run with the trace produced in the [column replay](../columns/replay.sh). The checker uses rational weights for (1) and (2) and a positive numerical series for (3). It also checks every feasible $(A,B,C,X)$ through $A=20$.
