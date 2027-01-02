# Fivefold chains and the conditional cost of extending a pattern

Research draft. The chain identities concern actual primes. The numerical constants concern the congruence tests and a version with small prime divisors excluded. The final reduction describes additional estimates that remain open for prime readings. The supporting arguments use the earlier project notes *The first successful radius for centered fives* (RADIUS), *Ten readings with bounded numbers of prime factors* (BOUNDED_FACTORS), and *What can be bounded for genuinely prime readings?* (PRIME_UPPER).

## 1. When shared primes force a chain

Fix $H=c+d\sqrt{-3}$ with $c,d>0$ and $h=c^2+3d^2>7$ prime. Write $Z=(a,b)$ with $0<a\le R$, $|b|\le R$, all coordinates integral. A depth $q$ start uses the readings
$$
 F_{i,r}(Z)=(5^ia-3rd)^2+3(5^ib+rc)^2,
 \qquad (i,r)\in\mathcal P_q,
$$
where $\mathcal P_q$ has $i=0,r=\pm1$ and $1\le i\le q,r=\pm1,\pm3$. Set $k_q=4q+2$. Write $X_q(R)$ for the number of starts whose readings are distinct primes above seven, different from $h$.

**Rigidity.** For $q\ge1$ the following alternative conditions each suffice.

* Neither $c$ nor $d$ is divisible by seven. The radius is unrestricted.
* $\min(c,d)> 5^q R$.

For any two successful starts at this depth, even the same start, equality of two readings forces
$$
 r=s,\qquad 5^i Z=5^j Z'.
 \tag{1}
$$
In particular, a prime cannot occur twice accidentally.

**Proof.** A prime $p>7$ represented by $x^2+3y^2$ determines $(|x|,|y|)$ uniquely. Here is an elementary check. Neither coordinate is zero, and $x/y$ and $x'/y'$ are roots of $u^2=-3$ modulo $p$. Change the sign of $x'$ if needed so $p\mid xy'-x'y$. The absolute determinant of $(x,\sqrt3y),(x',\sqrt3y')$ is at most $p$, so $|xy'-x'y|\le p/\sqrt3<p$. Parallelism and equal length give the claim.

For the first condition, successful starts have $7\mid a,b$. Indeed, at each root of $u^2=-3\bmod7$ the six values $r/5^i$ from the first two levels exhaust the nonzero residues. Since $c+du$ is a unit, the only surviving value of $a+bu$ is zero at both roots. The two coordinates of any reading thus reduce to $(-3rd,rc)$ modulo seven. Equality up to independent signs forces $s=\pm r$, since 1 and 3 are different up to sign modulo seven. Each coordinate is nonzero modulo seven, so the two signs must both be $s/r$. Subtracting the offset terms and using $a,a'>0$ forces $s=r$ and proves (1).

For the second condition put $B=5^qR$. Norms of the arguments in the complex plane, meaning their absolute lengths, are in intervals of radius $2B$ about $|r|\sqrt{3h}$. Since $\sqrt h>2B$, the intervals for 1 and 3 are disjoint. Each coordinate has the sign of the corresponding offset. Equal lengths thus imply $|s|=|r|$ and the coordinate signs again change together. The same proof applies to any labels with $5^i\max(a,|b|)\le B$, even at deeper levels. In particular, under this second condition any such two different positions at one start automatically have different values when they are prime.

**Size of the exceptional set.** Take the shell $S^2<h\le4S^2$ of eligible primes, with uniform weights. The first condition alone holds on an asymptotic fraction $2/3$. Indeed the 36 unit residue pairs modulo seven lose six with $c=0$ and six with $d=0$. The fixed modulus case of BOUNDED_FACTORS §2 applies to the four representatives together, and the test is invariant under sign and conjugation.

For fixed $q$ the second condition fails on a fraction
$$
 \ll_q \min\left(\frac{R\log S}{S},\frac{R+\sqrt S}{S}\right)\quad(R\ge1).
