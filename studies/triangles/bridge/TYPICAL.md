# Prime patterns at almost every prime scale

[Review, precedent and bounds](REVIEW.md) · [Alternative reduction](REDUCTION.md) · [Typeset source](PrimeScales.tex) · [Finite inequality in Lean](../lean/OrderedMoments.lean) · [Numerical study](README.md)

Compile the typeset source twice with XeLaTeX. Only the finite inequality in Section 6 has been checked in Lean. We make no priority claim.

**Question**  Choose the step of a geometric pattern first. Can we then find many starting points for which every specified position gives a different prime? Counting all patterns together could hide a concentration on a few lucky steps. We count pairs of patterns sharing a step to rule this out.

**Status**  This note gives a deduction for review from [Kai, Theorem 12.1](https://arxiv.org/pdf/2306.16983v5#page=54), as stated in the preprint. It does not reprove that input. The finite searches play no role in the proof. The shared-prime second moment follows the method of [Ford, Green, Konyagin and Tao, Lemma 2.1(i) and §6](https://annals.math.princeton.edu/wp-content/uploads/annals-v183-n3-p04-p.pdf#page=24). Their setting is rational prime progressions. This argument treats prime norms.

## 1. Statement

Put $\delta=\sqrt{-3}=i\sqrt3$, $R=\mathbb{Z}[\delta]$, $K=\mathbb{Q}(\delta)$ and $N(z)=z\bar z$. For a midpoint $Z=a+b\delta$ and a step parameter $H=c+d\delta$, the actual step is $2\delta H$. Its squared length is $12h$, where $h=N(H)=c^2+3d^2$. We call the multiplier $h$ the scale.

A pattern $\mathcal P$ is a fixed list of $k\ge2$ integer pairs $(m_i,r_i)$ with $m_i>0$ and pairwise distinct ratios $r_i/m_i$. The required values are

$$
 L_i=m_i Z+r_i\delta H,\qquad N(L_i)=(m_i a-3r_i d)^2+3(m_i b+r_i c)^2.
$$

Call the pattern *admissible* if for every rational prime $p$ some $z\in R/pR$ satisfies

$$
 p\nmid \prod_{i=1}^k N(m_i z+r_i\delta).
 \tag{1}
$$

The witness $z$ may depend on $p$. This is a test with $H=1$.

**Theorem**  Fix an admissible $\mathcal P$, a real $B>0$ and a bounded rectangle $U$ of positive area in $(a,b)$ coordinates whose closure avoids the origin. Let $S\to\infty$ and $T=S(\log S)^B$. For each $A>0$, apart from at most $O_{\mathcal P,U,A,B}(S^2/(\log S)^A)$ exceptional primes among

$$
 S^2<h\le4S^2,\qquad h\equiv1\pmod6,
$$

the following holds for *every* $H\in R$ with $N(H)=h$. The number of integer pairs $(a,b)\in TU$ for which $h,N(L_1),\ldots,N(L_k)$ are distinct rational primes is

$$
 C_{\mathcal P}\,\frac{\operatorname{area}(U)\,T^2}{(2\log T)^k}
 \left(1+O_{\mathcal P,U,A,B}\!\left(\frac1{\log T}\right)\right).
 \tag{2}
$$

Here $C_{\mathcal P}>0$ depends only on the pattern. Areas are coordinate areas. Logarithms are natural. We count midpoints, retaining their orientation.

**Example**  Four centered stretches by five require 18 primes. Take $(1,\pm1)$ and $(5^j,\pm1),(5^j,\pm3)$ for $1\le j\le4$. Section 8 checks admissibility at every fixed depth.

**Reading the quantifiers**  Fix the positions first. Then choose a large eligible prime scale. The proportion of scales for which the conclusion can fail tends to zero. At a successful scale one may choose any representation of that scale and then find many midpoints. A particular prime can still be exceptional. The theorem gives no uniform guarantee as the number of positions grows.

## 2. Analytic input and the shared step

The maximal order is $\mathcal{O}=\mathbb{Z}[(1+\delta)/2]$. The index of $R$ in $\mathcal{O}$ is two. Our variables run over integer coordinates of $R$, whereas the prime weights and their normalization use $\mathcal{O}$. This distinction matters at 2.

Following [Kai, §5, equations (5.1)–(5.2) in the HTML edition](https://arxiv.org/html/2306.16983v5#S5), for $x\in\mathcal{O}$ put $\Lambda_K(x)=\log \mathrm{N}\mathfrak p$ if $(x)=\mathfrak p^e$ for a nonzero prime ideal and $e\ge1$, and set it to zero otherwise, including at $x=0$. Here $\mathrm{N}\mathfrak p=|\mathcal{O}/\mathfrak p|$. In particular, if $N(x)$ is a rational prime then $\Lambda_K(x)=\log N(x)$. Put

$$
 \rho=\operatorname*{Res}_{s=1}\zeta_K(s),\qquad
 t_p=\frac{p^2}{|(\mathcal{O}/p\mathcal{O})^\times|}.
$$

**Input from [1]**  Use the following fixed-map case of [Kai, Theorem 12.1](https://arxiv.org/pdf/2306.16983v5#page=54). Take $t,n\ge2$ and fixed integral linear maps $\psi_i:\mathbb{Z}^n\to\mathcal{O}$. Suppose $\psi_i(\ker\psi_j)$ has finite index in $\mathcal{O}$ for each ordered pair $i\ne j$. For a convex $\Omega\subset[-X,X]^n$ and any fixed $D>1$, the formula is

$$
 \sum_{x\in\Omega\cap\mathbb{Z}^n}\prod_{i=1}^t\Lambda_K(\psi_i(x))
 =\frac{\operatorname{vol}(\Omega)}{\rho^t}\prod_p\beta_p+
 O_D\!\left(\frac{X^n}{(\log X)^D}\right),
 \tag{3}
$$

where

$$
 \beta_p=t_p^{\,t}\Pr_{x\in(\mathbb{Z}/p\mathbb{Z})^n}
 \left(p\nmid\prod_{i=1}^t N(\psi_i(x))\right).
$$

All finite probabilities use the uniform distribution. Fixed maps and the field are suppressed in error constants. This uses the ideal $\mathcal{O}$ with its integral basis. Fixed coefficients meet the size bound for sufficiently large $X$. Remarks 12.2–12.3 give the basis convention and the rational norm test.

## 3. The three sums

Write $\mathcal H_S=\{H\in R:S<|H|\le2S\}$, with coordinate area $W=3\pi S^2/\sqrt3$, and put $V=\operatorname{area}(U)T^2$. Define

$$
 F(H)=\sum_{(a,b)\in TU\cap\mathbb{Z}^2}\prod_{i=1}^{k}\Lambda_K(L_i(Z,H)),\qquad
 P_j=\sum_{H\in\mathcal H_S}\Lambda_K(H)F(H)^j\quad(j=0,1,2),
$$

with the zeroth power interpreted as 1. For $P_1,P_2$ use $1+jk$ maps on $2+2j$ coordinates. Include $H$ *once* and each $L_i(Z_\ell,H)$ for $1\le\ell\le j$. The midpoints vary separately. Subtract the closed inner ellipse times the boxes from the closed outer ellipse times the boxes, applying (3) to each convex product with $X\asymp T$.

**Rank check**  On the kernel of $L_i$ take $(Z_\ell,H)=(-r_i\delta v,m_i v)$ for $v\in R$. Another position in that copy attains $(r_jm_i-m_jr_i)\delta v$ and $H$ attains $m_i v$. Across copies, or on the kernel of $H$, vary only the target midpoint to attain $m_jv$. Each displayed image contains a rank-two lattice because the multipliers are nonzero. This verifies all ordered pairs. In particular, a position repeated across copies causes no rank defect. Even when $Z_1=Z_2$ for some summands, the variables in the maps remain independent.

**Why $H$ stays variable**  If we fix $H$ before applying (3), all the linear parts on the sole midpoint have trivial kernel. The rank hypothesis fails. The moment bounds give the conclusion for most steps instead.

## 4. Why the local factors multiply

Let $u_p$ be the proportion of $H\in R/pR$ with $p\nmid N(H)$ and let $v_p$ be the proportion of $z\in R/pR$ passing (1). If $p\nmid N(H)$ then $H^{-1}=\bar H/N(H)$ exists in $R/pR$, even when this ring is not a field. Multiplication by $H^{-1}$ permutes the midpoint residues, and

$$
 N(m_iZ+r_i\delta H)=N(H)\,N(m_iZH^{-1}+r_i\delta)\pmod p .
$$

Thus for each such $H$, a whole copy passes with probability $v_p$. The $j$ copies use independent midpoint residues. We never assume independence of the positions within one copy. The local factor is exactly

$$
 \beta_{p,j}=t_p^{1+jk}u_pv_p^j=(t_pu_p)(t_p^kv_p)^j.
 \tag{4}
$$

**Constants**  Set $C_0=\rho^{-1}\prod_p t_pu_p$ and $C_{\mathcal P}=\rho^{-k}\prod_p t_p^k v_p$.
For odd $p$ the inclusion $R\to\mathcal{O}$ induces an isomorphism modulo $p$, so $t_pu_p=1$. At 2 exactly two of the four coordinate pairs have odd norm, while $\mathcal{O}/2\mathcal{O}$ is the field of four elements. Hence $t_2u_2=2/3$ and $C_0=2/(3\rho)$.

For completeness, omit the finitely many primes dividing $6\prod_i m_i\prod_{i<j}(m_i r_j-m_j r_i)$. At a remaining split prime the two field coordinates each exclude $k$ different residues of $z$, since the ratios are distinct modulo $p$. At an inert prime the field of size $p^2$ excludes $k$ different elements. Consequently

$$
\begin{array}{c|cc}
 &v_p&t_p\\ \hline
 \text{split}&(1-k/p)^2&(1-1/p)^{-2}\\
 \text{inert}&1-k/p^2&(1-1/p^2)^{-1}
\end{array}
$$

and $t_p^k v_p=1+O_k(p^{-2})$. The omitted factors are positive by (1). Both products therefore converge absolutely to positive numbers.

**A local check**  For four stretches by five, $v_7=1/49$. Indeed $\delta$ has roots $2,-2$ modulo 7. In either coordinate the first six ratios $\pm1,\pm1/5,\pm3/5$ run through every nonzero residue. Thus the only surviving midpoint is $z=0$ in both coordinates, which also passes every later row.

**Checking the normalization**  In the complex plane $\mathcal{O}$ is a triangular lattice of covolume $\sqrt3/2$. Its covering radius $1/\sqrt3<1$ gives Euclidean division by rounding a quotient to the nearest lattice point. Thus every nonzero ideal is principal with six generators. Counting lattice points in $|z|\le\sqrt x$ and dividing by six gives $\pi x/(3\sqrt3)+O(\sqrt x)$ ideals of norm at most $x$. Partial summation gives $\rho=\pi/(3\sqrt3)$, so $C_0W=6S^2$. This explicit evaluation is optional.

## 5. The zeroth moment and the main terms

Formula (3) requires at least two maps. Apply it to the two projections $H,H'$ on independent copies of the shell, using inclusion-exclusion on the two ellipses in each variable. The rank condition follows by varying the other projection, and each local factor is $(t_pu_p)^2$. We obtain

$$
 P_0^2=(C_0 W)^2+O_D(S^4/(\log S)^D).
$$

Dividing the difference of squares by $P_0+C_0W\ge C_0W\asymp S^2$ gives the needed estimate for $P_0$. Combining it with (3)–(4) gives, for $j=0,1,2$,

$$
 P_j=C_0W(C_{\mathcal P} V)^j+O_D\!\left(T^{2+2j}(\log T)^{-D}\right).
 \tag{5}
$$

## 6. Few steps can have an atypical count

Let $\mu=C_{\mathcal P} V$. Expanding the weighted square and substituting (5) gives

$$
\begin{aligned}
 \sum_{H\in\mathcal H_S}\Lambda_K(H)(F(H)-\mu)^2
 &=P_2-2\mu P_1+\mu^2 P_0\\
 &\ll_D T^6(\log T)^{-D}.
\end{aligned}
$$

Indeed the main terms add to $C_0W(\mu^2-2\mu^2+\mu^2)=0$. Each error has the displayed order or smaller because $\mu\asymp T^2$.

If $h=N(H)$ is prime, its weight is $\log h\asymp\log T$. Hence each such $H$ with $|F(H)-\mu|\ge V/\log T$ contributes at least a constant times $T^4/\log T$ to this nonnegative sum. The number of these bad representations is at most

$$
 O_D\!\left(T^2(\log T)^{1-D}\right)
 =O_D\!\left(S^2(\log S)^{2B+1-D}\right).
 \tag{6}
$$

Take $D>A+2B+2$. Discard a prime scale if even one representation is bad. This cannot discard more primes than there are bad representations. All remaining representations satisfy $F(H)=C_{\mathcal P} V+O(V/\log T)$.

**Finite inequality**  More explicitly, if $|P_j-C_0W\mu^j|\le e_j$, then the number $E$ of terms with weight at least $q>0$ and deviation at least $d>0$ satisfies

$$
 qd^2 E\le e_2+2\mu e_1+\mu^2e_0.
$$

The accompanying [Lean file](../lean/OrderedMoments.lean) checks this algebraic implication under stated arithmetic laws. The estimates (3) and (5) are analytic inputs to that implication.

## 7. From prime weights to distinct rational primes

Fix a remaining $H$. Throughout the prescribed box, $|Z|\asymp T$ and $|H|=O(S)=o(T)$. Thus $|L_i|\asymp T$ uniformly. In particular $N(L_i)>h$ eventually.

**Higher powers**  An image with nonzero weight and nonprime norm has norm $p^e\ll T^2$ for a rational prime $p$ and $e\ge2$. This includes a prime ideal of residue degree two. There are $O(T\log T)$ possible pairs $(p,e)$ since $p\ll T$ and $e\ll\log T$. For each pair at most two prime ideals lie above $p$, the norm fixes the ideal exponent, and each nonzero principal ideal has exactly six generators, since the units of $\mathcal{O}$ are the six solutions of $N(u)=1$. Each $L_i$ is injective in $Z$, so $O_{\mathcal P}(T\log T)$ midpoints suffice to cover these losses.

**Coincidences**  For $m_i\ne m_j$, the difference $N(L_i)-N(L_j)$ has a nonzero $a^2$ coefficient. For equal $m_i=m_j=m$ its linear part in $(a,b)$ is $6m(r_i-r_j)(bc-ad)$, nonzero since $H\ne0$. Fixing one coordinate and solving in the other gives $O(T)$ grid points per tie.

Together the deletions cost $O(T(\log T)^{k+1})=o(V/\log T)$ in weight. Each remaining contributing midpoint has weight

$$
 \prod_i\log N(L_i)=(2\log T)^k(1+O(1/\log T)).
$$

Dividing the remaining mass by this uniform estimate proves (2).

## 8. Consequences for the original question

**How many scales?**  Each prime $h\equiv1\bmod 6$ has exactly four signed representations by $c^2+3d^2$. For instance, equation (1) of Hirschhorn [2] gives twice the difference of the counts of divisors congruent to 1 and 2 modulo 3 for odd $h$. Both divisors $1,h$ are in the first class. Conversely, a prime $h>3$ represented by this norm is odd and $1\bmod3$, hence $1\bmod6$.

By (5), $P_0\sim C_0W$. The higher-power argument in section 7 removes $O(S(\log S)^2)$ weight for step norms that are not prime. The remaining sum is exactly four times the sum of $\log h$ over eligible primes in the shell. Since $\log h=2\log S+O(1)$, their number is asymptotic to $3S^2/(4\log S)$. Choosing $A>1$ makes the exceptional proportion tend to zero.

**Every fixed centered depth**  Choose the parents $(1,\pm1)$. At each stretch by five the midpoint is multiplied by five and the interior offsets are $-3,-1,1,3$. Retaining the central pair repeats this rule. After $n$ stretches the list has $2+4n$ positions, with distinct reduced fractions. At $p=2$ and at every $p\ge7$ use $z=0$ in (1), since the norms become $3r_i^2$. At $p=3$ use $z=1$ since $3\nmid m_i$. At $p=5$ the same choice gives $4$ for the parents and $3r_i^2\bmod5$ for the interiors. All choices work. This proves the 18-position application for $n=4$.

**Obstruction in the reverse direction**  If (1) fails at $p$, division by $H$ forces some norm to be divisible by $p$ whenever $h\ne p$ is prime. All the norms in the theorem's box eventually exceed $p$. Thus the local test is necessary as well as sufficient for the stated asymptotic regime.

## 9. A bound on how far to search

For any fixed admissible pattern with *all* $r_i\ne0$, the same proof works in a smaller box. Put $T_-=S/(\log S)^B$ and $V_-=\operatorname{area}(U)T_-^2$. For all but $O_A(S^2/(\log S)^A)$ eligible primes, uniformly over their representations, the number of successful midpoints in $T_-U$ is

$$
 C_{\mathcal P}\,\frac{V_-}{(2\log S)^k}\left(1+O(1/\log S)\right).
$$

Indeed, use $X\asymp S$ in (3). The variance is now $O_D(S^6/(\log S)^D)$. At deviation $V_-/\log S$ the exceptional bound is $O_D(S^2(\log S)^{4B+1-D})$. Take $D>A+4B+2$. Since $N(L_i)/h\to 3r_i^2>1$ uniformly, the weights use $2\log S$ and the deletion cost $O(S(\log S)^{k+1})$ is $o(V_-/\log S)$.

Let $R_{\min}(h,H)$ denote the minimum of $\max(a,|b|)$ over all successful integer midpoints with $a>0$, or infinity if none exist. For $U=[1/2,1]\times[0,1/4]$ the count in $T_-U$ tends to infinity outside the exceptional sets. Hence for almost all eligible primes, uniformly over $H$,

$$
 R_{\min}(h,H)\ll_{\mathcal P,B}\frac{\sqrt h}{(\log h)^B}.
$$

Here $S\asymp\sqrt h$ and $\log S\asymp\log h$. One can cover the primes by the disjoint shells $S=2^j$. Summing the exceptional bounds geometrically gives relative density zero.

**Limits**  Both depth and $B$ must be fixed first. No numerical threshold is supplied. The argument does not decide success for an individually prescribed prime or for the shortest step $h=1$, which lies outside the theorem.

## Further consequences and limits

* A finite collection of boxes can be used together by a union bound. Choose one of four small boxes about the signed axes so that $\langle Z,\delta H\rangle$ is positive and comparable to $|Z||H|$. Then values increase along each fixed row for large $S$ by differentiating the norm in its offset. Here $T=S(\log S)^B$. The step $(-6d,2c)$ is primitive in the [difference lattice](../paths/DILATION.md) $D=\{(u,v):3\mid u,\ u+v\equiv0\pmod2\}$. Each vector of $D$ has norm divisible by 12. Division of the step by $j>1$ within $D$ would give $j^2\mid h$. In the ambient integer lattice the step is divisible by 2. Its relative length is of order $(\log S)^{-B}$.
* We can even require the direction to approach vertical. For fixed $E>0$ take $1.2S<c<1.4S$, $S/(\log S)^E<d<2S/(\log S)^E$. This box lies in the shell eventually. The two-independent-map argument there, discarding higher powers as above, gives order $S^2/(\log S)^{E+1}$ prime-norm steps. Choose $A>E+2$. Almost all of these directions support the whole prescribed pattern. This does not fix $d=1$.
* For any fixed $B,U$, one exceptional set can serve all finite admissible lists **on the dyadic shells $S=2^n$**, with list-dependent thresholds. Use the bad representations defined before (6), independently of $A$. Each list's exceptional set has finite sum of $(\log h)^m/h$ for every fixed nonnegative integer $m$, by choosing $A>m+1$. Enumerate lists by $j\ge1$. For each discard a finite initial segment of its exceptional set so that the remaining sum with $m=j$ is below $2^{-j}$. The union of these tails has all those sums finite, hence relative density zero in the eligible primes. Outside it each fixed list works eventually. This gives no explicit rate for increasing depth.
* A single prescribed scale can remain exceptional at its own size. This proof does not supply infinitely many starts for any one fixed $H$, does not settle $h=1$, and gives no numerical prediction for the small scales in [the experiment](README.md).

## References

[1] W. Kai, [*Linear patterns of prime elements in number fields*](https://arxiv.org/abs/2306.16983v5), arXiv:2306.16983v5, pp. 2, 16, 54–55. See Theorem 12.1 and Remarks 12.2–12.3.

[2] M. D. Hirschhorn, [*Three classical results on representations of a number*](https://www.mat.univie.ac.at/~slc/wpapers/s42hirsch.pdf), eq. (1).
