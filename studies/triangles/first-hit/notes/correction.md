# Why a search box can stay empty

**Research draft for review.** This quantitative first-hit calculation concerns a divisibility test. A version uses genuine prime scales. Its readings may still be composite. Section 7 isolates a result for genuine prime readings. These arguments have no Lean verification or independent peer review.

## 1. Statement

Use the [radius experiment](../prior/RADIUS.md). Write $\delta=\sqrt{-3}$, $\mathcal R=\mathbb Z[\delta]$, $\mathcal O=\mathbb Z[(1+\delta)/2]$ and $N(a+b\delta)=a^2+3b^2$. Put $B_R=\{a+b\delta:0<a\le R,\ |b|\le R,\ a,b\in\mathbb Z\}$. For fixed depth $q\ge0$ write $k=4q+2$ and take

$$
 \mathcal P_q=\{(1,\pm1)\}\cup\{(5^i,\pm1),(5^i,\pm3):1\le i\le q\}.
$$

A start $Z$ survives if every $N(mZ+r\delta H)$ avoids all rational primes $p\le y$. Let $X_q(R)$ count the survivors, $M_q(R)=\mathbb E X_q(R)$ and $V_q(R)=\Pr(X_q(R)=0)$. All starts see the **same** step $H$.

First take the residue experiment. The step is uniform modulo $p\mathcal R$ conditional on invertible norm at each $p\le y$, independently across primes. Write

$$
 \rho=\frac{\pi}{3\sqrt3},\quad t_p=\frac{p^2}{|(\mathcal O/p\mathcal O)^\times|},
 \quad L=L_y=\rho^{-1}\prod_{p\le y}t_p,\quad
 C_{k,y}=\rho^{-k}\prod_{p\le y}t_p^k v_{q,p},\quad
 C_k=\lim_{y\to\infty}C_{k,y},
$$