$$
Counting the two strips as lattice points gives the first bound after division by the shell size $\asymp S^2/\log S$. For the second bound take $R\le S$ and enlarge the strip width to $5^q(R+\sqrt S)$. Use the upper sieve square in RADIUS §4 for the single norm $h$ with $\kappa=1$, no excluded differences, and $D_0=\lfloor S^{1/10}\rfloor$. For clarity, each fixed split prime $p$ beyond a constant has forbidden proportion $1-(1-1/p)^2$. With the weights $g_d,G$ there, the square of $\sum_{d\le D_0}g_d$ equals $G^2$ on survivors. Its sum over either rectangle is area times $G$ plus $O_q(SD_0^4)$ by the same complete-block count. Each side has length $O_q(S)$, so the boundary estimate $O_q(S[d,e])$ per pair remains valid. The bound $G\gg\log S$ from the same section gives $O_q(S(R+\sqrt S)/\log S)$ survivors. For $R>S$ the result is trivial. Thus (1) holds simultaneously across the entire box on a fraction tending to one for every $R=o(S)$. This is a probability statement about exceptional scales. It does not bound their contribution to the expected count of pairs in large boxes.

## 2. All sizes of connected components

Join two distinct depth-$q$ successes when they share a prime label. Under either condition above, every component consists of a consecutive chain
$$
 Z_0,5Z_0,\ldots,5^{n-1}Z_0.
$$
Two vertices in the same chain are joined exactly when their indices differ by at most $q$. Put
$$
 T_m=X_{q+m-1}(R/5^{m-1}),\qquad m\ge1.
$$
Then $T_m$ counts the consecutive segments of length $m$ in all chains, including segments of longer chains. Consequently
$$
 \#\{\text{chains of length exactly }m\}=T_m-2T_{m+1}+T_{m+2}.
 \tag{2}
$$
In particular $T_1-T_2$ counts all components, and $\sum_{\ell=1}^q T_{\ell+1}$ counts all unordered pairs sharing any prime. This extends the earlier two-start identity in the overlap note.

**Proof.** By (1) an edge forces a dilation by $5^\ell$ with $1\le\ell\le q$. Conversely such successes share their common central pair. Their two lists in the coordinates of the smaller start cover exactly the levels from 0 through $q+\ell$. All readings in this union are prime and no extra equality is possible by (1) applied to the two original lists. Every intermediate dilation must therefore be a success. A connected path stays on one orbit and cannot skip a missing exponent. A segment of $m$ consecutive successes has union exactly the depth $q+m-1$ list. Distinctness follows again by applying (1) to the original depth-$q$ windows containing any two positions. Conversely the longer list gives the entire segment, and its radius restriction is exactly that needed to keep the largest vertex in the box. A chain of length $n$ contributes $\max(n-m+1,0)$ such segments, proving (2) by second differences.

A small illustration comes from $h=75\,211$, $(c,d)=(56,155)$. The earlier list at $(448,0)$ gives fourteen distinct primes. It contains the three depth-one windows starting at $(448,0),(2240,0),(11200,0)$, with ten distinct primes in either two adjacent windows together. This example verifies the segment construction directly. It does not satisfy either sufficient condition for a global classification of this box.

## 3. Extending through two adjacent windows

Take $q\ge2$. For the moment require only that each reading pass the same test, with no distinctness condition. Write $E_j(V)$ for the event that every position at depth $j$ passes at start $V$. Define
$$
 A=E_{q-1}(Z),\quad B=E_{q-1}(5Z),\quad T=E_{q-2}(5Z),\quad U=E_q(Z).
$$
Then $A\cap B=U$ and the shared list of positions is exactly the one tested by $T$. Each of $A,B$ adds **four** positions to this common list, independent of depth. For nonzero probabilities define
$$
 D_q=\frac{\Pr(A\cap B\mid T)}{\Pr(A\mid T)\Pr(B\mid T)}
     =\frac{\Pr(U)\Pr(T)}{\Pr(A)\Pr(B)}.
 \tag{3}
$$
At $q=1$ use three disjoint pairs $V_1,V_2,V_3$ of positions, with $(i,|r|)=(0,1),(1,1),(1,3)$. Define $D_1=\Pr(E_1(Z))/\prod_j\Pr(V_j\text{ passes})$.

**Congruence calculation.** At each rational prime $p$ take any fixed step of unit norm modulo $p$ (meaning invertible norm) and a uniform $Z$ modulo $p$. Test avoidance of zero modulo $p$ at all positions. Combine independently over $p\le y$. Write $K_q$ for the limit of $D_q$ as $y$ tends to infinity in this experiment. For $p\ge7$ define
$$
 \nu_j=\#\{r5^{-i}\bmod p:(i,r)\in\mathcal P_j\},\qquad
 (Q,e)=\begin{cases}(p,2)&p\equiv1\bmod3,\\(p^2,1)&p\equiv2\bmod3.\end{cases}
