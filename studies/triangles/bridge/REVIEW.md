# Which prime scales can work?

## 1. What survived the review

**Choosing the pattern first matters.** For each fixed pattern that passes the divisibility tests of Section 2, the argument gives many starting points at almost every eligible prime scale. The stronger claim that every such pattern works at every eligible scale is false. One scale shows both outcomes.

| Take scale 7 | Result | Reason |
|:--|:--|:--|
| Two stretches by five | Ten distinct primes | A verified starting point exists |
| One stretch by seven | Impossible | A required value is divisible by 7 |

**The rule.** Write $\delta=\sqrt{-3}$ and $N(a+b\delta)=a^2+3b^2$. Choose a prime $h\equiv1\pmod6$ and integers $c,d$ with $H=c+d\delta$ and $N(H)=h$. The actual step $2\delta H$ has squared length $12h$. For an integer midpoint $Z=a+b\delta$ a position $(m,r)$ gives

$$
N(mZ+r\delta H)=(ma-3rd)^2+3(mb+rc)^2.
$$

Require the readings to be distinct primes, different from $h$. A pattern $\mathcal P$ consists of $k\ge2$ pairs with positive integer $m$, integer $r$ and distinct ratios $r/m$. Centered fives start at $(1,\pm1)$ and add $(5^j,\pm1),(5^j,\pm3)$ at round $j$.

**The missing scale.** At $h=7$ use $(c,d)=(2,1)$ and $(a,b)=(1340,100)$. The first pair is $1{,}832{,}461$ and $1{,}818{,}781$. All eight later readings also pass. This completes the first 611 eligible primes through 10,000. A [corrected search](MINIMUM.md) now gives ten distinct primes for **all 2,556 eligible scales through 50,000**, with $\max(a,|b|)\le390866$. The earlier screen discarded some valid starts. Its positive witnesses still work, but many first radii changed. This correction affects the finite search statistics only.

**The failure.** A sevenfold first stretch adds $(7,r)$ with $r=\pm1,\pm3,\pm5$. When $h=7$, every new reading is a multiple of 7, for every midpoint. The list passes the scale-independent local test in Section 2. It fails precisely where that test alone ceases to apply.

**What remains open.** All centered fives avoid this particular obstruction. We have no proof that every eligible prime works for them. The [original argument](TYPICAL.md) uses Kai's number field estimate. We found no fatal gap in the deduction as stated. This is an internal mathematical review. The full proof has neither external peer review nor end-to-end formal verification.

**Reader's guide.** Section 2 gives an exact local test. Sections 3 and 4 bound the chance of a short search succeeding. Section 5 strengthens the positive result. Section 6 identifies the closest published precedents and explains how to repeat the checks.

## 2. Which prime can obstruct the step?

Call $\mathcal P$ admissible if for every prime $p$ some midpoint modulo $p$ makes every reading nonzero modulo $p$ at $H=1$. The midpoint can change with $p$.

**Finite criterion.** The following conditions together are equivalent to admissibility.

1. For every pair, $\gcd(m,r)=1$ and $3\nmid m$.
2. A single $\varepsilon\in\{0,1\}$ satisfies $m\varepsilon+r\equiv1\pmod2$ for every pair.
3. For each prime $p\equiv1\pmod6$ with $p\le k$, the residues $r/m\bmod p$ from pairs with $p\nmid m$ omit at least one element of $\mathbb F_p$.

**Proof.** A common prime divisor of $m,r$ kills that position. At 2 the norm reduces to $m(a+b)+r$, and at 3 to $(ma)^2$. For $p\ge5$ with $p\equiv2\pmod3$, the ring $\mathbb Z[\delta]/p$ is the field of $p^2$ elements. Take $Z=1$. The two coefficients of $m+r\delta$ cannot vanish together. For $p\equiv1\pmod6$ the two roots $\pm t$ of $x^2=-3$ give independent field coordinates $a\pm tb$. This splitting follows from the existence of a nontrivial cube root of unity. In either coordinate a pair with $p\mid m$ imposes no restriction. Each other pair excludes one value, with duplicates exactly when the ratios agree. More than $k$ residues cannot be covered.

**Now fix the step.** Suppose the list is admissible and $N(H)=h$ is an eligible prime. For all $p\ne h$, dividing the midpoint by the unit $H$ modulo $p$ reduces the test to $H=1$. At $p=h$ exactly one field coordinate of $H$ vanishes. Both vanishing would force $h^2\mid N(H)$. Write $\nu$ for the number of distinct ratios modulo $h$ with $h\nmid m$. The exact count of surviving midpoint residues modulo $h$ is

$$
\begin{cases}
0 & \text{if some }h\mid m,\\
(h-1)(h-\nu) & \text{otherwise}.
\end{cases}
$$

