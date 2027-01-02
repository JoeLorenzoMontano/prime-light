# The contribution of complete fivefold orbits to the joint law

Research draft. The first part is deterministic. The second part identifies a correction to the proposed distribution in a **random model of the readings**, with a proof of the correction inside that model. The last part concerns genuine prime tuples, at a much larger radius. In particular no assumption of random primality is used to deduce a fact about actual prime tuples.

## 1. Shortest active window on an orbit

Let $\delta=\sqrt{-3}$, $h=c^2+3d^2$ be a prime in $(S^2,4S^2]$ with $c,d>0$, and $H=c+d\delta$. Each $Z=a+b\delta$ with integral $a>0,b$ has radius $r(Z)=\max(a,|b|)$. A successful window of depth $q$ requires the two central readings $N(Z\pm\delta H)$ to pass, and all four readings $N(5^j Z+s\delta H)$ at each $1\le j\le q$, $s=\pm1,\pm3$, to pass. Here $N(x+y\delta)=x^2+3y^2$, and $k_q=4q+2$.

Write $Z=5^i W$ with $i\ge0$ and $W$ primitive **only with respect to five**, meaning its coordinates are not both divisible by five. This representation is unique. On the orbit of $W$, let $C_i$ denote passage of the central pair at $5^iW$ and $O_i$ passage of the outside pair there, with $s=\pm3$. A window starting at $i$ needs $C_i$ and then $C_j O_j$ at $i<j\le i+q$. Here juxtaposition denotes simultaneous passage.

When the test means a genuine prime above seven different from $h$, one must also require distinct values within a window. For any fixed number of depths and boxes of radius at most a fixed power of $\log S$, a set of eligible scales of relative size $O_A((\log S)^{-A})$ for every fixed $A$ suffices to discard all accidental equalities. Indeed distinct signed positions $(5^iW,s)$ give different norm polynomials in $c,d$, by the leading coefficient $3s^2$, the linear terms and the positive first coordinate of $W$. A nonzero polynomial difference of degree at most two vanishes at $O(S)$ points in the step square. There are only polylogarithmically many comparisons and the shell has order $S^2/\log S$ eligible scales. Thus outside that set the representation by pair tests is exact for actual primes.

Choose a finite set $Q$ of depths with boxes of increasing radii $R_q$. On each orbit put
$$
 d_i=\min\{q\in Q:5^i r(W)\le R_q\},
$$
with the empty minimum equal to infinity. To test the absence of **all** successes it suffices to test the shortest available window at each $i$. A longer successful window would include it. Thus depth $q$ is tested for starts in just the annulus between its predecessor's radius and its own, using lower radius zero if there is no predecessor.

**An exact consequence for genuine primes.** If $q<d<e$ and the intermediate box is empty, any depth-$e$ success has radius greater than $R_d$. If $R_d>5^qR_q$, then the depth-$q$ and depth-$e$ successes cannot share a signed position. This argument needs no distributional estimate and allows the distinctness requirement. Apart from the accidental-equality exception above, they cannot even share an integer label. Their counts can still be statistically dependent through the step.

## 2. A finite probability calculation with shared readings

This section and §§3–4 introduce the extra randomization. At fixed $H$ give each signed position $(5^iW,s)$ a separate Bernoulli test with a prescribed passage probability, independent across different positions. Every window using that position sees **the same outcome**. In particular this does not make neighboring starts independent. Position uniqueness agrees with value uniqueness outside the negligible exceptional set of §1. Write $P_Q$ for the probability of no successful window in any selected box, with $H$ fixed. For a singleton use $P_q$.

Within one orbit let $z_i$ and $w_i$ be the probabilities of $C_i$ and $O_i$. The probabilities of the following three outcomes are
$$
  1-z_i,\qquad z_i(1-w_i),\qquad z_iw_i .
$$
Track the earliest deadline of all windows begun previously and still possible, as a number $n$ of remaining rows before consuming the current row, or infinity when none is active. Initially the state is infinity. The respective transitions are
$$
 n\longmapsto \infty,\qquad
 n\longmapsto d_i,\qquad
 n\longmapsto\min(d_i,n-1),