$$
A depth-$j$ list survives with probability $(1-\nu_j/Q)^e$, since each field coordinate must avoid the indicated slopes scaled by a unit. The same is true after replacing $Z$ by $5Z$. Each individual pair in the first stretch has $\nu=2$. The local factors in $K_q$ are therefore
$$
 d_{1,p}=\left(\frac{1-\nu_1/Q}{(1-2/Q)^3}\right)^e,\qquad
 d_{q,p}=\left(\frac{(Q-\nu_q)(Q-\nu_{q-2})}{(Q-\nu_{q-1})^2}\right)^e\quad(q\ge2).
$$
At 2 and 3 every pair tests the same conditions $a+b$ even and $3\nmid a$, respectively. The two local factors for $D_1$ are 4 and $9/4$, those for $D_q$ at $q\ge2$ are 1. At 5 only the unscaled original pair can fail, hence every factor is 1. Scaling every start by 5 preserves these ratios, even at 5. Equivalently $K_q=C_{k_q} C_{k_{q-2}}/C_{k_{q-1}}^2$ for $q\ge2$ in the local normalization of RADIUS §1. The correction for testing $5Z$ instead of $Z$ is $25/23$ in both numerator and denominator.

| Final readings | Rigorous enclosing interval for $K_q$ |
|---:|---:|
| 6 | 0.891006 to 0.891011 |
| 10 | 22.033898 to 22.034017 |
| 14 | 3.182202 to 3.182220 |
| 18 | 0.977991 to 0.977997 |
| 22 | 0.702103 to 0.702108 |
| 26 | 0.377144 to 0.377147 |

For ten readings the factor at seven is exactly 25. Subject to the shared pair passing at seven there are 25 possible residues for $Z$. Either full six-reading test requires the same one of those residues, $Z=0\bmod7$. Conditioning also on this residue replaces the factor 25 by 1. The remaining ratio lies between **0.881355 and 0.881361**. Much of the apparent positive association thus comes from a single deterministic restriction. In particular an assumption of positive association after that restriction would give the wrong sign in this model.

**Certification.** The checker uses directed integer rounding, to units of $10^{-28}$, through $M=10^6$. For $p>M>6\cdot5^q$ the slopes are distinct, since the nonzero cross differences have absolute value at most $6\cdot5^q$. For $q\ge2$ each factor is then $(1-16/(Q-s)^2)^e$ with $s=4q-2$. For $q=1$ take $s=0$. Before the exponent $e$ the deficit from 1 is $(12/Q^2-8/Q^3)/(1-2/Q)^3\le16/Q^2$. Thus the tail product is at most 1 and at least
$$
 1-\frac{32}{6(j-s)}-\frac{64}{3M^3},
$$
where $j$ is the largest integer at most $M$ congruent to 1 modulo 6. Indeed sum the split deficits over all $j+6n$, $n\ge1$, by the integral test and use $p^2-s\ge p^2/2$ for the inert terms. The checker also allows the small additional error in the next section and rounds the displayed endpoints outwards.


## 4. Prime steps with small divisors excluded

The following deduction uses the prime-step distribution and block comparison of BOUNDED_FACTORS §§2–3. Choose the prime scale uniformly in the shell and $Z$ independently uniformly in the box $R=t(2\log S)^{k_q/2}$, $t>0$ fixed. Test only that each reading has no rational prime divisor $\le y$. The following statements hold at depths $q=1,\ldots,6$.

* If $y\to\infty$ and $\log y=o(\log S)$ then $D_q\to K_q$.
* For $y=S^{1/360}$ every subsequential limit of $D_q$ lies in the displayed interval. This also holds for the conditional ten-reading ratio with $7\mid a,b$ imposed. This second result is a bound on the limit inferior and superior, without a convergence claim.

These statements include the simultaneous scaling of all starts by five. They do not assert primality of the readings.

**Proof.** Work separately with each list used in (3) or the three-pair version. Let $m$ be its number of positions. Average over the four step representatives, which preserves each probability because the lists are symmetric and the box permits both signs of $b$. For the independent unit-step model at a fixed start, let $W_y(Z)$ be the probability of passing through $y$. Then
$$
 \frac{1}{|B_R|}\sum_{Z\in B_R} W_y(Z)
   \sim L_y^{-m}C_{\rm list},
 \qquad L_y=\rho^{-1}\prod_{p\le y}t_p
