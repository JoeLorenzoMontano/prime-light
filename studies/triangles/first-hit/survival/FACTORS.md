# How few prime factors can we allow at the predicted radius?

**Analytic draft for review.** The argument uses established distribution theorems and the earlier arithmetic estimates identified below. It assumes no prime-tuple conjecture. Lean has not verified the analytic argument. The computation checks rational bounds on its constants. Every step norm is prime, but all ten readings could be composite.

## 1. Statement and meaning

Choose a prime $h\equiv1\bmod 6$ uniformly from $S^2<h\le4S^2$. Use $\delta=\sqrt{-3}$, $H=c+d\delta$ with $c,d>0$ and $N(H)=c^2+3d^2=h$. For integer $Z=a+b\delta$, $0<a\le R$, $|b|\le R$, use all ten readings

$$
 N(mZ+r\delta H),\qquad (m,r)=(1,\pm1),(5,\pm1),(5,\pm3),(25,\pm1),(25,\pm3).
$$

Set $N_*=60$, $y=S^{1/N_*}$, $R=\lfloor tL_y^5\rfloor$, $\mu=2C_{10}t^2$. Use the [local normalizations](../prior/RADIUS.md) with $\mathcal O=\mathbb Z[(1+\delta)/2]$,

$$
 \rho=\frac{\pi}{3\sqrt3},\quad t_p=\frac{p^2}{|(\mathcal O/p\mathcal O)^\times|},
 \quad L_y=\rho^{-1}\prod_{p\le y}t_p\asymp\log y,\qquad
 C_{10}=\rho^{-10}\prod_p t_p^{10}v_p>0.
$$

Here $v_p$ is the fraction of starts modulo $p$ avoiding zero in every norm for $H=1$. Let $A$ count starts with ten distinct squarefree readings, all different from $h$ and free of rational prime factors through $y$. Let $Y_b$ count the subset with at most $b$ prime factors in **each** reading.

The following are downward-rounded lower bounds. The middle column applies to every fixed $t>0$. The last uses $t=\sqrt{1000/(2C_{10})}$.

| Cap $b$ | $\liminf \mathbb E Y_b/\mu$ | $\liminf\Pr(Y_b>0)$ at $\mu=1000$ |
|---:|---:|---:|
| 9 | 0.1028 | 0.071 |
| 10 | 0.6122 | 0.580 |
| 11 | 0.8447 | 0.813 |
| 12 | 0.9419 | 0.910 |

In particular, the median first radius for the cap-ten **restricted test** has order $(\log h)^5$. The upper direction follows from the last column. For small enough fixed $t$, the upper mean bound on $A$ below gives coverage below half. This also bounds the chance of a genuine hit at the small radius, since all genuine hits pass these restrictions eventually. In the other direction, even a large lower bound for $Y_b$ gives **no** positive lower bound for genuine primes. There is no effective starting shell here.

This changes both the cutoff and the goal of the previous [23-factor approximation](../notes/adaptive.md). We seek a median bound with fewer factors. We do not obtain that study's precision for the empty fraction.

## 2. Arithmetic inputs and two moments before the factor cap

Use the reduction in [BOUNDED_FACTORS §§2–4](../prior/BOUNDED_FACTORS.md) and [RADIUS §§2–5](../prior/RADIUS.md). Here are the inputs used and the support needed for this cutoff.