Indeed, in the zero coordinate all positions reduce to $m$ times the midpoint coordinate. In the other coordinate division by the step still works. Thus $h\mid m$ for some pair is the only additional local obstruction. It forces an actual failure because the reading is divisible by $h$ and must be prime and different from $h$. Avoiding a local obstruction alone gives no existence theorem at a prescribed $h$.

**One correction.** The step $(-6d,2c)$ is primitive in the intended difference lattice $D=\{(u,v)\in\mathbb Z^2:3\mid u,\ u+v\text{ even}\}$. Norms in $D$ are divisible by 12, so dividing the step by $j>1$ within $D$ would give $j^2\mid h$. In the ambient lattice it is divisible by 2.

**Why 7 was different.** For two centered fives, $\nu=6$ at 7. At other prime scales both coordinates of $Z$ must vanish modulo 7 to avoid factors of 7. At scale 7 there are six surviving residues, none equal to zero. The sevenfold list is admissible by the criterion, including at 7 where only the parents exclude residues. Yet $7\mid m$ defeats it at scale 7. More generally, for any eligible $q$ the admissible list $(1,\pm1),(q,1)$ fails at $h=q$.

## 3. How often can a very short search work?

Take a fixed pattern with every $r_i\ne0$. Write $\mathcal H(S)$ for the eligible prime scales $S^2<h\le4S^2$. Let $R_*(h)$ be the smallest $\max(a,|b|)$ over successful midpoints with $a>0$ and **any** representation $H$ of $h$. Assign infinity if none exist.

**Proposition for review.** Uniformly for $R\ge1$ and sufficiently large $S$,

$$
\frac{\#\{h\in\mathcal H(S):R_*(h)\le R\}}{\#\mathcal H(S)}
\ \ll_{\mathcal P}\ \min\!\left(1,\frac{R^2}{(\log S)^k}\right).
$$

For 18 readings with nonzero offsets, searching out to $o((\log S)^9)$ therefore reaches a vanishing fraction of the scales. This is a necessary scale of effort in terms of coordinate radius. It gives no guarantee that a search of radius $(\log S)^9$ will succeed. The constants depend on the pattern. This argument is separate from Kai's estimate.

**Proof.** It suffices to consider $1\le R\le\sqrt S$, since beyond that the bound is trivial for fixed $k$ and large $S$. Fix $Z$ in the search box. Then $0<|Z|\le2R$. Vary the step coordinates $c,d$ within $[-2S,2S]^2$. At a success in the shell all $\kappa=k+1$ prime norms, including $N(H)$, exceed $D=\lfloor S^{1/10}\rfloor$ because

$$
|m_iZ+r_i\delta H|\ge\sqrt3 S-2m_i R.
$$

**Sieve in the step coordinates.** Keep split primes $p\equiv1\pmod6$ above $10\kappa$ which do not divide

$$
N(Z)\prod_i m_i r_i \prod_{i<j}(m_i r_j-m_j r_i).
$$

In each field coordinate the step must avoid zero and the $k$ distinct nonzero values $-m_i Z/(r_i\delta)$ evaluated there. Thus the fraction of forbidden steps is $\alpha_p=1-(1-\kappa/p)^2$. With $I_p$ the indicator of that forbidden set, put

$$
w_p=\frac{\alpha_p}{1-\alpha_p},\qquad
g_p=\frac{\alpha_p-I_p}{1-\alpha_p}.
$$

Over a full residue square $g_p$ has mean zero and mean square $w_p$. Also $|g_p|\le1$ since $\alpha_p<1/2$. On every successful step $g_p=w_p$ for all retained $p\le D$. This last restriction matters because a larger sieving prime might itself be a required reading.

**Why the exponent is $k/2$.** The search has order $R^2$ candidate midpoints. Each of the $k$ readings costs one power of the logarithm in the sieve bound, once the step itself is required to have prime norm. More precisely, for any $f(S)\to\infty$, the fraction of eligible scales with a success by radius $(\log S)^{k/2}/f(S)$ is $O_{\mathcal P}(f(S)^{-2})$. If this radius falls below one the fraction is zero.

## 4. Completing the small-radius bound

**Square the sum.** Extend $w_p,g_p$ by products to squarefree $d$ built from retained primes, including $w_1=g_1=1$. Write $G=\sum_{d\le D}w_d$ on this support. For $d,e\le D$, the mean of $g_dg_e$ modulo $\ell=\operatorname{lcm}(d,e)$ is zero unless $d=e$, when it is $w_d$. This follows by the Chinese remainder theorem. In the square of side $4S$, incomplete blocks cost $O(S\ell)$ points since $\ell\le D^2<S$. Thus

$$
\sum_{|c|,|d'|\le2S}\left(\sum_{d\le D}g_d(c,d')\right)^2
\ll S^2G+SD^4 .
$$