$$
where infinity minus one means infinity. A transition to zero is a success and its mass is discarded. Indeed a failed central pair kills everything, a failed outside pair leaves only possible new windows, and a complete row advances all older possibilities. Of two active windows the earlier deadline suffices, because every subsequent row required before that deadline is common to both. Passing the last possible deadline with no success gives the orbit void probability. In practice process through the last allowed start plus the maximum depth. Multiply across orbits. There are only $\max Q+1$ nonabsorbing states. This calculation also works on deterministic zero-one arrays.

## 3. A finite correction for two different boxes

Set $L=2\log S$, $R_q=u_q L^{k_q/2}$, with positive fixed $u_q$. Take a cutoff $y=y(S)\to\infty$ so slowly that $\prod_{p\le y}p\le L^{1/3}$, for example $y=\lfloor\log L/(4\log\log L)\rfloor$ eventually. Define
$$
 \rho=\frac{\pi}{3\sqrt3},\quad
 t_p=\frac{p^2}{|(\mathcal O/p\mathcal O)^\times|},\quad
 L_y=\rho^{-1}\prod_{p\le y}t_p,\qquad
 \mathcal O=\mathbb Z[(1+\delta)/2].
$$
A label $F$ divisible by a prime through $y$ fails. Otherwise its probability of passage is $L_y/\log F$. All labels here exceed $h$ eventually. Thus this is a valid probability for large $S$ and every position has probability at most $p_*=O(\log L/L)$, by the split-prime product in the earlier RADIUS note. This normalization is just a choice in this model. In particular we are not claiming conditional independence for genuine primes.

Let $a_j(Z)$ be the product of the position probabilities on one depth-$j$ window at $Z$, and $A_j(R)=\sum_{r(Z)\le R}a_j(Z)$. Define $C_{k_j}=\rho^{-k_j}\prod_p t_p^{k_j}v_{j,p}$, where $v_{j,p}$ is the fraction of midpoint residues passing all positions at unit step $H=1$ modulo $p$. For fixed $j,q$ and $b>0$,
$$
 A_j(bR_q)\sim 2 C_{k_j} b^2u_q^2 L^{-4(j-q)}
 \tag{1}
$$
uniformly in the eligible scale. Indeed $\log F=L+O(1)$ uniformly. The period product is $o(R_q)$. Tiling by complete periods bounds the relative error for counts by $O((\prod_{p\le y}p)/R_q)$ by sandwiching between inner and outer complete tiles. The invertible step can be divided out at each prime. The product defining $C_{k_j}$ is positive and converges since outside finitely many primes the $k_j$ slopes are distinct and the normalized factors are $1+O_j(p^{-2})$.

**Two-box formula.** For $q<d$, put $g=d-q$, $\sigma_0=1$ and $\sigma_q=5$ for $q\ge1$. Then
$$
 \boxed{\displaystyle
 \log\frac{P_{\{q,d\}}}{P_q P_d}
   = A_d(R_q)-A_{d+1}(R_q/\sigma_q)
      +O\!\left(L^{-4g-\kappa}(\log L)^B\right)}
 \tag{2}
$$
where $\kappa=k_q$ if $q\ge1$, $\kappa=k_d$ if $q=0$, and $B$ is some fixed constant depending on the two depths. In particular $\kappa\ge6$. The first term counts deeper starts which the smaller box would already detect. The first correction for an extension by another row is **negative** and has order $L^{-4(g+1)}$. Recovering this smaller term requires retaining $A_d(R_q)$ exactly, since substituting (1) for the first term could mask it.

For the six- and ten-reading boxes, (2) reads
$$
 \log\frac{P_{\{1,2\}}}{P_1P_2}
   = A_2(R_1)-A_3(R_1/5)+O\big(L^{-10}(\log L)^B\big).
$$
For two and six readings the subtracted term is $A_2(R_0)$ with no division of the radius by five. These are conditional probabilities in the model at fixed $H$. Averaging probabilities over $H$ before taking the logarithm need not preserve (2).

### Proof

Work one orbit at a time. Only orbits starting by $R_q$ matter. There are $O(L^{k_q})$ such orbits with at most $M=O(\log L)$ levels apiece. Call the allowed depth-$d$ starts through $R_q$ inner and the remaining ones outer. On every such orbit let $J$ be the last inner index. Eventually the next index $J+1$ is allowed at depth $d$ since $R_d>5R_q$.