* Symmetrize over $\pm H,\pm\bar H$. The counts are invariant by sign symmetry of $r$ and reflection of $b$. For each fixed ordered tuple of $j=1,2$ distinct starts let $W$ be its probability of passing the prime ideal tests through ideal norm $y$ with independent uniform units at each ideal, and the exact tests at 2 and 3. The sum of $W$ over tuples tends to $\mu^j$, including the negligible contribution of shared centers.
* The [prime-element distribution estimate, Pollack Lemma 2.3](https://www.pollack-math.net/titchmarsh-final.pdf#page=4), in the weighted form (1) of BOUNDED_FACTORS, transfers sums over squarefree ideals coprime to 6 of norm up to $S^{0.995}$. The absolute coefficient sum of unit classes for a given ideal $\mathfrak d$ may be bounded by $K^{\omega(\mathfrak d)}$ times a fixed power of $\log S$. The error is smaller than every inverse power of $\log S$, so summing over the box is harmless.
* Restoring inert primes $\sqrt y<p\le y$ costs $o(1)$ in these moments by the single-ideal estimate, since $y^2<S^{0.995}$ and $\sum_{p>\sqrt y}1/p^2=O(y^{-1/2})$. Excluding repeated factors above $y$ costs $O((\log S)/y)$ per tuple by lattice packing in classes of ideal norm $p^2$. Excluding equal readings within a start costs $O((\log S)/S)$ per tuple by slicing a nonzero quadratic difference. All readings exceed $h$ and are at most $144S^2$ eventually.

For completeness, take the [centered square](../notes/void.md#2-a-square-with-a-smooth-cutoff) with $m=10j$. Enforce the fixed small ideals exactly. For each remaining prime ideal of norm $q_i\le y$ let $I_i$ indicate failure and let $b_i=\mathbb E_0 I_i\le m/(q_i-1)\le1/2$ in the independent model, by increasing the fixed small threshold. Set

$$
 f_i=(b_i-I_i)/(1-b_i),\quad w_i=b_i/(1-b_i),\quad s_i=\log_y q_i,\quad
 T=\sum_i s_i I_i,\quad W_0=\prod_i(1-b_i).
$$

For a subset $B$, use products $f_B,w_B$ and sum $s_B$. For $0\le a\le1$, $a(0)=1$, supported on $[0,u]$, put

$$
 G=\sum_B a(s_B)w_B=\mathbb E_0 a(T)/W_0,\qquad
 U=\left(\sum_B a(s_B)f_B/G\right)^2 .
$$

The pass indicator lies between $(1-\sum I_i)U$ and $U$. Multiply both by the exact fixed tests. Orthogonality gives $\mathbb E_0 U/W_0=\mathbb E_0[a(T)^2]/(\mathbb E_0 a(T))^2$ before the fixed tests. A hard cutoff $a=\mathbf1_{[0,u]}$ gives the upper ratio $1/\Pr_0(T\le u)$. For the lower estimate use $u=29$ and $a(s)=\min(1,(29-s)_+)$ on $s\ge0$. On $I_i=1$, $f_i=-1$, so

$$
 \mathbb E_0[I_i U]=b_iG^{-2}\sum_{B\not\ni i}
               (a(s_B)-a(s_B+s_i))^2 w_B.
$$

The difference vanishes below 27 and has absolute value at most $s_i$. If $p=\Pr_0(T\ge27)$, then the sum of these expectations divided by $W_0$ is at most $p\sum_i b_i s_i^2/(1-p)^2$. Also $\mathbb E_0 U/W_0\ge1$ by Cauchy–Schwarz.

The smooth lower bound uses norm at most a fixed constant times $y^{2\cdot29+1}$ and the hard pair bound uses $u=29.5$. Both exponents give $59/60<0.995$ in powers of $S$. To see the coefficient bound, expand each normalized sum in products of $I_i$. At a support $B$ the coefficient in absolute value is at most $\prod_{i\in B}(1-b_i)^{-1}$ since the sum of the other $w$-products with the cutoff is at most $G$ by monotonicity. Squaring takes unions, with at most $3^{|B|}$ possible assignments. An additional $I_i$ must belong to the final support. Each ideal allows at most $m$ failed classes. These costs fit the weighted transfer.

## 3. A computable uniform tail bound

Let $T_m$ be the sum of the points of a Poisson process on $(0,1]$ with intensity $m\,dx/x$ and let $F_m$ be its distribution function. This is a tool for bounding a sieve constant. There is no assumption of Poisson statistics for genuine hits. Uniformly in tuples at each fixed threshold $u$,

$$
 \sum_i b_i s_i^2\le m/2+o(1),\qquad
 \Pr_0(T\ge u)\le 1-F_m(u)+o(1).
$$

Indeed, couple $I_i$ to the indicator that an independent Poisson variable of mean $-\log(1-b_i)$ is positive. Dominate that variable by one of mean $-\log(1-m/(q_i-1))=m/(q_i-1)+O_m(q_i^{-2})$. For the resulting weighted sum the log moment generating function at fixed real $z$ tends to

$$
 m\int_0^1(e^{zx}-1)\frac{dx}{x}.
$$

This follows from the [split-prime reciprocal sum, Williams Theorem 1](https://people.math.carleton.ca/~williams/papers/pdf/057.pdf) applied on fixed subintervals away from zero. Each split prime contributes twice. The part $s_i\le\epsilon$ is $O_{m,z}(\epsilon)$ by $\sum_{p\le x}\log p/p\ll\log x$. The inert and quadratic-error terms vanish by dominated convergence. With $x^2$ in place of $e^{zx}-1$ this gives the first bound. The limiting transform is that of $T_m$ by independence on disjoint intervals and truncation at zero. The sum is almost surely finite since its mean is $m$. Convergence in distribution gives the second bound at continuity points.

On the negative logarithmic axis the process has constant rate $m$. Its first point has exponential waiting time, followed by an independent copy starting there. Consequently

$$
 T_m\ \overset{d}{=}\ V^{1/m}(1+T_m'),\qquad
 F_m(t)=\mathbb E\min\{1,(t/(1+T_m'))^m\}
$$

for $t\ge0$, with $V$ uniform on $[0,1]$ and $T_m'$ an independent copy. This proves continuity and gives a rational recursion.

[budget.py](budget.py) starts with $F_m(50)\ge1-10^{-10}$ for $m=10,20$. Exponential Markov at $z=1$ gives the tail bound $\exp(-50+m\sum_{k\ge1}1/(k\,k!))$. After term 25, $2/26!$ bounds the remainder. A finite positive Taylor sum for the reciprocal verifies the strict inequality. Use grid $i/128$ through 50. Put each increment of the current lower distribution at its right grid endpoint, with missing mass at infinity. This random variable stochastically dominates $T_m$. Applying the decreasing integrand above to that variable gives a fresh lower bound, with multiplier $\min(1,(i/(128+j))^m)$ for mass at $j/128$. Round downward, take the maximum with the prior bound and enforce monotonicity by prefix maxima. Each step is valid separately, so 210 iterations require no convergence assumption. The suffix sums in the code round down before the final division as well.

Let $P_0=1-999999998678587494/10^{18}$ and $B_2=10^{18}/996973967376421665$ from the grid at 27 for $m=10$ and 29.5 for $m=20$, respectively. Set $e_-=5P_0/(1-P_0)^2$, $e_+=(1-P_0)^{-2}-1$. Combining §§2–3 and summing over tuples gives

$$
 1-e_-\le\liminf\frac{\mathbb E A}{\mu}
 \le\limsup\frac{\mathbb E A}{\mu}\le1+e_+,\qquad
 \limsup\frac{\mathbb E[A(A-1)]}{\mu^2}\le B_2.
$$

## 4. Deleting starts with too many factors

Put $n=b+1$. In a reading of a row counted by $A$ with at least $n$ factors, mark any $n$ of them. Each is split, giving one distinct prime ideal divisor of the argument of that reading, since the norm is squarefree and all factors exceed $y$. A prime ideal of norm $q>y$ has integer index $i=\lfloor g\log_y q\rfloor$, where $g=8$. Thus $i\ge g$. The sum of the marked indices is eventually at most $2N_*g$ by integrality and the bound $144S^2$.

Here is a recursion bounding the indicator of excess by a weighted sum on ordered lists of distinct large divisors. Set
$$
 u_{\min}=6,\qquad M=(N_*-1-2u_{\min})g=376,\qquad D=2N_*g-M=584.
$$
After selecting $d$ divisors let $j=M-\sum i$ be the remaining budget and $r=n-d$. The initial state is $(n,M)$. Maintain $j\ge d$. As long as we choose from the marked $n$, their remaining indices sum to at most $D+j$.

* **Stop.** Assign the current list weight one before multiplying by previous branch weights. Use the hard upper square at $u=u_{\min}+(j-d)/(2g)$ for the small tests. The logarithm base $y$ of the selected product is at most $(M-j+d)/g$, so the total support exponent including $2u$ is at most 59. Its limiting relative cost apart from the selected divisors is bounded by $1/F_{10}(u)$.
* **Continue.** When $r>0$, choose an integer $g<v\le j-d$ with $rv>D+j$. For **each** unused split prime ideal divisor of index $i<v$, multiply its branch by $(v-i)/(rv-D-j)$ and recurse at $(r-1,j-i)$. The child satisfies $j-i\ge d+1$. Among the remaining marked divisors, $\sum(v-i)_+\ge rv-D-j$. Induction therefore gives total weight at least one on every excessive reading, even when some lists stop early. Branches outside the marked set add nonnegative weight.

To bound the average, now sum over all possible lists with the corresponding divisibility indicators. Each selected ideal fixes at most one unit class and is disjoint from the small tests. The sum of $1/(q-1)$ over split ideals of index $i$ tends to $\log((i+1)/i)$ by the reciprocal sum. Dropping distinctness only in this positive numerical upper bound, define the cost $C_r(j)$ as the smaller of the stop cost and all allowed values of

$$
 \frac{\displaystyle\sum_{i=g}^{v-1}
  \log((i+1)/i)(v-i) C_{r-1}(j-i)}
 {rv-D-j}.
$$

For $r=0$ only stopping is available. Use the grid lower bounds for $F_{10}$, with $u$ on the grid. In the code use
$$
 \log((i+1)/i)\le\frac{2}{2i+1}\left(1+\frac{1}{12i(i+1)}\right)
$$
by summing the series for twice the inverse hyperbolic tangent at $1/(2i+1)$ with denominators at least three after the first term. Round costs and logarithm bounds upward in multiples of $10^{-18}$, then minimize, taking the first minimum if tied. This defines a fixed policy independent of the scale and the actual prime factors. Two running sums evaluate all thresholds in a state.

For the transfer, the large-ideal part of a modulus is recovered by its norms above $y$. There are at most $n!$ orderings, and all branch multipliers are bounded constants. The small-ideal expansion obeys the coefficient estimate of §2 uniformly in the terminal $u$. The full modulus is squarefree and stays within the stated support including the fixed small tests for large $S$. Thus the independent upper estimates transfer with negligible total additive error. There are finitely many index states and the tail estimates are uniform. Summing over the ten choices of reading gives
$$
 \limsup \mathbb E(A-Y_b)/\mu\le 10C_n(M).
$$

## 5. Coverage without a pair estimate for the deleted rows

Write $l_b=1-e_--10C_n(M)$ using the upward-rounded cost. We have $\liminf \mathbb E Y_b/\mu\ge l_b$. Moreover
$$
 \limsup \mathbb E[(A/\mu-1)^2]\le
 w=B_2-1+2e_-+(1+e_+)/\mu .
$$
Pointwise, $Y_b\le \mu\mathbf1_{Y_b>0}+(A-\mu)_+$. Use $x_+=(|x|+x)/2$ and Cauchy–Schwarz to get
$$
 \liminf\Pr(Y_b>0)\ge l_b-\tfrac12(\sqrt w+e_+).
$$

The [record](budget.txt) prints approximate intermediate decimals. For each coverage floor $k/1000$ the script checks $2(l_b-k/1000)-e_+\ge0$ and that its square is at least $w$ using exact fractions. The table rounds the mean floors down. Nothing in this calculation extrapolates the finite searches to larger shells.