$$
in the notation of RADIUS §1. This is the one-start argument of RADIUS §§3–5. For clarity, each list has distinct slopes and has the same nonvanishing local tests at small primes. For a fixed finite product, average over the box modulo its modulus. Multiplication by an invertible step permutes midpoint residues and gives the uniform local factors just computed. At all sufficiently large primes not dividing $N(Z)=a^2+3b^2$ the normalized step factors are $1+O_m(1/p^2)$. Those dividing $N(Z)$ have size $1+O_m(1/p)$. For squarefree $e$ on such primes the fraction of starts with $e\mid N(Z)$ is $O(2^{\omega(e)}/e)$ by the lattice packing bound of RADIUS §3. Expansion therefore gives bounded moments of $\prod_{p\mid N(Z)}(1+A/p)$ for fixed $A$ and expected tail $\sum_{p>z,p\mid N(Z)}1/p=O(\sum_{p>z}1/p^2)$. Truncation and Cauchy–Schwarz justify the asserted limit. The same argument allows restricting the midpoint to $0\bmod7$, by including that condition in the fixed product. In every ratio the powers of $L_y$ and all normalization factors cancel, leaving precisely the local product in §3.

For the true step each position excludes at most one unit class of the step at each ideal above a rational prime $p\ge5$, since the step coefficient is $r\sqrt{-3}$. This remains true for the scaled starts. Apply the block comparison of BOUNDED_FACTORS §3 with $m\le26$, block mass bound $B=19>26\log2$, and its fixed small cutoff sufficiently large. Its upper and lower factors multiplying $W_y$ are $e^g$ and $1-ge^g$ with
$$
 g=e^{20}\sum_{i\ge0}\frac{19^{2(r+i)}}{(2(r+i))!}.
$$
The additive errors averaged over the starts are $O_A((\log S)^{-A})+O(y^{-1/2})=o(L_y^{-m})$ for $A>26$. In the first case choose $r=\lfloor\sqrt{\log S/\log y}\rfloor$. The support is $S^{o(1)}$ and $g\to0$. In the second take $r=86$, so $(4r+4)/360<0.995$. Bounding $e^{20}<3^{20}$ and the series by a geometric sum with the first consecutive-term ratio gives $g<10^{-80}$. Hence the limiting lower and upper multiplicative factors for each probability lie between $1-2g$ and $1+2g$. Allowing three probabilities on each side gives a relative error less than $10^{-76}$ in the ratios. No effective starting scale is provided.

## 5. What would suffice for genuine primes?

Keep the same uniform scale and midpoint with $R=tL^5$, $L=2\log S$. In this section the test at one position means a prime above seven different from $h$. First allow repeats. The following are **sufficient missing inputs**, each at this same radius.

1. At both $Z$ and $5Z$, each of the three individual pairs in §3 passes with probability $\gg L^{-2}$. In each case the three-pair ratio $D_1$ stays bounded below by a fixed positive number.
2. The genuine ten-reading ratio $D_2$ in (3) stays bounded below by a fixed positive number.

Indeed the first input gives $\Pr(A),\Pr(B)\gg L^{-6}$. The central pair has $\Pr(T)\ll L^{-2}$ by the single-start upper sieve of RADIUS §§3–4 with the two distinct centers $\pm5Z$. It uses one extra norm for $h$, and nonzero center differences are fixed multiples of $Z$, so the same packing argument applies. The second input would give
$$
 \Pr(U)=D_2\frac{\Pr(A)\Pr(B)}{\Pr(T)}\gg L^{-10}.
$$
The exceptional scales in §1 have probability $O(R\log S/S)=o(L^{-10})$, so at this precision repeated values can be discarded. The number of available starts is $\sim2t^2L^{10}$. Therefore $\liminf\mathbb E X_2(R)>0$, sufficient for a positive proportion by the second-moment bound in PRIME_UPPER §1. The same proof works directly from lower bounds for the two six-reading probabilities and the ten-reading ratio.

This reduction localizes the needed correlations. It does not prove either missing input. The constants in §3 cannot be substituted for genuine prime correlations. Even a positive proportion would leave the precise distribution open.