First remove the inner depth-$d$ starts from that depth's marginal test, leaving void probability $P_{d,\mathrm{out}}$. Let $B_i$ be a depth-$d$ success on the orbit and let $b$ be the probability of any outer one. Then
$$
 \log P_{d,\mathrm{out}}-\log P_d
$$
has orbit contribution $a+O(M^2p_*^{2k_d})$, where $a$ is the probability of an inner success and no outer success. Indeed the two void probabilities are $1-b$ and $1-b-a$, and $a+b\le Mp_*^{k_d}$.

Count the inner endings $B_i\setminus B_{i+1}$ for $i\le J$. If there is an inner success and no outer success, the last inner one is such an ending. Two endings must occur in distinct runs with disjoint position sets. In detail, if two successful depth-$d$ intervals intersect, the union contains every intervening depth-$d$ window. The earlier success cannot be an ending. Likewise an inner ending accompanied by any later outer success requires disjoint intervals. Thus replacing $a$ by the expected number of inner endings costs $O(M^2p_*^{2k_d})$. Since adjacent windows merge exactly into a depth-$(d+1)$ test,
$$
 \log P_{d,\mathrm{out}}-\log P_d
 = A_d(R_q)-A_{d+1}(R_q)+O(L^{k_q}M^2p_*^{2k_d}).
 \tag{3}
$$

Next compare $P_{\{q,d\}}$ with $P_q P_{d,\mathrm{out}}$. On each orbit the shorter test uses the inner indices. If $q=0$ these two sets of tests have disjoint labels and the comparison is exact equality. If $q\ge1$, the orbit contribution to the logarithm of the ratio equals the probability that both sets have a success, up to $O(M^2p_*^{k_q+k_d})$. This follows by writing that orbit ratio as $1+(c-ab)/((1-a)(1-b))$ where $a,b$ now denote the two hit probabilities and $c$ their joint probability. Use $c\le\min(a,b)$.

Disjoint successful intervals contribute at most $M^2p_*^{k_q+k_d}$. Whenever an inner depth-$q$ success and outer depth-$d$ success have intersecting intervals, their union fills all levels from the first start through the second end. In particular the window at $J$ of depth $q$ and the one at $J+1$ of depth $d$ both pass. Conversely this boundary pair intersects for $q\ge1$. Its joint test is exactly depth $d+1$ at $5^J W$. Each orbit contributes only this one boundary, and the boundary midpoints are precisely $R_q/5<r(Z)\le R_q$. Hence the second comparison restores $A_{d+1}(R_q)-A_{d+1}(R_q/5)$ with total error $O(L^{k_q}M^2p_*^{k_q+k_d})$. Joining this to (3) proves (2).


## 4. A test of the model using three or more depths

For a fixed set $q_1<\cdots<q_n$ with $n\ge3$, use the same scale and increasing boxes. In this independent-position model there is a $c_*>0$ for which
$$
 \log P_{\{q_1,\ldots,q_n\}}
  =\sum_{i=1}^{n-1}\log P_{\{q_i,q_{i+1}\}}
   -\sum_{i=2}^{n-1}\log P_{q_i}
   +O\!\left(\exp[-c_*(\log L)^2]\right).
 \tag{4}
$$
Thus the three-box statistic $P_{\{0,1,2\}} P_1/(P_{\{0,1\}}P_{\{1,2\}})$ tends to one more quickly than any fixed inverse power of $L$. This differs from assuming independence of the three boxes. The neighboring pairs still carry the corrections of (2).

**Proof.** Normalize the surviving mass to one after each row of the recursion in §2. If $\nu$ is the incoming distribution, the unnormalized output is
$$
 (1-z_i)\mathbf e_\infty+z_i K_i\nu ,
$$
where $K_i$ is a nonnegative matrix with column sums at most one. Its total mass is at least $1-z_i$. For two incoming probability vectors, the distance in the sum of absolute differences after normalization is at most $2z_i/(1-z_i)$ times their input distance. This follows by the triangle inequality for the two linear terms and the difference of the normalizing factors. The logarithms of the mass factors differ by at most $z_i/(1-z_i)$ times their input distance. Because $z_i\le p_*^2$, all normalized transitions eventually contract by at most $4p_*^2<1/2$.

