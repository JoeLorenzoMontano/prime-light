# Keeping four to nine primes while testing many ranges of divisors

**Analytic draft for review.** At the original radius we can require four through nine genuine prime readings in one row on a genuine prime step and estimate the effect of additional divisor screens on the remaining positions **on average over the choice of screen**. We use two starts at a time and a common upper weight. We retain the unknown count of the original prime combinations. The estimate is additive on the natural scale and gives no lower bound for those counts.

## 1. Statement

Use the [ten readings](../README.md#definition-and-conjecture), $L=\log S^2$, $R=\lfloor t L^5\rfloor$ for fixed $t>0$ and $n_R=R(2R+1)$. Take $h$ uniformly among eligible primes in $(S^2,4S^2]$ with positive representative $H$. Fix $0<\alpha<1$. Choose $d$ positions $J$ with $1\le d\le9$, leaving $r=10-d$ positions. At every start $Z$ require all positions in $J$ to be prime and all remaining positions to have no prime divisor through $x=\exp(L^\alpha)$. Keep the original geometric exclusions. Let $C$ count these starts. We can give each such start a real weight in $[-1,1]$ depending arbitrarily on $H,Z$ and use weighted counts throughout. Choose the weights once for all tests.

Use [the usual normalizations](cycles.md#1-statement-for-genuine-prime-steps) and put

$$
 M=n_R V(x)\theta_x^d\asymp_t \frac{n_R}{L^d(\log x)^r}
 \asymp_t L^{r(1-\alpha)}.
$$

Set $Y=\exp(L/(\log L)^2)$ and $w_j=x^{2^j}$. Let $m$ be the largest $j$ with $w_j\le Y$, so $m\sim(1-\alpha)\log_2 L$. Window $j$ is $(w_{j-1},w_j]$. Each one ends at the square of its lower endpoint. For $A\subseteq\{1,\ldots,m\}$ additionally exclude prime divisors in all selected windows, on all $r$ remaining positions. Call the resulting count $C_A$. Unselected windows have **no** additional restriction. Define

$$
 p_j=(d_{w_j}/d_{w_{j-1}})^r,\qquad p_A=\prod_{j\in A}p_j,\qquad
 D_A=\frac{C_A/p_A-C}{M},
$$

where $d_v$ is the product of local unit fractions through $v$. Uniformly $p_j=2^{-r}(1+o(1))$ by the [local product estimate](divisors.md). No fitted frequencies enter.

**Single windows.** We obtain

$$
 \boxed{\displaystyle\sum_{j=1}^m\mathbb E_h D_{\{j\}}^2\ll1.} \tag{1}
$$

Thus at most $O(\delta^{-2})$ windows have root mean square error over the steps exceeding $\delta>0$, even as the number of windows diverges. For $d=4$ the reference retention factor in this comparison tends to $1/64$, since six positions have to survive the added test. This does not say that the first window, or any given window, is free of bias. A [separate argument](late_windows.md) extends (1) to windows ending at fixed powers of $S$.

**Multiple windows.** For $A$ a uniform $b$-subset, $1\le b\le\sqrt m$,

$$
 \boxed{\displaystyle \mathbb E_{A,h}D_A^2\ll b^2/m.} \tag{2}
$$

For a uniform consecutive run of $b$ windows, $1\le b\le m/2$, we obtain

$$
 \mathbb E_{A,h}D_A^2\ll 2^{rb}/m + K^{2b}/\sqrt M \tag{3}
$$

with a fixed $K$ depending only on $r$. Thus the comparison holds with vanishing mean square error for almost all runs when $2^{rb}=o(m)$. Such a run is a single interval $(w_i,w_i^{2^b}]$. In (2) we can let $b=o(\sqrt m)$ diverge even though the nominal fraction retained then tends to zero.

Constants can depend on $t,\alpha$ and the forms. The conclusions hold simultaneously for the finitely many choices of $J$ by summation. They do not allow choosing row weights after seeing $A$. The full prefix from $x$ to $w_m$, and the replacement of a divisor screen by primality, remain open.

## 2. A finite estimate for testing the same rows repeatedly

Let $\mu$ be a finite measure on rows with total mass $T$, and $|f|\le1$. Use a probability distribution on tests $A$ and real functions $g_A$ of the row. Set

$$
 D_A=\int f g_A\,d\mu,\qquad
 \int g_Ag_B\,d\mu=T P_{AB}+E_{AB}
$$

for a symmetric nonnegative matrix $P$. If independent $A,B$ satisfy $\sup_A\mathbb E_B P_{AB}\le\kappa$ on their support, then

$$
 \mathbb E_A D_A^2\le T^2\kappa + T\left(\mathbb E_{A,B} E_{AB}^2\right)^{1/2}. \tag{4}
$$

Indeed write $D=\mathbb E_A D_A^2=\int f\mathbb E_A D_A g_A\,d\mu$. Cauchy–Schwarz and expansion give $D^2\le T\mathbb E_{A,B} D_A D_B(T P_{AB}+E_{AB})$. For the first term use $2D_A D_B\le D_A^2+D_B^2$ and symmetry. For the second use Cauchy–Schwarz and independence. Both bounds have a factor $D$, giving (4) including the case $D=0$.

In our application $g_A$ is the indicator of passing the additional tests divided by $p_A$, minus one. If the windows have independent survival bits with probabilities $p_j$, their centered product mean is

$$
 P_{AB}=1/p_{A\cap B}-1.
$$

The arithmetic will approximate this matrix under **upper weights** only. The selector $f$ can encode every one of the genuine prime requirements.

## 3. Upper weights on the original grid

Write $\delta_0=\sqrt{-3}$, $\mathcal R=\mathbb Z[\delta_0]$, $E_i=m_i Z+r_i\delta_0 H$. First average over all lattice steps in the annulus, denoted by $\mathbb E_0$. Use a nonnegative weight $\nu(D)$ on a lattice element $D$ that equals one for every prime norm of size comparable to $S^2$. All labels here have that size in order of magnitude.

Take $P=S^{1/10000}$. Require that $N(D)$ have no prime divisor through $Y$. For split rational primes between $Y$ and $P$ use blocks

$$
 I_i=(P^{2^{-i-1}},P^{2^{-i}}]\cap(Y,P],\qquad i\ge0.
$$

Let $N_i(D)$ count primes in this block dividing $N(D)$. Multiply the first indicator by the product over nonempty blocks of

$$
 U_i(N_i(D))=\sum_{j=0}^{2(i+1)}(-1)^j\binom{N_i(D)}j .
$$

At zero this is one. At positive $N$ it equals $\binom{N-1}{2(i+1)}$ with the usual zero convention. In particular the weight is nonnegative and supported on the $Y$ screen. Its expanded products of divisors have size at most $P^8$ since $\sum_{i\ge0} 2(i+1)2^{-i}=8$.

For each row put

$$
 Q_Z=\mathbf1_{\rm geometric}
 \prod_{i\in J}\nu(E_i)\prod_{i\notin J}\mathbf1_{E_i\text{ screened through }x}.
$$

On an actual prime step take $\mu(Z)=Q_Z/M$. Let $f$ be the prescribed weight on rows prime at $J$ and zero otherwise. Then $\int f\,d\mu=C/M$ exactly. For any nonnegative statistic on positive prime steps,

$$
 \mathbb E_h F \ll L\,\mathbb E_0 \nu(H)F . \tag{5}
$$

Extend $F$ to the full annulus nonnegatively. This uses the prime number theorem in the split progression and the fact that each such prime has a positive representative. We apply (5) to a squared discrepancy, preserving its internal signs.

## 4. Uniform comparison with independent residues

We need at most two starts at a time, allowing a repeated start. Include the step weight $\nu(H)$. Impose any of the extra windows on the remaining positions of either start. In this product initially omit geometric exclusions. Uniformly in the choices, replace the $H$ average by independent uniform residues of $H$ at the rational primes, with absolute error $O_D(L^{-D})$ for every fixed $D$. Here is the justification.

* Through $Y$, at each prime take the union of forbidden roots among the active labels. Outside finitely many primes there are at most 21 per field component. The forbidden fraction is $O(1/p)$, including inert primes where it is $O(1/p^2)$. Its sum over the primes is $O(\log L)$ by Mertens' estimate. Use inclusion-exclusion through consecutive even and odd orders with larger order $k=2\lceil C_D\log L\rceil$. The difference of the two expectations under independent residues is at most $(C\log L)^k/k!$, smaller than $L^{-D}$ by choosing $C_D$ large enough. The modulus of a term is at most $Y^k=S^{o(1)}$. This argument treats the union at one rational prime as a single event and permits arbitrary inactive labels.
* Multiply the two inequalities by the nonnegative product of the high weights. The high factors use disjoint primes from the low ones. On independent residues their joint expectation is bounded as shown below. The full modulus in any term is at most $Y^k P^{8\cdot21}\le S^{0.03}$ eventually. There are at most $S^{0.03+o(1)}$ expanded terms, counting repetitions. Indeed the product of the integer divisors chosen for the different labels is within that budget even before taking an lcm. Each divisor determines its chosen primes in each block. The number of ordered factorizations into a fixed number of parts is subpower.
* A function bounded by one, periodic in both coordinates modulo $D_0$, has error $O(D_0/S)$ in annulus averages by tiling. Thus the total lattice error is bounded by a negative power of $S$. Geometric exclusions for each fixed nonzero start cost $O(S)$ points by [polynomial slicing](cycles.md#2-two-prime-endpoints). Absolute values of expanded weights cost at most the term count, so these exclusions are negligible.

For the high expectation bound, in a single high block let $N$ count primes dividing **any** active high label. This is a sum of independent indicators with bounded mean. The chance $P_0$ of $N=0$ is bounded below by a fixed positive constant. When $1\le N\le2(i+1)$ the entire weight product vanishes. Otherwise it is at most $2^{21N}$. Thus its expectation lies between $P_0$ and

$$
 P_0+\sum_{j>2(i+1)} 2^{21j}B^j/j!,
$$

by the factorial moment bound for $N$. The relative errors are summable in $i$, uniformly in $S$. Consequently the high product costs at most a constant times the probability of avoiding all tested high primes, **also for repeated labels**. These constants are too large for a practical forecast.

## 5. Controlling the matrix on actual prime steps

For $|A|,|B|\le b$, take $K>2^r$ fixed and large enough that $1/p_i\le K$ eventually. We claim

$$
 \mathbb E_h T^2\ll1,\qquad
 \mathbb E_h E_{AB}^2\ll K^{4b}/M. \tag{6}
$$

Apply (5), expand over two starts and use §4. In the second estimate the row factor is $Q_Z(g_Ag_B-P_{AB})$. Expand its parentheses as a linear combination of a constant and the tests for $A,B,A\cup B$. The sum of absolute coefficients is $O(K^{2b})$. All factors, the number of pairs and the normalization are bounded by fixed powers of $L$, so the arbitrary savings in §4 suffice.

For the first bound call two starts separated if their ten [reading centers](../prior/RADIUS.md#2-a-bound-for-multiple-successes) are disjoint. At a regular split prime not dividing a cleared center difference norm, each active center and the step exclude one distinct value in each of the two fields. At inert primes the omitted costs are bounded by a convergent product. At exceptional primes use the [exceptional factor](../prior/RADIUS.md#3-uniform-bounds-on-exceptional-prime-factors) $W(\Delta)$ including the step. By §4 and the [split-prime Mertens estimate](https://people.math.carleton.ca/~williams/papers/pdf/057.pdf), the independent expectation of $\nu(H)Q_Z Q_{Z'}$ for a separated pair is at most

$$
 O\left(\frac{W(\Delta)}L \left[\frac1{L^d(\log x)^r}\right]^2\right).
$$

Indeed every prime-designated label has cutoff $P$ at split primes, with $\log P\asymp L$, and each other reading has cutoff $x$. The exceptional factor sums to $O(n_R^2)$ over separated pairs.

Pairs sharing any center have $O(n_R)$ choices, since each equality fixes the ratio of the starts from a fixed finite list. In the independent model the high product is bounded by a constant times joint survival, so for an upper bound keep only the first row's survival conditions. This gives $O(W(\Delta_Z)/(L^{d+1}(\log x)^r))$ with the exceptional product for just one start. Its sum over first starts costs $O(n_R)$. The two contributions to $\mathbb E_h T^2$ after scaling by $L/M^2$ are $O(1)$ and $O(1/M)$ respectively. For the second estimate of (6) this also bounds the shared-center contribution after multiplying by $O(K^{4b})$.

For separated pairs condition in the independent model on the screenings through $Y$ at the step and prime-designated labels and through $x$ at the other labels. A zero conditional denominator contributes nothing. The high polynomials above $Y$ factor out. Above $x$ all cleared nonzero difference norms are smaller than the tested primes, since they are only $L^{O(1)}$. Thus at a field of size $q$ in a selected window, the chance of avoiding $l$ further distinct centers is $1-l/(q-1-2d)$. This differs from $(1-1/q)^l$ by $O(q^{-2})$. The cost of replacing the products on **any** union of windows is $O(1/x)$. After replacement the two rows have independent reference window bits, so each centered product has mean zero. This bounds the separated contribution by $O(K^{4b}/x)$ after normalization. Since $x$ dominates every power of $L$, (6) follows.

## 6. The choice of tests

Average (4) using (6) and Cauchy–Schwarz. This gives

$$
 \mathbb E_{h,A} D_A^2 \ll \kappa+K^{2b}/\sqrt M . \tag{7}
$$

For a uniform $b$-subset, fix $A$ and set $J'=|A\cap B|$. Then

$$
 \mathbb E_B P_{AB}\le\mathbb E_B K^{J'}-1
 =\sum_{j=1}^b (K-1)^j\binom bj\frac{(b)_j}{(m)_j}
 \le \exp((K-1)b^2/m)-1
$$

using falling factorials. This is $O_K(b^2/m)$ when $b\le\sqrt m$. The second term of (7) decays by a power of $L$ uniformly in this range. This proves (2), including (1) at $b=1$.

If both sets are runs of $b$ consecutive windows, their overlap is another run. An overlap of size $j\ge1$ costs $O(2^{rj})$ by telescoping the $d$ ratios. At most two starting indices give each positive size. Sum the geometric series and divide by $m-b+1$ to obtain (3).

## 7. Why this stops short of the prime law

A fixed number of exceptional windows is invisible to the average. Moreover, almost all windows can look correct separately while requiring all of them together gives a very different answer. On independent reference bits, delete rows passing every test. The change in each one-window survival frequency is at most the probability of that rare intersection, up to the normalization for deletion. The full intersection disappears. This is a limitation of the inference and makes no assertion that primes behave this way.

The proof also needs the same $f$ in every comparison. Even with independent fair bits, selecting exactly the rows that pass the chosen test gives $D_{\{j\}}=1/2$ for every $j$ in the unit-mass model. Then the sum of squares grows like $m/4$. This is why we cannot silently impose all earlier screens on the row selector as the window moves.

[Finite checks and examples](../windows/README.md) cover the transfer inequality, the effect of changing the selector and the distinction between separate tests and a common intersection. The number-theoretic estimates require further review.

## 8. Actual alignment of the remaining positions within a window

Take ordinary unweighted counts. For $C>0$ let $P_{h,j}$ be the empirical distribution on $r$ bits among the $C$ rows, where a bit means that the corresponding remaining position avoids prime factors in window $j$. Let $P_{h,j}^{\otimes}$ denote the product of its **own** one-bit marginals. It gives the expected distribution after shuffling the $r$ columns independently within these same $C$ rows. Use zero for the weighted distance below if $C=0$. Then

$$
 \boxed{\sum_{j=1}^m \mathbb E_h
 \left[\left(\frac{C}{M}\right)^2
 d_{\rm TV}(P_{h,j},P_{h,j}^{\otimes})^2\right]\ll1.} \tag{8}
$$

Indeed apply (1) separately to the event that any specified nonempty subset of the $r$ positions survives the window. The argument is unchanged, with $r$ replaced by the subset size **only in the window probabilities**, retaining the same $M$ and $Q_Z$. Thus the squared deviations for all these probabilities from the independent Bernoulli model with parameter $d_{w_j}/d_{w_{j-1}}$, weighted by $(C/M)^2$, sum to a bounded amount. Each bit-pattern probability is a signed sum of at most $2^r$ such probabilities by inclusion-exclusion, including the constant one. This gives the same bound for the squared total variation distance to the Bernoulli model. For the difference between that model and the product of the empirical marginals, telescope one marginal at a time. The distance is at most the sum of the marginal distances. The triangle inequality proves (8).

In particular let $C_{i,j}$ count the $C$ rows whose position $i$ survives window $j$ and $X_j$ count those whose remaining positions all survive. The predicted intersection size is $C\prod_{i\notin J}(C_{i,j}/C)$, interpreted as zero for $C=0$. Equation (8) yields

$$
 \frac1m\sum_{j=1}^m\mathbb E_h\left[\left(
 \frac{X_j-C\prod_{i\notin J}(C_{i,j}/C)}M\right)^2\right]
 \ll\frac1m ,
$$

where the expectation is over prime steps. If $C\ge cM$ for fixed $c>0$ we can use $C$ itself as denominator inside this restricted expectation at cost $c^{-2}$. We have no estimate here for how often $C\ge cM$. In particular a bounded weighted distance can coexist with very few genuine combinations.

## 9. What Lean checks

For a common selector and a finite list of tests, [WindowGram.lean](../../lean/WindowGram.lean) proves

$$
 \sum_A \langle f,g_A\rangle^2\le K_0\langle f,f\rangle,\qquad
 K_0\ge\max_A\sum_B|\langle g_A,g_B\rangle|,\qquad K_0>0
$$

for counting measure and integer arrays. The proof expands a squared norm and bounds the symmetric quadratic form using $2|a b|\le a^2+b^2$. Integer weights correspond to repeated rows and rational data can be scaled before applying the inequality. The scaling argument and the passage to real inputs are external to Lean. See [the build record](../../lean/records/windowgram.txt).

For uniform test families of size $N$, this also gives an alternative route to (1)–(3). Dividing by $N$, the maximum average absolute row sum is bounded by $T\kappa+\sqrt N(\mathbb E_{A,B} E_{AB}^2)^{1/2}$ by Cauchy–Schwarz. Thus (7) has an extra $\sqrt N$ on its second term. For $b\le\sqrt m$ we have $N\le m^b=L^{o(1)}$. For consecutive runs $N\le m$. This still gives (1), (2) and the vanishing-error regime of (3). The sharper bound as written uses (4).