Each success contributes $G^2$. As $G\ge1$ there are $O(S^2/G)$ possible steps for this $Z$.

**Size of the sieve.** Put $Y=D^{1/(8\kappa)}$. Give squarefree products of retained $p\le Y$ probabilities proportional to $w_d$. Each prime is included with probability $\alpha_p$. So $\mathbb E\log d\le 2\kappa\sum_{p\le Y}(\log p)/p\le4\kappa\log Y$, by counting prime factors in $\lfloor Y\rfloor!$ and using $\lfloor Y/p\rfloor\ge Y/(2p)$. Markov's inequality leaves at least half the weight below or at $D$. Hence

$$
G\ge\tfrac12\prod_{p\le Y\ \mathrm{retained}}(1-\kappa/p)^{-2}
\gg_{\mathcal P}\frac{(\log S)^\kappa}{W(N(Z))},
\qquad W(n)=\prod_{\substack{p\mid n\\p\equiv1\bmod 6}}(1+C_\kappa/p).
$$

Indeed $(1-\kappa/p)^{-2}\ge(1-1/p)^{-2\kappa}$ there. The product of $(1-1/p)^{-2}$ over split primes up to $Y$ is $\gg\log Y$ by [Williams, Theorem 1](https://people.math.carleton.ca/~williams/papers/pdf/057.pdf) for progression $1\bmod6$. The finitely many exclusions from the list cost a constant. A sufficiently large $C_\kappa$ covers the factors lost at primes dividing $N(Z)$.

**Average over midpoints.** Expand $W$ over squarefree divisors $d$ with split prime factors. Write $\omega(d)$ for the number of prime factors. The condition $d\mid N(Z)$ is a union of at most $2^{\omega(d)}$ lattices, one choice of vanishing coordinate per prime. In each lattice distinct points are at least $\sqrt d$ apart since their difference also has norm divisible by $d$. For $d>4R^2$ there are no nonzero points in our disk. Otherwise disjoint disks of radius $\sqrt d/2$ give $O(R^2/d)$ points per lattice. Consequently

$$
\sum_{0<|Z|\le2R}W(N(Z))\ll R^2\prod_p(1+2C_\kappa/p^2)\ll_{\mathcal P}R^2.
$$

Summing the step bound gives $O_{\mathcal P}(S^2R^2/(\log S)^{k+1})$ pairs. Each successful scale uses at least one. Divide by $\#\mathcal H(S)\sim3S^2/(4\log S)$ from the [prime number theorem in progression](https://www.math.tau.ac.il/~rudnick/courses/sieves2015/fixed%20progressions.pdf) $1\bmod6$. This proves the proposition.

## 5. One exceptional set for many patterns

**Extension for review.** Fix $k\ge2$, $0\le C<B$, $A>0$ and a bounded rectangle $U$ of positive area whose closure avoids zero. Put $L=\log S$ and $T_\pm=SL^{\pm B}$. Outside at most $O_{k,A,B,C,U}(S^2/L^A)$ eligible prime scales in the shell, the following counts hold simultaneously for every representation and **every admissible list of length $k$** with $m_i,|r_i|\le L^C$. In the midpoint box $T_\pm U$ the number of successes is

$$
\frac{C_{\mathcal P}\operatorname{area}(U)T_\pm^2}
{\prod_i 2\log M_{i,\pm}}\left(1+O_{k,A,B,C,U}(1/L)\right),
$$

where $M_{i,+}=m_iT_+$ and $M_{i,-}=|r_i|S$ for nonzero offsets. For a zero offset set $M_{i,-}=T_-$. At most one such position occurs, and its coefficient is 1 by admissibility. The constant $C_{\mathcal P}$ is the Euler product of [the main proof, Section 4](TYPICAL.md). This allows different coefficients at each scale. The number of positions stays fixed.

**Proof.** In [Kai, Theorem 12.1](https://arxiv.org/html/2306.16983v5#S12), the error is uniform for map coefficients bounded by $(\log X)^D$. Choose $D>C+1$ as large as needed. The rank check and local factorization from the main proof apply without change. Also $C_{\mathcal P}\gg_k1$. For $p>2k+3$ the local survival fraction is at least $(1-k/p)^2$ at split primes and $1-k/p^2$ at inert primes. After normalizing these lower bounds are $1+O_k(p^{-2})$. For smaller primes admissibility gives at least $1/p^2$.

Divide the midpoint score $F$ by $C_{\mathcal P}$ before taking the variance. The main terms cancel at the target $\operatorname{area}(U)T_\pm^2$. With $X\asymp\max(S,T_\pm)$ the variance is $O(X^6/L^D)$. At deviation $T_\pm^2/L$, each exceptional prime representation costs $\gg T_\pm^4/L$. The two exceptional counts per list are therefore $O(S^2L^{2B+1-D})$ and $O(S^2L^{4B+1-D})$. There are $O_k(L^{2kC})$ lists. Take $D>A+4B+2kC+2$.

Since $B>C$, each image has size comparable to $M_{i,\pm}$ uniformly. In the large box every norm exceeds $h$. In the small box nonzero offsets give norms at least $(\sqrt3-o(1))^2h$ and a zero offset gives $o(h)$. The image sizes are $O(SL^{B+C})$. The higher-power and equality deletions of Section 7 of the main proof therefore cost $O_{k,B,C,U}(SL^{B+C+k+1})$ in weight, negligible even in the smaller box. Dividing by the product of logarithms above proves the assertion.

**What that leaves unresolved.** Take four centered fives. Choose $U=[1/2,1]\times[0,1/4]$ and fix $B>0$. Combining the two results gives, for almost every eligible prime in each shell and any fixed function $f(S)\to\infty$,

$$
\frac{(\log S)^9}{f(S)}<R_*(h)\le\frac{S}{(\log S)^B}.
$$

For the upper bound the coefficients of this one list are fixed, so Section 9 of the main proof already suffices. The interval between the two bounds is wide. A sharp prediction of the first successful radius is still missing.

## 6. Prior work and reproducibility

**Closest precedent.** [Ford, Green, Konyagin and Tao, *Large gaps between consecutive prime numbers*](https://annals.math.princeton.edu/wp-content/uploads/annals-v183-n3-p04-p.pdf#page=9), Annals of Mathematics 183 (2016), Lemma 2.1(i) and Section 6, count progressions $q+jr!p$ for almost every prime $p$ in their interval. Their equations (6.3)–(6.7) use one common prime, two starting points, the same three moments and squared local densities. The method has a clear precedent.

**Analytic input.** [Wataru Kai, *Linear patterns of prime elements in number fields*, v5](https://arxiv.org/abs/2306.16983v5), supplies the simultaneous prime estimate. See the discussion of prime norms on page 3, the weights in Section 5, Theorem 12.1 and Remarks 12.2–12.3. The [alternative calculation](REDUCTION.md) derives the fixed-map estimate directly from Kai's Corollary 9.2. It checks the passage from the single-function estimate to several forms and recomputes the model average. Both routes depend on the same preprint.

**Related results.** [Mitsui, Theorem 11.1 (1960)](https://projecteuclid.org/journals/journal-of-the-mathematical-society-of-japan/volume-12/issue-4/On-the-Goldbach-problem-in-an-algebraic-number-field-II/10.2969/jmsj/01240325.pdf#page=47) treats sums of two primes for almost all even integers of a number field. [Alpöge and coauthors, Proposition 3.1](https://doi.org/10.1007/s00222-025-01392-3) give infinitely many prime-norm triples with a linear relation under congruence conditions. [Matomäki, Radziwiłł, Shao, Tao and Teräväinen, Theorem 1.5 (2026)](https://doi.org/10.1007/s00222-026-01408-6) treat $n+b_i h$ for almost all integer shifts in a shorter range. An exceptional set of density zero among integers may contain every prime.

**Assessment.** We searched web and arXiv results on prime common differences, one-parameter Hardy–Littlewood averages, Gaussian and Eisenstein prime constellations, prime norms and later uses of Kai. We found no exact earlier statement combining this order, all representations of almost every prime scale and these midpoint counts. The evidence supports describing the result as an application of established methods. The search cannot establish priority or determine publishability.

**Checks.** From the [study folder](README.md), run `python3 audit.py` with Python 3.10 or later. The script compared 19,864 counts on 382 lists with direct enumeration through 43. All matched, including 9,168 at $p=h$. It separately checked 62 reverse counts used by the sieve and verified the ten readings at 7 by trial division and a second reconstruction. The [C++ verifier](verify.cpp) checked 6,100 readings in the corrected first table and 19,450 in the extension. Scale 7 contributes the other ten.

In the [Lean folder](../lean/README.md), run `sh check_ten.sh` for the original 611 successes, then check [Obstruction.lean](../lean/Obstruction.lean) and [OrderedMoments.lean](../lean/OrderedMoments.lean) with Lean 4.19.0. Run `sh check_recovery.sh` for the extended finite bound verified by [RevisedTen.lean](../lean/RevisedTen.lean). Only the positive certificates here use native evaluation. The two analytic bounds above are written arguments for review.