Let $A$ consist of the earlier selected depths with maximum $q$, followed by $d,e$ with $q<d<e$. Compare the increment from adjoining $e$ to $A\cup\{d\}$ with the increment from adjoining it to $\{d\}$ alone. Orbits beginning beyond $R_q$ give identical increments. On any earlier orbit, write $J_q,J_d$ for the last indices through the two radii. Up to and including $J_d$ adjoining $e$ makes no change, so these prefix log masses cancel separately. On $J_q<i\le J_d$ both histories have the same minimum $d_i=d$. Thus their normalized states at $J_d$ differ by at most $2(4p_*^2)^{J_d-J_q}$. For each of the two suffixes, one with $e$ and one without, summing the geometric contraction bound controls its log mass difference by a constant times this distance. Finally
$$
 J_d-J_q\ge\lfloor\log_5(R_d/R_q)\rfloor
  =\frac{2(d-q)}{\log 5}\log L+O(1).
$$
Summing over $O(L^{k_q})$ orbits gives the error in (4). Iterating the increment comparison proves the formula.

**What this statistic isolates.** Equations (2) and (4) quantify effects of **sharing positions** when all other outcomes are independent. Positions on separate orbits can be arithmetically dependent for true primes. Even on one orbit the transition probabilities need not remain the same after conditioning on the past. The contraction proof therefore gives no corresponding prime approximation. The three-box statistic can also change under a mixture of step scales, so a pooled empirical test would need a separate control for that mixture.

### A finite sign rule for depths zero, one and $e\ge2$

There is an exact explanation of when the three-box correction in (4) can be nonzero. Take an orbit starting within $R_0$. Write $i=J_0$, $j=J_1$ and assume the larger box allows a depth-$e$ window at $j+1$, as holds eventually. Suppose every $z_t,w_t$ lies in $[0,1)$. Consider the contribution of this orbit to
$$
 \log\frac{P_{\{0,1,e\}}P_1}{P_{\{0,1\}}P_{\{1,e\}}}.
$$
It vanishes exactly when the long window from $i$ through $j+1+e$ has zero probability of passage. Otherwise its sign is $(-1)^{j-i+1}$. Distinct orbits can have opposite signs.

To see this, after row $i$ the depth-zero history has no pending window. In the depth-one history the conditional probability $x$ of a pending window is positive exactly when $z_i>0$. Through each intervening depth-one row the update conditional on survival is
$$
 x\longmapsto \frac{z_t(1-w_tx)}{1-z_tw_tx}.
$$
It is constant when $z_tw_t=0$ and strictly decreasing otherwise. Hence the sign of the difference of the two histories after $j$ has the indicated parity unless a zero intervenes.

Let $a$ be the probability of no depth-$e$ success among windows beginning after $j$. Let $b$ be the probability of that event together with a complete row $j+1$. Given pending probability $x$, the ratio of suffix survival with versus without those deeper windows is
$$
 \frac{a-bx}{1-z_{j+1}w_{j+1}x}.
$$
It is increasing, strictly so exactly when $z_{j+1}w_{j+1}>0$ and the window beginning at $j+1$ can pass. Indeed fixing that first row to pass both tests can only create successes. If the first deep window is possible, it can succeed while every later allowed one fails, by requiring its subsequent $e$ complete rows and failure of the next central pair. This event has positive probability under the stated assumptions. Thus $b<az_{j+1}w_{j+1}$ in the strict case. This proves the rule.


## 5. Genuine prime extension probabilities in the earlier large boxes

Here we abandon the randomization. The following deduction relies on the earlier analytic draft *Ten genuine prime readings at a smaller radius* (stretched.md), §§1–4, and its cited uniformity results. It describes a range close to $\sqrt h$. This section uses that earlier range independently of the proposed extension in Part I.

There exists $\gamma>0$ such that with $\ell=\log S$, for every $A>0$ outside a proportion $O_A(\ell^{-A})$ of the eligible prime steps, all the following estimates hold at once for every
$$
  S e^{-\ell^\gamma}\le R\le S e^{-\ell^{\gamma/2}} .
 \tag{5}