where $v_{q,p}$ is the fraction of starts modulo $p\mathcal R$ passing at step 1. The constants are positive, $L\asymp\log y$ and $C_{k,y}=C_k+O_q(1/y)$ by [the local factor computation](../prior/RADIUS.md) and [Mertens' theorem in progressions](https://people.math.carleton.ca/~williams/papers/pdf/057.pdf).

**Claim.** For $y\to\infty$, $R=tL^{k/2}$ with $t$ in a fixed compact subinterval of $(0,\infty)$, and every $\epsilon>0$,

$$
 \boxed{\log V_q(R)=-M_q(R)+\mathbf1_{q\ge1} M_{q+1}(R/5)
                    +O_{q,t,\epsilon}(R^{-2+\epsilon}).} \tag{1}
$$

For **both** means use the following expansion with fixed depth $d$, $s=4d+2$, and $T=R$ or $R/5$,

$$
 M_d(T)=\frac{C_s}{L^s}\big(2T^2+T B_d^*(T)+O_{d,\epsilon}(T^\epsilon)\big). \tag{2}
$$

The bounded function $B_d^*$ is defined in §3. Its oscillation comes from which grid points the box includes along its edge. The positive term in (1) corrects for stretches of consecutive successes.

For ten readings the first terms, in decreasing order of size, are

$$
 \log V_2(tL^5)=-2C_{10}t^2+
 \frac{2C_{14}t^2}{25L^4}
 -\frac{C_{10}t B_2^*(tL^5)}{L^5}
 +O_t(L^{-9}).
$$

The order $L^{-9}$ includes the boundary of the fourteen-reading box. For two readings there is no overlap term. For six readings the grid correction comes before the overlap.

Section 6 transfers (1), with its residue-model right side, to uniformly sampled prime scales $S^2<h\le4S^2$, $h\equiv1\bmod 6$, for $y\to\infty$ and $\log\log y\le A\sqrt{\log\log S}$ with $A$ fixed. This narrower cutoff range than in [BOUNDED_FACTORS](../prior/BOUNDED_FACTORS.md) buys a quantitative remainder. It excludes fixed powers of $S$.

## 2. A variance bound from averaging over two starts

For now let the rational cutoff $z\ge3$ be arbitrary. We prove

$$
 \operatorname{Var} X_d(T)\ll_{d,\epsilon} T^{2+\epsilon}\qquad(T\ge2), \tag{3}
$$

uniformly in $z$. A pair is separated if the two lists of centers $(m/r)Z_i$ have no common member. Centers within a single list are distinct. Only $O_d(T^2)$ pairs are not separated, including the diagonal. Their total covariance is bounded trivially.

For $p>3$ use each field $F$ over $p$ with size $Q$, taking two of size $p$ when $p$ splits and one of size $p^2$ otherwise. The step component is uniform in $F^\times$. Let $v_F$ be the survival probability of a uniform start in $F$ for any fixed nonzero step. Define $w_F(Z)$ as the probability over the step that $Z$ passes in $F$, divided by $v_F$. Let $W_F(Z_1,Z_2)$ be the analogous joint probability divided by $v_F^2$. With uniform start residues,

$$
 \mathbb E_{Z_2} W_F(Z_1,Z_2)=w_F(Z_1),\qquad \mathbb E_Z w_F(Z)=1.
$$

This follows by conditioning on the step. It also holds for $w_F(Z_1)w_F(Z_2)$ in place of $W_F$. At 2 and 3 the tests are simply $a+b$ even and $3\nmid a$. Keep both tests exactly, with combined normalized factor 3 times their indicator per start.

Expand the products of the joint and separate factors as products of $1+g_F$, respectively with

$$
 g_F=W_F-1\quad\text{or}\quad g_F=w_F(Z_1)w_F(Z_2)-1.
$$

In either expansion $\|g_F\|_\infty\ll_d 1/Q$ and $\mathbb E|g_F|\ll_d Q^{-2}$. Indeed outside finitely many small fields, the $2s$ centers are nonzero and distinct in the field except on $O_d(1/Q)$ of residue pairs. In the generic case $W_F=(1-2s/(Q-1))/(1-s/Q)^2=1+O_d(Q^{-2})$, and the separate product has the same first-order cancellation. Even in the exceptional case the number of forbidden step residues is at most $2s$. Enlarge constants for the fixed small fields.

Index an expansion term by a subset of fields, equivalently a squarefree ideal $\mathfrak a$ of norm $D=\prod Q$. Include the two fixed small tests. For each subset, the **difference** between its joint and separate terms has zero uniform mean and zero marginal after averaging either start. This follows field by field by the preceding identity and the Chinese remainder theorem. Both terms have uniform absolute mean at most $O_d(K^{\omega(\mathfrak a)}/D^2)$ and supremum at most $O_d(K^{\omega(\mathfrak a)}/D)$, with $K$ fixed and $\omega$ counting the selected fields.

For $D\le T^2$ the box distribution of each start modulo the selected fields and 6 has density $1+O(\sqrt D/T)$ relative to uniform. Indeed the coset lattice in $\mathcal R$ has index $36D$ by CRT. It contains $12\mathfrak a$, whose fundamental cells have diameter $O(\sqrt D)$ since the Eisenstein ring is principal. Each coset is a bounded union of translates of this latter lattice. Only boundary cells cost an error, $O(T/\sqrt D+1)$ points per coset. Dividing by the mean count gives the assertion.

Average the difference over **all** pairs. In the product of the two densities the constant and the two single-error terms vanish. Thus the cost at this subset is

$$
 \ll_d \frac{D}{T^2}\frac{K^{\omega(\mathfrak a)}}{D^2}.
$$

Removing the nonseparated pairs costs at most the same order by the supremum bound. These costs sum to $O_{d,\epsilon}(T^{-2+\epsilon})$, since $\sum_{\mathfrak a} K^{\omega(\mathfrak a)}/D^{1+\eta}$ over squarefree ideals converges for every $\eta>0$.

For $D>T^2$ work only on separated pairs. With the centers and zero cleared of denominators, let $\Delta$ be the product of norms of their pairwise differences. It is a nonzero integer $\ll_d T^{O_d(1)}$. Generic fields have $g_F=O_d(Q^{-2})$, and every exceptional field lies over a fixed small prime or divides $\Delta$. Thus for $0<\eta<1$ the absolute tail is at most

$$
 T^{-2+2\eta}\prod_F (1+Q^{1-\eta}|g_F|)
 \ll_{d,\eta,\xi} T^{-2+2\eta}\Delta^\xi
$$

for every $\xi>0$. The generic factors have summable excess and the exceptional ones over $p$ together cost at most $p^\xi$ for sufficiently large $p$. Choose $\eta,\xi$ small enough. The estimate is uniform in the upper cutoff.

Restoring the probabilities multiplies the normalized difference by $(\prod_{p\le z}v_{d,p})^2\le1$. Multiplying by the number of pairs and adding the omitted pairs proves (3). No probabilistic independence between different starts was assumed.

## 3. Resolving the boundary of the grid

For the one-start calculation let $d$ be fixed. For $F$ above $p>3$, let $\nu_F$ count the distinct nonzero $m/r$ in $F$ over the list $\mathcal P_d$. Multipliers zero in the field never forbid a unit step. Thus $v_F=1-\nu_F/Q$. If $Z$ is nonzero in the field, $\nu_F$ unit steps are forbidden. If it is zero, none are forbidden. Consequently

$$
 w_F(Z)=1-\pi_F+\pi_F Q\mathbf1_{Z=0\bmod F},
 \qquad \pi_F=\frac{\nu_F}{(Q-\nu_F)(Q-1)}.
$$

These $\pi_F$ lie in $[0,1]$. Independently select fields with probabilities $\pi_F$. This is an auxiliary random choice for evaluating a product. First restrict to $p\le y$. Write $g$ for the product of rational primes for which **all** fields above $p$ were selected, and $e$ for the product of split primes for which just one field was selected. The selected ideal has norm $g^2 e$. Its divisibility condition on $Z$ is $a=gx,\ b=gw$ and $x\equiv\kappa w\bmod e$ with $\kappa^2\equiv-3\bmod e$, using the selected roots and the Chinese remainder theorem.

Let $N_{e,\kappa}(M)$ count integral $1\le x\le M,\ |w|\le M$ satisfying this congruence, $x+w$ even and $3\nmid x$. Write $N_1$ when $e=1$. Because $g$ is coprime to 6,

$$
 M_d(T)=\frac{C_{s,y}}{L^s}\,3\mathbb E\big[g^2 e\,N_{e,\kappa}(\lfloor T/g\rfloor)\big]. \tag{4}
$$

We show that replacing $eN_{e,\kappa}$ by $N_1$ in this expectation costs $O_{d,\epsilon}(T^\epsilon)$. For any $\eta>0$ the probability of a particular $(g,e,\kappa)$ is $\ll_{d,\eta}g^{-4+\eta}e^{-2+\eta}$. Indeed a single field is selected with probability $O_d(Q^{-2})$ and fixed constants to the number of prime factors are absorbed in the small powers.

Fix $g\le T$ and write $M=\lfloor T/g\rfloor$. For $e>4M^2$ the congruence would require $e\mid x^2+3w^2$ with $0<x^2+3w^2\le4M^2$. The omitted $N_1$ term thus costs $O_{d,\eta}(g^{-2+\eta}M^{4\eta})$ after summing that tail, allowing $O_\eta(e^\eta)$ choices of roots.

For $1<e\le4M^2$ apply additive orthogonality to the congruence. The zero frequency gives $N_1/e$. For each nonzero $u\bmod e$, separate $x$ into classes modulo 6 and $w$ into classes modulo 2. The two geometric sums are bounded by constants times $e/|h_1|$ and $e/|h_2|$, where $h_1,h_2$ are least absolute residues of $6u,2\kappa u$ modulo $e$. Both are nonzero and

$$
 e\mid h_1^2+3h_2^2,\qquad
 |N_{e,\kappa}(M)-N_1(M)/e|\ll e\sum_{u\ne0}\frac1{|h_1h_2|}.
$$

In (4) the two powers of $e$ cancel the probability bound apart from $e^\eta$. For fixed $0<|h_i|\le2M^2$ there are $O_\eta(M^{4\eta})$ possible divisors $e$ by the elementary divisor bound, $O_\eta(e^\eta)$ roots per divisor, and at most one $u$ per root and divisor. The double harmonic sum contributes $O(\log^2(2M))$. Taking $\eta$ sufficiently small and summing $g^{-2+\eta}$ proves the replacement. When $g>T$ both counts vanish.

Now $N_1(M)=(M-\lfloor M/3\rfloor)(M+1/2)+O(1)$ by counting the two parities in complete blocks of six and a bounded remainder. For real $T$ define

$$
 B_d^*(T)=\mathbb E\left[g\left(1+(\lfloor T/g\rfloor\bmod3)-4\{T/g\}\right)\right], \tag{5}
$$

with $\{x\}$ the fractional part and the selection extended to all primes. Expanding $3g^2 N_1(M)$ gives $2T^2$ plus $T$ times the integrand and an error $O(g^2)$, also when $M=0$. The probability of $p\mid g$ is $O_d(p^{-4})$, so $\mathbb E g^2<\infty$. By independence and bounded first moment the tail of (5) from primes above $y$ costs $O_d(\sum_{p>y}p^{-3})$. This and the bound on $C_{s,y}$ prove (2).

**Sign at depth zero.** For integer $T$ the contribution if $g=1$ is $1+(T\bmod3)$. At depth zero the probabilities of including 5 and 7 in $g$ are $2/(23\cdot24)$ and $(2/(5\cdot6))^2$. For $p\ge11$ they are at most $8/p^4$. Hence $\sum p\Pr(p\mid g)<0.09$ using $\sum_{n\ge11} n^{-3}\le1/200$. Expanding the expectation over nonempty subsets gives $\mathbb E[g\mathbf1_{g>1}]<e^{0.09}-1<0.1$. Since nontrivial $g\ge5$, the deviation of (5) from $1+(T\bmod3)$ is at most $3(1+1/5)\cdot0.1=0.36$. In particular the linear correction to the two-reading mean is positive at every integer radius. This gives a mechanism for the [observed small-grid effect](../validation/README.md#small-grids). It supplies no finite error bar for that experiment.

## 4. A run of successes counts once

For $q\ge1$ write $Z=5^i W$ with $W$ indivisible by 5 in $\mathcal R$. The test at $i$ uses the central pair of positions with offsets $\pm1$ at level $i$ and all four positions with offsets $\pm1,\pm3$ at levels $i+1,\ldots,i+q$. A hit at $i$ and a hit at $i+1$ together use exactly the positions of a depth-$(q+1)$ hit at $i$. If two hit indices differ by at most $q$, they force every intervening hit. This follows directly by taking the union of their levels.

If two surviving starts share a center $(m/r)Z$, their ratio is positive and of the form $5^u3^v$ with $v\in\{-1,0,1\}$. The test at 3 makes each first coordinate prime to 3, so $v=0$. Thus shared centers are precisely shared signed positions, and these occur only on the same orbit within $q$ levels. The conclusion holds as soon as the test at 3 has been imposed.

Count a **run ending** at a successful $Z$ if $5Z$ lies outside the box or fails. The exact number of endings is

$$
 D_q(R)=X_q(R)-X_{q+1}(R/5). \tag{6}
$$

It vanishes exactly when $X_q(R)$ vanishes. Two endings cannot share a position. For $q=0$ use every successful start as an ending and omit the subtraction everywhere. Distinct depth-zero starts have no common position.

## 5. Separating the large primes

In the residue experiment condition on all tests through $z=R^8<y$. Write $n$ for the number of surviving starts at depth $q$ in $B_R$ and $n'$ for those at depth $q+1$ in $B_{R/5}$, taking $n'=0$ at depth zero. We have $n'\le n$ by (6).

For each field $F$ above $z<p\le y$, all the distinct signed positions of the $n$ starts forbid distinct nonzero unit residues of the step. Indeed those residues are $-mZ/(r\delta)$ and clearing denominators gives nonzero norms $O_q(R^2)$ for centers and their nonzero differences. Section 4 deals with identically equal centers. Write $m_0\le kn=O_q(R^2)$ for the number of positions. In this field at most one of them can fail, each with probability $a=1/(Q-1)$.

Replace this one-field experiment by $m_0$ independent Bernoulli failures of probability $a$. The total variation cost is $O(m_0^2 a^2)$. Indeed the mass on multiple failures is at most $\binom{m_0}{2}a^2$, and the total absolute difference at single failures is $m_0a(1-(1-a)^{m_0-1})$. These also bound the change at zero. Sum over fields by replacing them one at a time. Since $\sum_{p>z,F\mid p} (Q-1)^{-2}\ll 1/z$, the total error for the conditional void probability is $O_q(R^{-4})$.

In the replacement each distinct position independently survives the remaining tests with probability

$$
 \theta=\prod_{z<p\le y}\prod_{F\mid p}(1-1/(Q-1))
        =\frac{L_z}{L_y}(1+O(1/z))\ll_q\frac{\log R}{L}.
$$

Here $L_z$ denotes the normalization with cutoff $z$. The product comparison follows by comparing with $1-1/Q$ in each field. The mean number of endings given the small tests is exactly

$$
 \Lambda=n\theta^k-n'\theta^{k+4}\ge0.
$$

Within a single orbit having $m$ candidate starts in the original box, the mean number of endings $\lambda$ is at most $m\theta^k$. Distinct endings within $q$ levels are impossible. At larger gaps their two basic windows are disjoint, so the probability of two endings is at most $\theta^{2k}$, even when the ending conditions themselves are dependent. The first two inclusion–exclusion bounds show that the orbit void probability differs from $e^{-\lambda}$ by at most $\binom m2\theta^{2k}+\lambda^2/2$. Orbits are independent in the replacement, and the sum of $m^2$ over them is $O(R^2)$, since pairs at distance $i$ start within $B_{R/5^i}$. Multiplying and telescoping the probabilities gives

$$
 V_q(R)=\mathbb E e^{-\Lambda}+O_q(R^{-4}+R^2\theta^{2k}).
$$

The variance bound (3) applies to both $n$ and $n'$. Hence $\operatorname{Var}\Lambda\ll R^{2+\epsilon}\theta^{2k}$, which is $O(R^{-2+\epsilon})$ after using a smaller initial $\epsilon$ to absorb logarithms. Taylor's theorem on the nonnegative half-line bounds $|\mathbb E e^{-\Lambda}-e^{-\mathbb E\Lambda}|$ by half this variance. For a single window, or two consecutive ones, the true remaining probability differs from the independent probability by $O_q(1/z)$ using the same replacement with at most $k+4$ positions. Therefore

$$
 \mathbb E\Lambda=M_q(R)-\mathbf1_{q\ge1}M_{q+1}(R/5)+O_q(R^2/z).
$$

The means are bounded by (2), so taking the logarithm preserves the stated error. This proves (1) in the residue experiment.

## 6. Transfer to prime scales with sifted readings

Let $H=c+d\delta$ have prime norm $h$ in the specified shell with positive $c,d$. For counting boxes, randomizing over $\pm H,\pm\bar H$ changes nothing, since negation permutes offsets and conjugation reflects $b$. Use these randomized representatives throughout the transfer. Write $E(\mathfrak a)$ for the largest absolute discrepancy of a unit class probability from $1/\Phi(\mathfrak a)$ for the step modulo $\mathfrak a$. We use just the unweighted estimate

$$
 \sum_{N\mathfrak a\le S^{1/2}} E(\mathfrak a)\ll_B(\log S)^{-B}
 \quad\text{for every fixed }B>0 \tag{7}
$$

over squarefree ideals prime to 6. This is the case $K=1$ of [BOUNDED_FACTORS §2](../prior/BOUNDED_FACTORS.md), from [Pollack, Lemma 2.3](https://www.pollack-math.net/titchmarsh-final.pdf#page=4) applied to prime elements with modulus $2\mathfrak a$. The extra residue $1\bmod 2\mathcal O$ selects the four representatives in $\mathcal R$. The count of inert prime elements removed per modulus is $O(S)$, negligible after summation and normalization by the shell size $\asymp S^2/\log S$.

**A deterministic bound for the small tests.** Uniformly in every admissible step through $z=R^8$,

$$
 n\ll_q R^2/(\log R)^k. \tag{8}
$$

Here are details to keep the estimate uniform even when the moment order grows. Use split primes $p$ above a sufficiently large fixed threshold and through $U=D^{1/(16k)}$, with $D=R^{1/10}$. The $k$ forbidden start residues in each field are distinct, since the step is a unit. In the start plane the failure indicator $I_p$ has mean $\alpha_p=1-(1-k/p)^2$. Put $u_p=(\alpha_p-I_p)/(1-\alpha_p)$, $b_p=\alpha_p/(1-\alpha_p)$. Choose the threshold so $|u_p|\le1$. Extend by products over squarefree integers composed of these primes. With $G=\sum_{d\le D} b_d$, including the unit term, each survivor contributes $G^2$ to the sum of $(\sum_{d\le D}u_d)^2$ over the box. On complete periods the products have mean zero unless the two indices agree, and then mean $b_d$. Incomplete tiles at modulus $[d,e]\le D^2$ cost $O(RD^2)$ points per pair. Thus

$$
 nG^2\le |B_R|G+O(RD^4).
$$

Under probabilities proportional to the unrestricted products $b_d$, the mean log divisor is $\sum\alpha_p\log p\le 2k\sum_{p\le U}\log p/p\le4k\log U$ for large $U$ by the elementary factorial bound. So at least half the product mass has $d\le D$. The split-prime Mertens product gives $G\gg_q\prod (1-k/p)^{-2}\gg_q(\log R)^k$, proving (8).

**Truncating the number of endings.** In the residue model, any simultaneous $j$ endings need $kj$ distinct positions by §4. Given the small tests, their probability in the original field law is at most $\theta^{kj}$, since $1-kj/(Q-1)\le(1-1/(Q-1))^{kj}$ at each larger field. Impossible tuples contribute zero. Thus

$$
 \mathbb E\left[\binom{D_q(R)}j\ \middle|\ H\text{ through }z\right]\le(n\theta^k)^j/j!\le C_{q,t}^j/j!
$$

where the first bound is conditional on the small tests and the last bound is uniform by (8). Take $J=\lceil 6\log R/\log\log R\rceil$. The successive Bonferroni sums of orders $J-1,J$ for the void differ by $O(R^{-5})$ in this model.

**Transferring both sums.** Expand the intersection of $j\le J$ ending events by inclusion–exclusion over the possible successor hits. This gives at most $2^j$ terms, each requiring at most $2kJ$ positions to pass. Tests at 2 and 3 are deterministic. For every other field through rational prime $y$, the union of forbidden unit classes has size at most $2kJ$. Its independent failure probability is at most $2kJ/(Q-1)$. The sum of these probabilities is at most $C_k' J\log\log y$ for large $y$ by the prime reciprocal sum.

Apply Bonferroni again, this time over failed fields, at consecutive orders $U_0-1,U_0$ with $U_0=\lceil C J\log R\rceil$. Since $\log R\asymp_k\log\log y$, a sufficiently large fixed $C$ makes their gap in the independent model at most

$$
 \left(\frac{e C_k' J\log\log y}{U_0}\right)^{U_0}\le R^{-4J-10}.
$$

The squarefree ideal of any selected set of fields has norm at most $y^{2U_0}\le S^{1/2}$ eventually under the cutoff assumption. It identifies its selected fields uniquely. Its failed classes are a union of at most $(2kJ)^{U_0}$ unit classes by CRT. Thus (7) transfers each inner sum with error $\ll_B (2kJ)^{U_0}(\log S)^{-B}$. Sandwiching the desired intersection between the two sums costs this error plus the independent gap. No independence for the true step is used.

Even after summing over at most $(C'R^2)^J$ terms from both outer expansions, the inner gaps cost $O(R^{-5})$. The entire multiplier of the estimate (7) is at most

$$
 \exp(O_{q,t}((\log R)^2))\le(\log S)^{O_{q,t,A}(1)}.
$$

Here $U_0\log(2kJ)=O((\log R)^2)$ is important. Choosing $B$ sufficiently large transfers both outer sums to accuracy $O(R^{-5})$. They sandwich the desired void probability for prime scales. This proves (1) for that probability with the residue-model means on the right.

All readings exceed $h$ eventually, since $R$ grows more slowly than every positive power of $S$. Requiring distinct readings within a start changes the answer by $O_q(R^2\log S/S)$ at most. At fixed $Z$, different positions have different quadratic polynomials in $c,d$ by their quadratic or linear coefficients. Each equality thus occupies $O(S)$ integer points by slicing, against $\asymp S^2/\log S$ step points. This error is smaller than the remainder in (1).

## 7. What survives for genuine primes

Return to actual prime readings greater than 7, distinct within a start and different from $h$. In this section write $X_q^{\rm prime}$ for their count.

**An exact identity at every scale for ten readings.** Take any eligible prime $h=c^2+3d^2$, $c,d>0$. Let $P$ count the starts $Z\in B_{R/5}$ such that both $Z$ and $5Z$ give ten-prime successes. Then

$$
 P=X_3^{\rm prime}(R/5)+E,\qquad
 E=\#\{Z\text{ counted in }P:b=0,\ d=21a\}\le1. \tag{9}
$$

The two windows share six positions. Each has ten distinct prime readings, so their union has fourteen prime positions. The only possible accidental equality is between a position exclusive to the first and one exclusive to the second.

To prove it, the first exclusive positions have $(m,r)=(1,\pm1),(5,\pm3)$ and the last have $(125,r')$ with $r'=\pm1,\pm3$. A prime greater than 7 represented by $N$ has exactly four representations obtained by independent coordinate signs, as recalled in [RADIUS §1](../prior/RADIUS.md). Hence an equality forces signs $\sigma,\tau\in\{1,-1\}$ with

$$
 (m-125\sigma)a=3(r-\sigma r')d,\qquad
 (m-125\tau)b=-(r-\tau r')c. \tag{10}
$$

At $h=7$ we have $d=1$ and the first equation gives $a\le18/120<1$. Otherwise both $a,b$ are divisible by 7 by the [modulo-seven calculation](../../lean/SevenFilter.lean) for a prime scale and a successful first stretch. The first right side is nonzero, so $7\mid d$, since $0<|r-\sigma r'|\le6$. Then $7\nmid c$, forcing $r=\tau r'$ and $b=0$. Now $\tau=-\sigma$ and $(m-125\sigma)a=6rd$. Also $3\nmid a$, since the readings avoid 3. Thus $m-125\sigma$ must be divisible by 3. For $m=5$ we have $|r|=3$, so in fact $9\mid (m-125\sigma)$ would be necessary. Neither $-120$ nor $130$ satisfies that condition. For $m=1$ only $\sigma=-1$ works and positivity gives $r=r'=1$, $d=21a$. Conversely these conditions make the two readings equal by (10). This proves (9). The exceptional arrangement achieves two successes in [two certified examples](exceptions.md) above the finite Lean range.

**Corollary for the entire finite Lean range.** The exceptional case has $b=0$ so $a$ is even by the test at 2. Also $7\mid a$, hence $a\ge14$ and $d\ge294$. Thus $h\ge 1+3\cdot294^2=259{,}309$. For every eligible $h\le250{,}000$ and every radius, counting adjacent ten-prime pairs is exactly equivalent to counting fourteen-prime starts at one fifth the radius. This deduction uses the arithmetic above. The archived Lean proof covers a separate ten-prime existence statement.

For example, $h=75{,}211=56^2+3\cdot155^2$ has adjacent ten-prime starts $(448,0)$ and $(2240,0)$. They share exactly six primes and give the [fourteen-prime witness](../../data/inner14.txt). The [finite check](../checks/check_correction.py) also tests every recorded outer witness.

![The four primes exclusive to each start and six shared primes at scale 75,211.](overlap.svg)

**How often can any two ten-prime hits share a reading?** Write $L_0=2\log S$ and take $R=tL_0^5$ at fixed $t>0$. Let $A_R$ denote this event at a uniformly sampled prime scale in the shell. Then, using the upper bounds of [RADIUS §§2–4](../prior/RADIUS.md),

$$
 \Pr(A_R)=\mathbb E X_3^{\rm prime}(R/5)+O_t(L_0^{-8})
          \ll_t L_0^{-4}. \tag{11}
$$

Indeed put $M=25R$ and discard the two strips $c\le M$ or $d\le M/3$. Their relative size is $O_t(M\log S/S)$ by counting lattice points in strips. Outside them every position can be written $N(U+r\delta H)$ with $U$ of positive first coordinate and both coordinates bounded by $M$. The ranges for $|r|=1,3$ are disjoint since $M=o(S)$. The coordinate signs of the argument are $(-\operatorname{sgn}r,\operatorname{sgn}r)$. Thus equality of prime norms forces the two arguments to agree up to a common sign. The negative sign would negate the positive first coordinate of $U$, so the signed positions must coincide. This applies to the union of all the windows in the box.

Consequently two successes sharing a reading lie one or two levels apart, and §4 forces an adjacent pair. The fourteen distinct readings follow from the same sign argument, or (9). The converse holds without discarding strips. Put $Y=X_3^{\rm prime}(R/5)$. The upper sieve gives $\mathbb E Y\ll_t L_0^{-4}$ and $\mathbb E[Y(Y-1)]\ll_t L_0^{-8}$ by using $k=14$ and $u=(R/5)^2/L_0^{14}$ in [RADIUS (2)](../prior/RADIUS.md). Apply $0\le\mathbb E Y-\Pr(Y>0)\le\mathbb E[Y(Y-1)]/2$ to finish.

This reduction gives no positive lower bound for the fourteen-prime mean. In particular, (11) cannot supply the coefficient $2C_{14}t^2/25$ for actual primes. The main open problem is to estimate simultaneous primality at **separated** starts. Neither the large-field replacement nor (7) justifies continuing the sieve up to the square roots of the readings.

## 8. Verification scope

Run the [finite checker](../checks/check_correction.py) with Python 3 and SymPy. Its [output](../checks/check_correction.txt) covers local factor identities, small lattice counts, the possible equality configurations and recorded prime witnesses. The limiting arguments and their transfer rely on the proofs above. They are outside the finite checker.
