# Which failure empties a scale?

**Analytic draft for review.** Keep the original prime step, all ten readings, and every preceding test. The first result gives concentration of the early list on all but an arbitrarily small inverse power of the logarithm of the shell size. The second replaces a transition model by a direct sum of individual failure indicators at list sizes near a chosen threshold. Both concern the actual grid. The size of that sum remains open near the end of the sieve.

## 1. Setup and results

Use the [ten-reading experiment](../README.md#definition-and-conjecture). Write $\delta=\sqrt{-3}$, $L=\log S^2$, $R=\lfloor tL^5\rfloor$ for fixed $t>0$, $n_R=R(2R+1)$. Take a uniform prime $h\equiv1\bmod6$ in $(S^2,4S^2]$, $H=c+d\delta$ its positive representative. At each start $Z=a+b\delta$ in the half-box, the readings are $v=N(mZ+r\delta H)$ with $(m,r)=(1,\pm1),(5,\pm1),(5,\pm3),(25,\pm1),(25,\pm3)$. Let $N_\beta$ count rows passing the usual distinctness, size and step exclusions with no reading having a prime divisor through $v^\beta$. Thus $X=N_{1/2}$ is the genuine count. Use $V(y)=\prod_{p\le y}v_p\asymp(\log y)^{-10}$ from [the local product](../prior/RADIUS.md#1-counts-and-normalizations), where $v_p$ is the fraction of starts passing all ten tests modulo $p$ at step 1.

**Early concentration.** Fix $0<\chi<1$, $a=L^{-\chi}$, and $\epsilon>0$. For every fixed $A>0$,

$$
 \Pr\left(\left|\frac{N_a}{n_R V(\exp(La))}-1\right|>\epsilon\right)
 \ll_{t,\chi,\epsilon,A} L^{-A}. \tag{1}
$$

In particular $N_a\gg_{t,\chi} L^{10\chi}$ outside this exceptional set. This uses a fixed relative tolerance. It gives no central limit theorem here. The [earlier clock estimate](clock.md) studies fluctuations when $1/a=L^{o(1)}$.

**Late losses.** For fixed $A>0$ set $w=L^{-A-34}$ and partition $[a,1/2-w]$ into $\lceil(1/2-w-a)/w\rceil$ equal intervals. For each interval $(\beta_i,\beta_{i+1}]$ let $n_i=N_{\beta_i}$ on the current scale. Group its surviving positions by center $D=(m/r)Z$. All occurrences of a given center have the same reading. Indeed $3\nmid\operatorname{Re} Z$ by survival, so equality forces equal $|r|$, and positive real parts force equal signs of $r$. For this fixed signed $r$, each $m$ determines a unique start $Z=rD/m$. There are three possible multipliers for $|r|=1$ and two for $|r|=3$. Thus a center belongs to at most **three** rows, with no repetition in any row. Write $m_{i,D}$ for the number of rows it belongs to now. Let $B_{i,D}=1$ if the common reading has any prime divisor in $(v^{\beta_i},v^{\beta_{i+1}}]$, and zero otherwise. For $k\ge1$ set

$$
 J_k=\sum_i\sum_D B_{i,D}\,\mathbf1_{\{n_i-m_{i,D}<k\le n_i\}}.
$$

No post-interval count is used in its summand. A center contributes when its failure alone would send the count below $k$. For $k=1$, an interval can contribute only when one center belongs to **every** remaining row, so at most three rows can be present. For $k=2$ at most four rows can be present. A center with several occurrences requires one divisor test. [Section 9](#9-counting-individual-positions) reduces these two tests to lists of exactly one and two rows with a quantified error.

With $K=\lfloor L^{5\chi}\rfloor$,

$$
 \boxed{\displaystyle
 \mathbb E\sum_{k=1}^K
   |J_k-\mathbf1_{\{X<k\}}|\ll_{t,\chi,A} L^{-A}.} \tag{2}
$$

All observations stop strictly before the square root. The mesh is deliberately very fine to simplify the arithmetic estimates. This is an asymptotic reduction, with no computational speed claim.

## 2. Consequences for the first two moments and the median

With the same mesh, one obtains

$$
 \mathbb E X=\sum_{k\le K}(1-\mathbb E J_k)+O(L^{-A}),\qquad
 \mathbb E[X(X-1)]=2\sum_{k\le K}(k-1)(1-\mathbb E J_k)+O(L^{-A}). \tag{3}
$$

The proof of (2) below actually bounds the sum over $k$ with weights $1+k$. The omitted tails of (3) cost $O(L^{-A})$ by taking a sufficiently large fixed moment in the [prime-step upper sieve](../prior/RADIUS.md#2-a-bound-for-multiple-successes), since $K$ grows as a fixed positive power of $L$.

For a median upper bound it would suffice to prove, for some fixed $t$ and $0\le c<1/2$,

$$
 \limsup_{S\to\infty}\mathbb E(J_1-cJ_2)\le0. \tag{4}
$$

Indeed $\mathbb E J_2\le1+o(1)$ by (2), so the empty fraction would have upper limit at most $c$. The small-radius upper sieve supplies the other direction for median order. The Poisson comparison at $s=2C_{10}t^2$ predicts $\mathbb E J_1\to e^{-s}$ and $\mathbb E J_2\to (1+s)e^{-s}$, which would allow any $1/(1+s)<c<1/2$ when $s>1$. For the full first-radius conjecture it is enough and necessary that $\mathbb E J_1\to e^{-s}$ at every fixed $t$.

Equation (4) tests one signed average on small lists. It does not assume that the other positions or rows fail independently. It also does not establish any improvement on the genuine mean by itself. A row with one surviving competitor and the last row of a scale are highly selected. Estimating that selection is the missing arithmetic step. In contrast to [the transition calculation](flow.md), there is no initial count law or fitted kernel on the right of (2).

## 3. Deterministic start at a small power of the box size

We prove (1) for a common cutoff $y=\exp(La)$ or $y=\exp((L+\log144)a)$. These bracket the reading-specific test since $S^2<v\le144S^2$ eventually. Their $V$ values have ratio tending to one by the local product asymptotic. Write $A_u(H)$ for the count screened through a common $u$ **before** geometric exclusions. Distinctness failures cost $O_t(L^{11}/S)$ in probability by polynomial slicing, as in [the bounded-factor argument](../prior/BOUNDED_FACTORS.md#3-a-uniform-comparison-for-tuples). Every reading exceeds $h$ eventually.

Choose $z=L^\nu$ with a fixed sufficiently small $\nu>0$ depending on the desired tolerance. Uniformly for every $H$ of unit norm at all primes through $z$, we have for any prescribed $\xi>0$, by choosing $\nu$ small enough,

$$
 |A_z(H)-n_R V(z)|\le \xi n_R V(z). \tag{5}
$$

Here the box variable is $Z$. Its local pass probability is $v_p$ by multiplication by $H^{-1}$ modulo $p$. Above a sufficiently large fixed threshold, the failure fraction $\alpha_p=1-v_p$ is $O(1/p)$ by the split and inert field descriptions. Enforce the smaller primes exactly. On each block $z^{2^{-j-1}}<p\le z^{2^{-j}}$ above the threshold, $\sum\alpha_p$ is bounded by a fixed $B$ using the elementary prime counting upper bound. Use the [block inclusion-exclusion argument](../prior/BOUNDED_FACTORS.md#3-a-uniform-comparison-for-tuples) to orders $2(r+j)$ and $2(r+j)-1$. The upper product and its lower correction have independent means differing from $V(z)$ by at most $O(g e^g)V(z)$, where

$$
 g=e^{2B}\sum_{j\ge0}\frac{B^{2(r+j)}}{(2(r+j))!}.
$$

Indeed each block passes with probability at least $e^{-2B}$ and the expected gap is bounded by the corresponding factorial term. Choose $r$ large at fixed $\xi$. Every product of tested primes in the expansions is at most $D=C_0 z^{8(r+1)}$ with $C_0$ fixed, by summing $2(r+j)2^{-j}$. Each modulus occurs at most $O(1+\log\log z)$ times. Tiling the box modulo each $d\le D$ gives absolute error $O(d/R)$ in the normalized mean. Choose $\nu<1$ so $16(r+1)\nu<5$. The combined error $O(D^2(1+\log\log z)/R)$ is $o(V(z))$, proving (5).

## 4. Independent residues and a two-sided occupancy bound

Use independent **unrestricted** uniform residues for $H$ at every rational prime up to $y$, and condition on the values through $z$ being any fixed set of unit residues. For $p>3$ the two field coordinates of a split prime are independent. Put $P=L^{12}$, $\alpha=V(y)/V(z)$, $\lambda=n_R V(y)\asymp L^{10\chi}$ and $\theta=V(y)/V(P)$. For all fixed positive integers $r$,

$$
 \mathbb E_0 |A_y-\alpha A_z|^{2r}
 \ll_{r,t,\nu,\chi} \lambda^{2r}\big(L^{-\nu r}(\log L)^{20r}
        +L^{-10\chi r}\big). \tag{6}
$$

First consider $z<p\le P$. For one start, its failure roots in the random $H$ are distinct in each field except possibly when $p\mid N(Z)$ or at fixed small primes. Hence its pass probability is $v_p$ off these exceptions, and differs by a relative $O(1/p)$ otherwise. Since $0<N(Z)\ll L^{10}$, only $O_\nu(1)$ primes above $z$ divide it. Thus $\mathbb E_0 A_P=(1+O_\nu(1/z))A_z V(P)/V(z)$.

Changing one residue at $p$ changes $A_P$ by at most $C(1+R^2/p)$. Each of a bounded number of old and new roots imposes a field class on $Z$. Differences in that class have norm divisible by $p$, and disk packing gives the bound. The sum of squared change bounds is $O(P+R^4/z)=O(L^{20-\nu})$. Exposing the residues one at a time gives

$$
 \mathbb E_0 |A_P-\mathbb E_0 A_P|^{2r}\ll_r L^{(20-\nu)r}.
$$

For example, each increment of the conditional expectation has conditional mean zero and magnitude at most its change bound $d$. Convexity bounds its conditional exponential moment at real $s$ by $\cosh(sd)\le e^{s^2d^2/2}$. Multiply these estimates and integrate the resulting two-sided Gaussian tail. After scaling by $\theta$ and using $n_R V(P)\asymp L^{10}/(\log L)^{10}$ this and the mean error give the first term in (6).

Now condition on the entire list at $P$. Color its rows with a bounded number of colors so that no two of one color share a center. Greedy coloring works since each of ten centers has bounded multiplicity. For $p>P$ any two distinct centers remain distinct in each field, since cleared nonzero differences have norm $O_t(L^{10})$. Within one color each fresh field therefore removes at most one row. Its choice is independent across fields. Each row survives with probability $\theta$.

For any $j$ rows in a color the probability all survive is at most $\theta^j$, since at a field with individual loss probability $d$ we have $1-jd\le(1-d)^j$. The probability all fail is at most $(1-\theta)^j$ as well. To see this, condition on survival of one of them. At every field, redraw a choice hitting that row from the choices avoiding it, leaving all other choices intact. This realizes the conditional law and preserves all failures among the other rows. Hence their joint failure probability can only increase on conditioning on survival of that row. Subtracting the survival case and inducting proves the claimed inequality.

For the number $Y$ of survivors from $m$ rows of this color, expansion of $e^{sY}$ for $s\ge0$ in the survival indicators with coefficients $(e^s-1)^j$ gives the binomial upper bound on the exponential moment. For $s<0$ use the same argument on $m-Y$. Thus

$$
 \mathbb E_0 e^{s(Y-m\theta)}\le\exp\{m\theta(e^s-1-s)\}.
$$

Taking $s=\pm(1+m\theta)^{-1/2}$ and using the positive even series for the hyperbolic cosine gives $\mathbb E_0|Y-m\theta|^{2r}\ll_r(1+m\theta)^r$. Sum over the bounded number of colors using the power triangle inequality. Finally $\mathbb E_0(1+\theta A_P)^r\ll_r\lambda^r$ by the preceding middle-range estimate. This proves (6).

## 5. Transfer with an arbitrary inverse-log saving

Average first over all integral lattice steps $H$ with $S^2<N(H)\le4S^2$. Insert the indicator of unit norm through $z$ in the moment of (6). Its lattice average differs from the independent residue average by $O_B(L^{-B})$ for any fixed $B$, at fixed $r$. To prove this, expand the moment over at most $O_r(n_R^{2r})$ tuples with repetitions allowed. For each term, impose all its small-prime requirements through $z$ exactly. For $z<p\le y$ let a bad prime mean failure of at least one of the tuple's tests required through $y$. Its independent probability is $O_r(1/p)$ by the field description. Upper and lower inclusion-exclusion orders differing by one near $(\log L)^2$ leave an independent gap at most

$$
 (C_r\log L)^j/j!,\qquad j\asymp(\log L)^2.
$$

This beats every inverse power of $L$. Every term uses rational modulus at most
$$
 D=\left(\prod_{p\le z}p\right)y^{O((\log L)^2)}=S^{o(1)}
$$
because $\nu<1$ and $\chi>0$. Each subset of large primes gives a different modulus. Tiling the annulus costs $O(D/S)$ per modulus in normalized area, for **any** union of residues. Summing these errors and the tuples proves the transfer.

Restricting the nonnegative moment to positive prime steps loses at most a factor $O(L)$ by the [prime number theorem in fixed progressions](https://www.math.purdue.edu/~sahay5/mth598.pdf#page=9) for $1\bmod6$ and the [positive representation](../prior/geometry.md#1-when-shared-primes-force-a-chain). They all pass the small-prime condition. Choose $r$ so large that this loss and $L^A$ are absorbed by the savings in (6). Markov's inequality, (5) with a sufficiently small fixed $\xi$, and the two common cutoffs from §3 give (1). In particular, this transfer uses no distribution theorem for primes in progressions with growing modulus. It works because we discard a set whose probability is much smaller than prime density under the full lattice law.

## 6. Simultaneous flags on the fine mesh

Here a crude polylogarithmic loss is affordable. We show

$$
 \sum_i\mathbb E\binom{\sum_D B_{i,D}}{2}\ll L^{25+2\chi}w,\qquad
 \Pr(N_{1/2-w}\ne X)\ll L^{13+\chi}w. \tag{7}
$$

All constants can depend on $A,t,\chi$. The last bound also follows from [the thin annulus estimate](annulus.md) since $1/2-w$ stays above $1/3$. For the first bound we give details of how the [two-mark argument](two-marks.md) works with a vanishing initial exponent. We can drop all further prime and screen requirements in the upper count after choosing the two divisors described below.

Each flag has least prime divisor $p>\exp(L^{1-\chi})$ with $p\le12S$. Inert primes in this range dividing a norm force its element into the ideal $p\mathcal O$. For a fixed position there are $O((1+S/p)^2)$ steps in that class. After division by the prime-step count and summation over all positions this costs less than any inverse power of $L$, even after multiplying by any fixed power to accommodate all stages and pairs. Ramification is excluded.

For two flags at distinct centers order the split divisors $p\le p_2$. In the maximal order $\mathcal O=\mathbb Z[(1+\delta)/2]$ write the readings' arguments as $E_1=\pi u,E_2=xy$, with $N(\pi)=p$ and $N(x)=p_2$. Fix either ideal above $p$ and a generator $\pi$. Then
$$
 xy\equiv A_0/r_1\bmod\pi,\qquad
 A_0=r_1m_2Z_2-r_2m_1Z_1\ne0.
$$
The right side is nonzero in the residue field because $N(A_0)\ll_t L^{10}<p$. Each $x,y$ determines the step. On a dyadic block $P'\le p_2<2P'$ put $U=\sqrt{P'}$, $V=S/U$. Then $|x|\asymp U$, $|y|\asymp V$ and $U,V\gg\sqrt p$.

Put $\sigma=L^{1+\chi}w$. In normalized coordinates $x/U,y/V$ the two exponent restrictions place the pair in $O(\sigma^{-2})$ boxes of side $\asymp\sigma$ in four real dimensions. Indeed put $d=\log N(x)$, $e=\log N(y)$, each varying by $O(1)$ on the block. The first mark $\log p/\log N(E_1)$ belongs to an interval of width at most $w$ above $a$, so $\log N(E_1)$ varies by $O(w L/a)=O(\sigma)$, using $\log N(E_1)=O(L)$. Also

$$
 \log N(E_1)=d+e+2\log|r_1/r_2|+O_t(L^5/S).
$$

Thus $d+e$ is restricted to width $O(\sigma)$, and the second mark $d/(d+e)$ restricts $d$ to width $O(\sigma+wL)=O(\sigma)$. Cover the two resulting normalized annuli by $O(1/\sigma)$ squares each. This argument uses only that $\sigma$ is a fixed inverse power of $L$.

By the [elementary completion estimate, equation (3)](two-marks.md#3-distribution-in-small-residue-classes) at modulus $l=1$, the number of congruent pairs per pair of squares is
$$
 \ll \sigma^4 U^2 V^2/p + p^{-5/4}U^2 V^2 .
$$
For clarity, the length restriction in that calculation can be relaxed here. Its two Fourier absolute sums are $O((\sigma U)^2+p)$ and $O((\sigma V)^2+p)$ by the same separated dual-lattice points and disk count. Their product is $O(U^2V^2)$ since $U,V\gg\sqrt p$. The zero frequencies are bounded by $O((\sigma U)^2)$ and $O((\sigma V)^2)$ by simple lattice counting, as $\sigma\sqrt p\to\infty$. Multiplying by the same elementary $O(p^{3/4})$ nonzero Kloosterman bound and $p^{-2}$ proves the displayed estimate without a fixed positive power of $S$ in either length.

Since $p^{-1/4}=o(\sigma^4)$, summation over boxes costs $O(\sigma^2 S^2/p)$. There are $O(L)$ dyadic blocks, $\sum_{p\le12S}1/p=O(L)$ even by the harmonic sum, and $O_t(L^{20})$ possible pairs of positions. Dividing by $\gg S^2/L$ scales and summing over $O(1/w)$ intervals gives the first part of (7).

## 7. Exact accounting at one threshold

In a single stage put $b=\sum_D B_{i,D}$, let $n'$ be the next count, and let $j_k$ denote that stage's contribution to $J_k$. If $b=0$ or $1$ then
$$
 \mathbf1_{\{n_i\ge k\}}-\mathbf1_{\{n'\ge k\}}=j_k
$$
for every $k$, including when one shared center removes several rows. If $b\ge2$, each individual removal is contained in the union of removals, so the true crossing is one wherever $j_k>0$. At any one threshold the absolute discrepancy is at most $b-1\le\binom b2$ when $b\ge2$, since $0\le j_k\le b$. For the sum over thresholds, cancel one failed group's crossing indicators against the true crossings. The remaining true losses and remaining charges each sum to at most the total size of the other groups. Each group has size at most three, so the sum of absolute discrepancies is at most $6(b-1)\le6\binom b2$ for $b\ge1$. This uses no probabilistic hypothesis.

Sum over the mesh. The initial list falls below $K$ with probability smaller than every fixed inverse power of $L$ by (1). The omitted terminal interval changes any threshold with probability at most the second bound in (7). Hence, even with weights $1+k$, the expected discrepancy through $K$ is at most
$$
 O\left((1+K)L^{25+2\chi} w + K^2 L^{13+\chi}w\right)+O_B(L^{-B}).
$$
With the stated mesh, both terms are $O(L^{-A})$. This proves (2) and the weighted form used in (3). A coarser empirical mesh can always retain the actual collision term as a finite error allowance. No bound on that term supplies the needed signed estimate (4).

## 8. Formal scope and a fixed terminal cutoff

[LevelLoss.lean](../../lean/LevelLoss.lean) verifies single-row flag accounting and telescoping of finite bounds, allowing different rows to carry the same flag. [SharedLoss.lean](../../lean/SharedLoss.lean) verifies the grouped version. Its theorem `residual` gives the bound by twice the remaining group mass in §7. The recorded `all_levels` theorem uses the more general cap ten and constant twenty. The cap three and constant six here follow from the geometry in §1. The two [formal](../levels/formal.txt) [records](../levels/shared.txt) do not include any distribution estimates.

For the [explicit final interval](../levels/TERMINAL.md), replace the endpoint $1/2-w$ by a fixed $b<1/2$ above the starting exponent and partition up to $b$ with maximum width $w$. Equations (2)–(3) then apply with $X$ replaced by $N_b$ and without the omitted-interval term. This use of $b$ denotes the terminal exponent, separate from the count of failed groups in §7.

## 9. Counting individual positions

Fix $0<\chi<1/5$ and use the mesh and $K$ from §1. Count flagged positions separately, including each occurrence of a shared reading, and use only intervals starting with exactly $k$ rows. This gives
$$
 J_k^*=\sum_i\mathbf1_{\{n_i=k\}}\sum_D m_{i,D}B_{i,D}.
$$
The inner sum can be taken directly over the ten positions of each remaining row. For genuine prime steps,
$$
 \mathbb E\sum_{k=1}^K(1+k)
 \left|J_k^*-\mathbf1_{\{X<k\}}\right|
 \ll_{t,\chi,A} L^{-A}+L^{-4+20\chi}. \tag{8}
$$
In particular, for any $0<\eta<4$, take $A\ge4$ and $0<\chi\le\eta/20$ to obtain $O(L^{-4+\eta})$. Both moment identities in (3) hold with $J_k^*$ and this error. The signed criterion (4) then uses only lists of exactly one and two rows. Estimating the average on these selected lists remains open.

**Pairs at the initial cutoff.** Let $P_a$ count unordered pairs of distinct rows surviving at $a$ with at least one shared center. We claim
$$
 \mathbb E P_a\ll_{t,\chi} L^{-4+15\chi}. \tag{9}
$$
By §1 each such pair has starts $Z,5^u Z$ with $u=1$ or $2$ after ordering. At each sign the exponents of 5 for $|r|=1$ form $\{0,1,2\}$, and those for $|r|=3$ form $\{1,2\}$. The second row shifts both sets by $u$. Thus the two rows share six centers for $u=1$ or two for $u=2$, leaving $M=14$ or $18$ distinct centers respectively.

Apply the [square over ideals](../prior/PRIME_UPPER.md#3-a-square-over-ideals) to one reading at each distinct center and the step, with dimension $d=M+1$ and support
$$
 D_0=\exp(L^{1-\chi})=S^{o(1)}.
$$
Every initial survivor avoids the forbidden classes at all supported prime ideals. Indeed $D_0\le v^a$ for every reading, the underlying rational prime is at most the ideal norm, and the prime step exceeds $D_0$. Take a sufficiently large fixed small-prime cutoff $z$ as in that proof. Its boundary estimate $O_{z,d,\epsilon}((SD_0+D_0^2)D_0^{2\epsilon})$ is $S^{1+o(1)}$ for fixed $\epsilon>0$. The [denominator estimate](../prior/PRIME_UPPER.md#4-size-of-the-denominator) gives $G\gg_{z,d}(\log D_0)^d/W_z$, where
$$
 W_z=\prod_{\substack{p>z\\p\mid\Delta}}(1-d/p)^{-2}
$$
and $\Delta$ is the product of norms of cleared nonzero center differences including differences from zero. The main term of the squared sum is $O(S^2 G)$ and $G\ge1$. Bounding positive steps by the full lattice count, dividing by $G^2$ and then by $\gg S^2/L$ prime steps gives for each pair
$$
 \Pr(\text{both survive at }a)
 \ll_{z,d} W_z L^{-M+(M+1)\chi}+S^{-1+o(1)}.
$$
Each cleared difference is a fixed nonzero integer multiple of $Z$. Hence the [one-variable packing estimate](../prior/PRIME_UPPER.md#5-averaging-and-overlaps) gives $\sum_Z W_z\ll_t L^{10}$ over the box for each dilation. Since $M\ge14$ and $\chi<1$, summing proves (9).

**Accounting for repeated positions.** A failed group of size $m$ contributes one unit to each of the $m$ levels ending at $n_i$ in $J_k$, and $m$ units to level $n_i$ in $J_k^*$. Its unweighted absolute difference over all levels is $2(m-1)\le2\binom m2$. Each pair in this last count was present at $a$. Each common center can fail only once along the mesh because all rows containing it then disappear. Each pair has at most six common centers. Consequently, on every scale,
$$
 \sum_{k\le K}(1+k)|J_k^*-J_k|
 \le 12(1+K)P_a.
$$
Taking expectations, using (9) and $K\le L^{5\chi}$, then applying the weighted form of (2) proves (8). The factor $1+K$ can be omitted for unweighted sums, giving an error $O(L^{-A}+L^{-4+15\chi})$ for the two individual thresholds in (4).