$$
Probabilities in this section sample $Z$ uniformly in $B_R$ at that fixed actual prime step. Write $E_j(Z)$ for a genuine depth-$j$ success, and let
$$
 A_1=E_1(Z),\qquad B_1=E_1(5Z),\qquad T=E_0(5Z).
$$
Thus $A_1,B_1$ each require six prime labels and $T$ is their common two-label test. Write $v=\log(3h)$, $w=\log(27h)$. Then
$$
 \Pr(B_1\mid A_1)
   =\frac{C_{10}}{C_6\,v^2 w^2}\big(1+O_A(\ell^{-A})\big).
 \tag{6}
$$
If the partner $5Z$ must itself have radius at most $R$, the joint chance of extension and satisfying this radius constraint, given $A_1$, has the same main term divided by 25. Moreover
$$
 \frac{\Pr(A_1\cap B_1\mid T)}
      {\Pr(A_1\mid T)\Pr(B_1\mid T)}
   =\frac{C_{10}C_2}{C_6^2}\big(1+O_A(\ell^{-A})\big).
 \tag{7}
$$
If every conditional probability in (7) conditions additionally on $7\mid a,b$, divide the main term by 25. In the earlier geometry note the constant before imposing this residue was enclosed in $[22.033898,22.034017]$, and after imposing it in $[0.881355,0.881361]$. This deduction obtains those two ratios for **actual prime readings** in (5). The congruence-only association need not persist at the predicted first radius.

**Proof.** Apply the lists of depth $j$ at $tZ$ for the five pairs
$$
 (j,t)=(0,5),(0,35),(1,1),(1,5),(2,1).
$$ For the last pair also use the box $B_{R/5}$, and for $(0,35)$ use $B_{R/7}$. On each specified domain the corresponding frequency is
$$
 \frac{C_{k_j}\,\gamma_{j,t}}{v^{2j+2} w^{2j}}
 (1+O_A(\ell^{-A})),\qquad
 \gamma_{j,1}=1,\quad\gamma_{j,5}=25/23,\quad
 \gamma_{0,35}=(25/23)(49/25).
 \tag{8}
$$
Here and below uniform errors can be taken simultaneously by a finite union of exceptional sets.

We detail the extension of the input in stretched.md. Its proof uses the maps $H$ and $mZ+s\delta H$ with distinct slopes $s/m$. Each modified list still has distinct slopes, since its multipliers are all multiplied by the same nonzero integer $t$. Every pair of maps remains jointly invertible over the rational coordinates. Increase the fixed size of the ambient cube for the finitely many modified maps and choose the finite-group modulus using their determinants as in §2 there. The same $U^{11}$ estimates apply for lists of at most ten readings. With fewer factors, after eliminating the other factors apply extra differencing steps along any of the available lifts of the target until reaching eleven differences. No additional weight is required and the initial character disappears after two differences. Thus the two comparison inequalities in that section hold with a common positive exponent for this finite collection.

At a prime not dividing $t$, the substitution $Z\mapsto tZ$ preserves the local survival density. At five the original two parent slopes exclude two classes out of 25 and the higher levels exclude none. Scaling by 5 removes the remaining exclusions. At seven for the original single pair, two classes in each of the two components are excluded, leaving fraction $25/49$. Scaling that pair by 35 removes both the five and seven restrictions. This gives exactly the multipliers in (8) and keeps the products positive. All residue averaging, freezing of the exceptional factor, and comparison with the reference box in §§3–4 of stretched.md still apply. Indeed $t$ is fixed, all arguments have size comparable to $S$, and the changes on freezing remain $O(R/S)$. Take $\gamma$ strictly below the common allowed exponent there, so that dividing $R$ by any of the indicated fixed constants still leaves the radius in range. The same monotone grid argument gives all radii at once. Prime powers and equalities cost $O((S\log S+R)\ell^{10}/R^2)$ in normalized weight by injection and polynomial slicing. The log weights at genuine primes are the displayed products up to relative $O(R/(S\ell))$, smaller than every inverse power of $\ell$ in (5). This establishes (8).

