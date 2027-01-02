# From search radius to rank at the conjectured scale

**Analytic draft for review.** Order the candidates that pass a small-divisor test by distance from the origin. At the radius of the prime conjecture the list is long. Its length tracks the area, with fluctuations on the square-root scale. We give a process limit for those fluctuations and an error bound for replacing the true first radius by the first genuine rank. The remaining rank estimate for genuine primes is open.

## 1. Statements

Use the [prime experiment](../README.md#definition-and-conjecture) at any fixed depth $q\ge0$, with $k=4q+2$ readings. For an eligible prime $h$ uniform in $(S^2,4S^2]$ take its positive representative $H=c+d\sqrt{-3}$. Use the [local factors](../prior/RADIUS.md#1-counts-and-normalizations) $v_p,C_k$. Choose any deterministic $u=u(S)\to\infty$ with $\log u=o(\log L)$, where $L=2\log S$. Put

$$
 y=\exp(L/u),\qquad V(y)=\prod_{p\le y}v_p,\qquad
 m=\frac{L^k V(y)}{C_k},\qquad
 R(s)=\left\lfloor L^{k/2}\sqrt{s/(2C_k)}\right\rfloor.
$$

The [Euler product calculation](divisors.md) gives $m\sim (u/e^{\gamma_E})^k$ with Euler's constant $\gamma_E$. The proof only needs $m\asymp u^k$, so $m\to\infty$ and $m=L^{o(1)}$. For example $u=\log L$ works. Use the exact $m$ for centering. The starting threshold in the estimates can depend on the chosen function $u(S)$.

Count in $A(s)$ all starts of radius at most $R(s)$ with distinct readings above seven, different from $h$, and free of rational prime divisors through $y$. Order all such screened starts by $(\max(a,|b|),a,b)$ without a radius cap. Write $K$ for the one-based index of the first genuine hit among them, taking infinity if absent. Let $R_*$ be the first genuine radius in the original search, and $U=2C_k R_*^2/L^k$.

**Screened count.** On every fixed interval $[0,T]$,

$$
 \left(\frac{A(s)-ms}{\sqrt m}\right)_{0\le s\le T}
 \ \Longrightarrow\ (B(s))_{0\le s\le T}, \tag{1}
$$

where $B$ is standard Brownian motion. We use the usual Skorokhod space of right-continuous paths with left limits. The interpolations in §4 converge in the uniform topology.

**Rank error.** Without assuming anything about the distribution of genuine hits, for $T>0$ fixed and $0<\epsilon<1/2$,

$$
 \begin{aligned}
 |\min(K/m,T)-\min(U,T)|&=O_{\Pr,T}(m^{-1/2}),\\
 \sup_{0\le s\le T}|\Pr(K>ms)-\Pr(U>s)|&\ll_{q,T,\epsilon} m^{-1/2+\epsilon}.
 \end{aligned}\tag{2}
$$

Here $O_{\Pr}$ means bounded in probability after division by the stated scale. Neither the screen nor the ordering is assumed independent of primality.

**Open estimate.** For any one such $u$, the full first-radius conjecture is equivalent to the following single family of signed estimates, for every fixed $T$,

$$
 \boxed{\sup_{n\le mT}\left|
 \sum_{i=1}^n\left(\Pr(K=i)-\frac{\Pr(K\ge i)}m\right)
 \right|\longrightarrow0.} \tag{3}
$$

The supremum is over integers $n\ge0$. The second term charges $1/m$ only to searches still waiting at rank $i$. No pointwise estimate at each rank, distribution of the second hit, or conditional independence of all primality labels is required. All probabilities in (3) use genuine prime scales and the actual prime test.

## 2. Averaging with a power saving

Let $D=L^{k/2}$. In this section take $j$ fixed ordered starts, each constrained to a radial shell $R(a_i)<\operatorname{rad} Z_i\le R(b_i)$ with $0\le a_i\le b_i\le T$. Shells may repeat. Let $W_y$ be the probability of passing the divisor tests at all starts under independent uniform unit steps at the tested rational primes. A separated tuple has $kj$ distinct centers $(m'/r)Z_i$ for positions $(m',r)$. We show uniformly in the endpoints that

$$
 \frac{1}{D^{2j}}\sum_{\text{separated in shells}}\frac{W_y}{V(y)^j}
 =\prod_{i=1}^j\frac{b_i-a_i}{C_k}+O_{q,j,T}(D^{-1/3}).\tag{4}
$$

Here is a fixed-order version of the local expansion in the [empty-box calculation](correction.md). For each residue field $F$ above a prime $3<p\le y$, of size $Q$, let $v_F$ be the fraction of starts in that field passing the test at step 1. Use two fields for split primes and one for inert primes. Define $1+g_F$ to be the fraction of unit steps passing at the given tuple in this field, divided by $v_F^j$. Define this function even on collisions. Under uniform independent start residues its mean is 1 by conditioning on the unit step and rescaling the starts. The normalized product also has a bounded factor $f_6$ of mean 1 for the tests at 2 and 3, requiring $a+b$ even and $3\nmid a$ for each start.

Away from finitely many fixed primes, $v_F=1-k/Q$. When all centers including zero are distinct in $F$, the numerator is $1-kj/(Q-1)$. A collision under uniform start residues has probability $O_{q,j}(1/Q)$ by the nonzero linear equations. Thus for a fixed constant $C=C(q,j)$, enlarged at the finite exceptions,

$$
 |g_F|\le C/Q,\quad \mathbb E_{\rm residues}|g_F|\le C/Q^2,\quad
 |g_F|\le C/Q^2 \text{ off collisions and fixed exceptions}.
$$

Expand $f_6\prod_F(1+g_F)$ over sets of fields, writing $d=\prod Q$ for the corresponding ideal norm and $\omega$ for the set size. Distinct sets can have the same $d$ and are summed separately. For $d\le D$ first sum over all tuples in the shells. Residues modulo the rational integer $6d$ give independent uniform residues for the selected fields and the factor at 6 by the Chinese remainder theorem. The complete mean vanishes for every nonempty set. The empty set supplies the volume in (4). For any residue vector the lattice count differs from the continuous volume divided by $(6d)^{2j}$ by $O_{j,T}((1+D/(6d))^{2j-1})$. This follows by subtracting boxes and counting each coordinate in an interval. After normalization the error per set is bounded by

$$
 O_{q,j,T}\left(\frac dD\frac{C^\omega}{d^2}\right).
$$

Removing all tuples with coincidences of centers costs $O_{q,j,T}(D^{-2}C^\omega/d)$ per set, since such tuples number $O_{q,j,T}(D^{2j-2})$. For any $\eta>0$, the sum of $C^\omega/d$ over these sets of norm at most $D$ is $O_{q,j,\eta}(D^\eta)$ by the convergent product $\prod_F(1+C/Q^{1+\eta})$.

On each separated tuple the product $\Delta$ of the norms of the cleared differences of all centers including zero is nonzero and $|\Delta|\ll_{q,j,T}D^{O_{q,j}(1)}$. Every exceptional field lies over a prime dividing $\Delta$ or in a fixed finite list. Consequently

$$
 \sum_{d>D}\prod_{F\ {\rm selected}}|g_F|
 \le D^{-1/2}\prod_F(1+Q^{1/2}|g_F|)
 \ll_{q,j,T,\eta} D^{-1/2+\eta}.
$$

Indeed the ordinary factors are summable deviations of order $Q^{-3/2}$. For primes dividing $\Delta$ the at most two factors together are bounded by $(1+C/\sqrt p)^2$, which is at most $p^\delta$ for all sufficiently large $p$ for any fixed $\delta>0$. Take $\delta$ small in terms of $\eta$ and the degree bound. This proves (4). The error is absolute on the whole box scale, including shells too narrow for a relative estimate.

## 3. Mixed moments on actual prime scales

For finitely many disjoint intervals $(a_i,b_i]\subset[0,T]$ put $X_i=A(b_i)-A(a_i)$. For fixed nonnegative integers $j_i$ of sum $j$ and arbitrary fixed $B>0$, uniformly in the endpoints,

$$
 \mathbb E\prod_i (X_i)_{j_i}
 =\prod_i\big(m(b_i-a_i)\big)^{j_i}
   +O_{q,j,T,B}(m^{-B}). \tag{5}
$$

Here $(x)_r$ is a falling factorial. We can average over all four representatives of each step, since reflection preserves the shell counts jointly. We only use this symmetry for counts, leaving a possible tie in the ordered list to §5.

* For separated tuples the independent residue sum is (4) times $(D^2 V(y))^j=(m C_k)^j$. Its error is smaller than every fixed negative power of $m$.
* For distinct starts sharing centers use [the overlap estimate](../prior/RADIUS.md#2-a-bound-for-multiple-successes) in the entire box. With $b<j$ connected components the sum is $O_{q,j,T}(m^b(\log y)^{-2(j-b)-2})$, since the congruence normalization is comparable to $\log y$. This too is smaller than every fixed negative power of $m$. At depth zero distinct starts cannot share a center because their first coordinates are positive.
* Apply the [prime-step block comparison](../prior/BOUNDED_FACTORS.md#3-a-uniform-comparison-for-tuples) to each tuple at $r=\lfloor u/16\rfloor$. Its support is bounded by $C_0y^{4r+4}\le S^{1/2+o(1)}$. For each fixed $j$ the block mass bound is fixed, so the relative error from the factorial tail is $O_{q,j}(\exp(-c u\log u))$ for some $c>0$. This beats every inverse power of $m$ even after multiplying by $O_{q,j,T}(m^j)$ for the total residue mass. The divisor weight is at most $(kj)^{\omega(\mathfrak d)}$ times the number of block products $O(1+\log\log y)$, independently of $r$. Thus the absolute distribution errors summed over $O_{q,j,T}(L^{kj})$ tuples are $O_{q,j,T,A}(L^{-A})$ for every fixed $A>0$ by the [weighted estimate](../prior/BOUNDED_FACTORS.md#2-what-the-distribution-theorem-supplies). Restoring the omitted inert tests costs the same type of bound since $y^2=S^{o(1)}$ and $1/\sqrt y$ beats every inverse power of $L$.
* Each norm exceeds $h$ for large $S$ in these boxes. Distinctness within each start costs at most $O_{q,j,T}(L^{kj+1}/S)$ by [quadratic slicing](../prior/RADIUS.md#6-what-is-missing-for-primes).

Together these estimates prove (5). This is a statement about every **fixed** moment order. It makes no assertion of total variation convergence of the entire list.

## 4. The path limit

The right side of (5) matches independent Poisson variables with means $m(b_i-a_i)$ to arbitrary inverse powers of $m$. The same accuracy holds for any fixed centered mixed moments after division by the corresponding powers of $\sqrt m$, since conversion uses only polynomial factors in $m$. The normalized Poisson increments converge in moments to independent normals of variances $b_i-a_i$ (expand their exponential generating functions). Gaussian moment determinacy gives finite-dimensional convergence in (1).

Interpolate the centered process linearly at mesh times $i/m$, extending the estimates to $T+1$. For two mesh times at distance $h'\ge1/m$, the fourth moment of the normalized increment is

$$
 3(h')^2+h'/m+O_{q,T}(m^{-3})\ll_{q,T}(h')^2.
$$

For a fraction $\theta$ of a mesh interval the fourth moment is multiplied by $\theta^4\le\theta^2$. Splitting an arbitrary interval into two end pieces and a mesh interval gives the same bound up to a constant. The fourth-moment tightness criterion for continuous paths applies since the initial value is zero. Each mesh cell has raw count with bounded fourth moment by (5). A union bound over $O_T(m)$ cells makes the maximum single-cell count divided by $\sqrt m$ tend to zero in probability. By monotonicity this controls the uniform distance between the step-count process after centering and its interpolation. This proves (1).

## 5. Returning to genuine hits

For all sufficiently large $S$ every genuine hit through $R(T+1)$ passes the screen. If $U\le T$ then $A(U-)<K\le A(U)$, even with ties. If $U>T$ then $K>A(T)$. Hence the first assertion of (2) follows from the uniform tightness in (1).

For the probability bound we need the following uniform estimate on thin shells, for $0\le a<b\le T+1$,

$$
 \Pr(a<U\le b)\ll_{q,T} b-a+D^{-1/3}. \tag{6}
$$

By the [one-start prime upper sieve](../prior/RADIUS.md#4-step-counts-for-a-fixed-tuple), the expected number of genuine hits in the shell is bounded by a constant times

$$
 D^{-2}\sum_{Z\ {\rm in\ shell}}\prod_{p\mid N(Z)}(1+C/p)
$$

for some fixed $C$. Indeed every cleared center difference for one start is a fixed multiple of $Z$. Expand over squarefree $d\mid N(Z)$. For $d\le D$, at most a fraction $2^{\omega(d)}/d$ of residues modulo $d$ have zero norm, by factoring the quadratic modulo each prime. The shell count per residue is $D^2(b-a)/(C_k d^2)+O_{q,T}(1+D/d)$. Thus this part is $O_{q,T,\eta}(b-a+D^{-1+\eta})$ by the convergent product argument in §2. For $d>D$ the per-point tail is at most $D^{-1/2}\prod_{p\mid N(Z)}(1+C/\sqrt p)\ll_{q,T,\eta}D^{-1/2+\eta}$ since $0<N(Z)\ll_{q,T} D^2$. This proves (6).

Put $\delta=m^{-1/2+\epsilon}$. At each deterministic $0\le s\le T$ separately, except on an event of probability $O_{q,T,\epsilon}(\delta)$,

$$
 A((s-\delta)_+)\le ms,\qquad A(s+\delta)\ge ms .
$$

Indeed each centered moment of order $2j$ is $O_{q,j,T}(m^j)$ by (5), so Markov's inequality gives $O_{q,j,T}(m^{-2j\epsilon})$ for sufficiently large fixed $j$. When $s<\delta$ the first inequality holds automatically. These inequalities sandwich $\Pr(K>ms)$ between the two radius tails up to that error. Apply (6) to conclude (2), uniformly in $s$.

Finally let $Q_n=\Pr(K>n)$, $P_n=(1-1/m)^n$, and let $D_n$ be the signed sum in (3). For large $S$,

$$
 D_n=1-Q_n-\frac1m\sum_{i=0}^{n-1}Q_i,\qquad
 Q_n-P_n=-D_n-\frac1m\sum_{i=0}^{n-1}(Q_i-P_i).
$$

Writing $\|\cdot\|$ for the maximum through $\lfloor mT\rfloor$, this gives $\|D\|\le(1+T)\|Q-P\|$ and by induction $\|Q-P\|\le e^T\|D\|$. Since $P_{\lfloor ms\rfloor}=e^{-s}+O_T(1/m)$, (2) proves the equivalence with (3). Passing from fixed $s$ to uniform convergence uses monotonicity and continuity of the limiting tail. Replacing $L$ by $\log h=L+O(1)$ in the original radius uses the same continuity.

The [two-stage screening theorem](thinning.md) supplies an analogous waiting law when the last test is a restricted divisor cutoff and the box is smaller. Its error control does not reach (3). The [finite rank comparison](../rank/README.md) uses individual reading cutoffs in a different range. Neither supplies an asymptotic estimate for the genuine ranks.

## 6. An equivalent target using only proper divisor tests

For ten readings we can combine (2) with the [positive gap bound](gap.md). Keep exactly the **same** ordered early list and normalization $m$. For $0<\alpha\le1/6$, replace the terminal prime test by excluding perfect squares and requiring every reading $n$ to have no prime divisor through $n^{1/2-\alpha}$. Let $K_\alpha$ be the first rank passing this replacement. Put $K_0=K$ and write $D_n(\alpha)$ for the signed sum in (3) with $K_\alpha$.

For any $B>0$, uniformly in this entire range of $\alpha$,

$$
 \Pr\big(\min(K_\alpha,\lfloor mT\rfloor+1)
 \ne \min(K,\lfloor mT\rfloor+1)\big)
 \ll_{T,B}\alpha + m^{-B}. \tag{7}
$$

Indeed (5) bounds the probability that $A(T+1)<mT$ by $O_{T,B}(m^{-B})$ using a sufficiently high centered moment. Otherwise all the ranks being tested occur through $R(T+1)$. A disagreement requires at least one false survivor there, of probability $O_T(\alpha)$ by the gap bound with $j=1$. Perfect squares have been excluded specifically to allow arbitrarily small widths. Keeping them instead adds a term $O_T(L^{10}/S)$, already absorbed here.

Each signed sum is the expectation of $\mathbf1_{K_\alpha\le n}-\min(K_\alpha,n)/m$, so (7) bounds $\|D(\alpha)-D(0)\|$ by $O_{T,B}(\alpha+m^{-B})$. In particular,

$$
 \sup_{s\le T}|\Pr(U>s)-e^{-s}|
 \le e^T\|D(\alpha)\|+O_{T,\epsilon}(\alpha+m^{-1/2+\epsilon}).
$$

The conjecture is therefore equivalent to

$$
 \lim_{\alpha\downarrow0}\limsup_{S\to\infty}
 \max_{0\le n\le mT}|D_n(\alpha)|=0
 \quad\text{for every fixed }T.
$$

The inner limit superior exists as a bounded quantity, and differs from the one at $\alpha=0$ by $O_T(\alpha)$. This separates estimation at a sequence of **fixed** exponents below one half from the endpoint comparison. The open step is to control these signed averages over prime scales. The geometric parameter $1/m$ here refers to the original early list. Replacing that list with the much shorter cube-root list used in the finite study changes the parameter and is outside this theorem.

## 7. A comparison that preserves the actual number of genuine hits

The shuffle used in the finite study has a useful asymptotic analogue. For this section keep the **early** cutoff $y$ in §1, not the cube-root cutoff. Use a much larger outer box of radius

$$
 W=\lfloor S/(\log S)^b\rfloor,\qquad b>0\ \text{fixed},\qquad N_W=W(2W+1).
$$

Let $A_W$ count its screened starts and $X_W$ its genuine hits. For large $S$ every genuine hit there passes the screen. Conditional on the actual scale, uniformly permute the $A_W$ survivor labels, of which exactly $X_W$ are successes. Let $K^\pi$ be the first success in the permuted list, with infinity if there is none.

**Claim.** Using the broad-box prime estimate below, the conditional survival probability satisfies, for any fixed $T$,

$$
 \sup_{0\le s\le T}
 \left|\Pr_\pi(K^\pi>\lfloor ms\rfloor\mid h)-e^{-s}\right|
 \ \longrightarrow\ 0
 \quad\text{in probability over }h. \tag{8}
$$

This has genuine hits and a random ordering. It does not assert a random ordering of the actual hits.

**Counts in the outer box.** The [broad-count argument](shifted.md#2-broad-counts-supply-the-mean) and its fixed-depth extension give $X_W/N_W=(C_k+o_{\Pr}(1))/L^k$. This uses [Kai's simultaneous prime-values theorem, Theorem 12.1](https://arxiv.org/pdf/2306.16983#page=54) in the linear-patterns preprint. In that application one averages over the step and one or two independently varying starts. Any pair of forms has full joint rank, including forms at the same position on different starts. Taking the theorem's logarithmic saving exponent greater than $4b+2$ handles the two-start volume loss. The estimate is for typical steps and this broad region only.

For the early count we can show $A_W/N_W=(1+o(1))V(y)$ **uniformly** in the eligible step. Here are details to avoid extrapolating (1) beyond a compact interval. For any rational prime $p\le y$, the bad fraction of starts modulo $p$ is exactly $1-v_p$ since $H$ is a unit and can be divided out. There are at most $2kp$ bad residue pairs. This follows from at most $k$ exclusions per field at split primes, at most $k$ pairs at inert primes, and the elementary tests at 2 and 3. Apply the [same block inclusion-exclusion](../prior/BOUNDED_FACTORS.md#3-a-uniform-comparison-for-tuples) now over rational primes with these bad fractions. The mass per block is bounded by a fixed constant by Mertens' theorem. Treat finitely many small primes exactly. With truncation parameter $\lfloor u/16\rfloor$ the relative error in the independent model tends to zero and the squarefree product support is $d\le S^{1/2+o(1)}$.

For each $d$ a simultaneous failure occupies at most $(2k)^{\omega(d)}d$ residue pairs by the Chinese remainder theorem. Each pair has $N_W/d^2+O(1+W/d)$ starts, so the total error in the polynomial sums is at most $W S^{1/2+o(1)}$. Indeed $d<W$ here, the number of block products is logarithmic or smaller, and $(2k)^{\omega(d)}\ll_{k,\eta} d^\eta$ for every fixed $\eta>0$. This error is $o(N_W V(y))$. Equalities of readings cost $O_k(W)$ by slicing in the start coordinates, and all readings exceed $h$ because $W=o(S)$. This proves the early count.

**Shuffle law.** It follows that $A_W/m\to\infty$ uniformly and $m X_W/A_W\to1$ in probability. For $n=\lfloor ms\rfloor$ the exact tail is

$$
 \frac{\binom{A_W-n}{X_W}}{\binom{A_W}{X_W}}
 =\prod_{i=0}^{n-1}\left(1-\frac{X_W}{A_W-i}\right)
$$

on the typical event $A_W-X_W\ge mT$. The ratio formula applies also when the numerator is zero. The logarithm on the typical event is $-n X_W/A_W + O_T(1/m+m/A_W)$ when $m X_W/A_W\le2$, by summing the quadratic errors and the denominator changes. This proves (8). For disjoint rank intervals of lengths $n_i\sim m s_i$ the mixed factorial moment of orders $j_i$ conditional on the counts is exactly

$$
 \frac{(X_W)_{\sum j_i}}{(A_W)_{\sum j_i}}\prod_i(n_i)_{j_i}.
$$

For fixed positive $s_i$ it converges in probability to $\prod_i s_i^{j_i}$. This describes the permuted comparison even beyond its first hit.

**What the origin still requires.** Let $I_h(n)$ indicate that none of the first $n$ early survivors in actual distance order is genuine. For all sufficiently large $S$, the outer box contains every rank through $mT$ uniformly. By (2), (8) and bounded convergence in mean, the original conjecture is equivalent to the estimate

$$
 \sup_{0\le n\le mT}
 \left|\mathbb E_h\left[
 I_h(n)-\frac{\binom{A_W-n}{X_W}}{\binom{A_W}{X_W}}
 \right]\right|\ \longrightarrow\ 0. \tag{9}
$$

The absolute value is **outside** the average over scales. For an individual scale the first term is zero or one. Requiring the average absolute difference to vanish would be false at any fixed positive normalized rank. Equation (9) compares an actual initial segment with a uniform subset of the same size drawn from the whole screened box. The argument removes uncertainty about the broad-box conversion rate in this comparison. It does not control how hits concentrate near the origin.