The positions of $A_1,B_1$ unite to form the ten-reading list. For these larger radii no use of the small-box exception in §1 is needed. Any additional equality between labels at distinct positions in the union is a nonzero quadratic in $a,b$, with $O(R)$ solutions by slicing. Indeed different multipliers have different quadratic coefficients, and different offsets at the same multiplier give different linear terms. The resulting frequency error is negligible at the precision of (8), also on $B_{R/5}$. Consequently (6) follows by dividing the frequency for $(2,1)$ by the one for $(1,1)$. The additional radius constraint multiplies its numerator by $|B_{R/5}|/|B_R|=1/25+O(1/R)$.

Finally (7) equals $\Pr(A_1\cap B_1)\Pr(T)/(\Pr(A_1)\Pr(B_1))$. Both six-reading tests force $7\mid a,b$ because the six signed slopes exhaust the nonzero residues at both roots of $x^2=-3\bmod 7$ and the step is a unit there. Thus additional conditioning on this residue replaces only $\Pr(T)$ by $\Pr(T,\,7\mid a,b)$. By $Z=7Z'$ and (8) their ratio is $(1/49)(49/25)(1+O_A(\ell^{-A}))$. This proves the final assertion.

**Link to Part I.** If the local argument of Part I holds, (6)–(8) extend to its power-sized boxes as well. For the five fixed lists above, replacing $m_i$ by $tm_i$ preserves distinct slopes and thus the joint determinant argument. The local factors change exactly as calculated above. The exceptional character estimate loses at most finitely many additional primes dividing $t$. Apply (1) with a slightly wider compact interval of exponents so the fixed rescalings $R/5,R/7$ remain in range, and intersect the five good sets. This implication shares the review status of Part II.

## 6. Remaining obstacle

Equation (6) requires genuine ten-reading input. An estimate for six-reading counts alone cannot force adjacency along a fivefold orbit. Even very long lists of isolated six-reading windows can pass without a single adjacent pair. On any orbit prescribe a central pair at every row, and let the outside pair pass only on every other row. Exactly the windows just before those alternating rows pass the six-reading test and no ten-reading window passes. This is a logical example for row tests only. It is no assertion about the arithmetic of actual primes. A lower estimate for adjacent six-reading successes in much smaller boxes is still needed.


## 7. Finite checks

The accompanying check_orbits.py uses Python's standard library with assertions enabled. It compares the recurrence with direct sums of 4,096 assignments on each of 63 examples and tests 1,056 cases of the sign rule. It checks the local corrections at 5 and 7 for all unit steps and the growing-depth sieve's forbidden-coordinate count at 117 noncolliding examples.

For a reproducible arithmetic illustration the checker takes $h=903\,992\,601\,675\,487$, radii $48,4800,537600$, and excludes factors through 19. To vary the probability separately from the arithmetic, each eligible position gets constant probability $1/6$, $1/12$ or $1/24$ instead of the logarithmic choice in §3. Orbit numerators are exact integers and the logarithms use decimal arithmetic. At $1/12$, for example, the six–ten log ratio is about $1.54802886\cdot10^{-7}$. The two terms in (2) give $1.54803101\cdot10^{-7}$ minus $1.85370\cdot10^{-13}$. The difference is about $-3.02\cdot10^{-14}$. This is a test of the orbit calculation with the same position shared between windows. It is not a measurement of the correlation of actual primes.

For the enclosure in (7), at a prime $p\ge7$ take $(Q,f)=(p,2)$ for a split prime or $(p^2,1)$ for an inert prime. Let $\nu_j$ be the number of distinct $s/5^i$ in the depth-$j$ list modulo $p$. Survival at this prime has fraction $(1-\nu_j/Q)^f$. The factors in the constant ratio are
$$
 \left(\frac{(Q-2)(Q-\nu_2)}{(Q-\nu_1)^2}\right)^f .
$$
The factors at 2, 3 and 5 are one. The checker multiplies with directed integer rounding through $M=10^6$. For $p>M$ the factor is $(1-16/(Q-6)^2)^f$ because no slopes coincide. Sum the deficits over all integers $p>M$ congruent to 1 modulo 6 in the split bound, and over all integers $p>M$ with $p^2-6\ge p^2/2$ in the inert bound. The integral test gives a total tail deficit at most $32/(6(M-6))+64/(3M^3)$ since $M\equiv1\bmod6$. These enclosures concern the constant only. The asymptotic estimates at actual prime steps need the analytic input in §5.
