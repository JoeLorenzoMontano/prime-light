# A signed count for the original ten readings

**Unconditional finite inequalities, an analytic error estimate for review and an open lower bound.** We can avoid choosing the last surviving row. After one fixed screen it is enough to estimate a single signed quadratic average. Its terms use one row or an ordered pair, and at most two late flags in total. Getting that average on the genuine prime shell remains the obstacle.

## 1. What to count

Use the [original box and prime shell](../prior/RADIUS.md#1-counts-and-normalizations) at fixed $t>0$. Thus $L=\log S^2$, $R=\lfloor t L^5\rfloor$, $s=2C_{10}t^2$. Choose a uniform eligible prime $h$ in $(S^2,4S^2]$ and write $H=c+d\sqrt{-3}$ with $c,d>0$. A start $Z=a+b\sqrt{-3}$ with $0<a\le R$, $|b|\le R$ gives the ten norms $N(mZ+r\sqrt{-3}H)$ with $(m,r)=(1,\pm1)$ or $m=5,25$ and $r=\pm1,\pm3$. Enforce the distinctness, size and step exclusions. At fixed $1/3\le\beta<B\le1/2$ retain every row on which each reading $v$ has no prime divisor through $v^\beta$. Let

* $A$ count these rows and $d_i$ count the positions in row $i$ with a prime divisor in $(v^\beta,v^B]$.
* $D=\sum_i d_i$, $U=A-D$, $X_B=\#\{i:d_i=0\}$. Write $X=X_{1/2}$ for the genuine count. Occurrences are counted with multiplicity even when two rows have a common reading.

For every integer $j\ge1$,
$$
 U\le X_B,\qquad
 \boxed{\ (2j+1)U-U^2\le j(j+1)\mathbf1_{X_B>0}.\ } \tag{1}
$$
Indeed $1-d_i\le\mathbf1_{d_i=0}$. On an empty scale $U\le0$. Otherwise the slack is $(U-j)(U-j-1)\ge0$ by integrality. Negative values of $U$ must be retained when computing the specified polynomial.

The following sums separate within-row failures from cross-row dependence. Expectations are over the prime shell.
$$
 m=\mathbb E U,\qquad V=\mathbb E\sum_i(1-d_i)^2,\qquad
 K=\mathbb E\sum_{i\ne l}(1-d_i)(1-d_l)-m^2 .
$$
Thus $\mathrm{Var}(U)=V+K$. In particular $K$ includes count fluctuations and can have either sign. The diagonal summand is $1-d_i+2\binom{d_i}2$. A cross summand is $1-d_i-d_l+d_i d_l$. Every term uses at most two flags **after the common screen**. That screen still tests all ten positions of each participating row. No independence, distribution of the number of rows, tie-break or condition on list size is required.

## 2. A concrete remaining arithmetic estimate

Fix $s=2$, $\beta=47/96$ and $j=3$. With full late flags $B=1/2$, it suffices for the median upper bound to prove
$$
 \boxed{\displaystyle \liminf_{S\to\infty}\mathbb E[7U-U^2]>6.} \tag{2}
$$
With $B=1/2-10^{-20}$, it suffices to prove a lower limit at least **6.0012** instead. Indeed (1) gives lower limiting coverage at least 0.5001 at $B$, and the [last-interval sieve estimate](../levels/TERMINAL.md) costs at most 0.000067. The [small-radius upper sieve](../prior/PRIME_UPPER.md#1-result-and-its-use) gives the opposite side at a smaller fixed $t$. Together these would bound the median above and below by positive multiples of $(\log h)^5$, since $\log h=L+O(1)$. The claimed exponential first-radius curve requires more information.

For example, a sufficient collection of bounds, with room to spare even at the truncated endpoint, would be
$$
 1.7-o(1)\le m\le 2.5+o(1),\qquad V\le 2.4+o(1),\qquad K\le 0.6+o(1).
$$
Indeed $7m-m^2-V-K\ge 6.01-o(1)$. **None of these bounds has been established for growing prime shells.** For any positive limiting lower bound on $m$ alone, the unconditional [upper pair estimate](../prior/PRIME_UPPER.md#1-result-and-its-use) for genuine hits would already give positive-proportion success at the full endpoint.

For comparison only, take the [independent flag benchmark](FRONTIER.md) with $B=1/2$. With $q=\log(49/47)$, summing over $d$ with masses $s\binom{10}d q^d$ gives
$$
 m=s(1+q)^9(1-9q),\qquad V=s(1+q)^8(1-8q+81q^2),\qquad K=0.
$$
Here $K=0$ uses the Poisson row count as well as independent labels. The predicted lower bound in (1) is approximately 0.594868. If $m,V$ equal their benchmark values, positive excess $K$ up to strictly below 1.138405 would still leave room for (2). [Certified enclosures](frontier.txt). Fixed $s=2$ is an analytic choice. The [finite test](README.md) uses its own fixed radius and makes no assumption equating the two normalizations.

### Six counts with mixed cutoffs

The target can also be stated entirely in terms of **positive survivor counts**. For $r=0,1,2$, let $a_r$ be the expected row count when a uniform $r$-subset of positions has its exponent raised from $\beta$ to $B$. Write $b_{rl}$ for the expected ordered distinct pair count with independent uniform choices of $r,l$ raised positions in the first and second row. These auxiliary choices mean exact averaging over positions. Even if two positions share a reading, the choices of which ones to test remain independent. At $B<1/2$ these six counts involve only divisibility screens strictly below the square root.

On the original screen put $c_i=10-d_i$. The survival weights are $1,c_i/10,\binom{c_i}2/45$ for a single row and products of the corresponding weights for a pair. Since $U=\sum_i(c_i-9)$, expansion gives
$$
 \mathbb E(7U-U^2)=
 240a_1-144a_0-90a_2-100b_{11}+180b_{10}-81b_{00}. \tag{2a}
$$
Here $b_{10}=b_{01}$ by reversing the ordered pair. This is the specific signed combination to estimate. The plus sign on $b_{10}$ matters. Substituting an upper bound for every pair count would give no valid lower estimate. [Exact computation](rough.py) · [Sample totals](rough.txt). The six inputs use no selection based on list size. All still require simultaneous survival at a large fixed exponent, far beyond the [early intervals](../notes/early.md).

## 3. How accurately does the signed count recover both moments?

**Analytic corollary of the two-mark estimate.** Put $w=B-\beta$, $\xi=S^{-1/100}$. Uniformly for $1/3\le\beta\le B\le1/2$, for fixed $t$, on the actual prime shell,
$$
 \mathbb E\left[(X_B-U)+(X_B-U)^2+
 |X_B(X_B-1)-U(U-1)|\right]\ll_t(w+\xi)^2. \tag{3}
$$
This improves the linear width error from just counting the initially retained rows. For the full endpoint it controls the first and second factorial moments of **genuine** rows. It bounds the error in replacing $X$ by $U$, leaving the main signed average unevaluated. The implicit constant gives no numerical control at $47/96$.

**Proof.** On each scale put $C=\sum_i\binom{d_i}2$. Then $0\le X_B-U=\sum_i(d_i-1)_+\le C$ and $|U|\le9A$. For $A>0$ the integrand on the left of (3) is at most $22 A C$, using $X_B\le A$ and factoring the difference of the factorial polynomials. If $A=0$ it vanishes.

Expand $A C$ by choosing two marked positions of one retained row and a second retained row, possibly the first. Distinct positions of one row always have distinct centers $(m/r)Z$. For the diagonal choice apply the one-row case of [the two-mark estimate](../notes/two-marks.md#5-keep-both-narrow-widths) with both intervals $(\beta,B]$. For the off-diagonal choice we need its **per-tuple proof**, since the second row might have neither mark. Here are the details of the extension.

Retain the cube-root tests on both rows and drop all stronger conditions except the two marks on the first row. Keep one reading for each distinct center, giving priority to those two positions. In the notation of [§2 there](../notes/two-marks.md#2-fix-one-divisor-and-change-variables), use $Z_1=Z_2=Z$ for the two marked arguments. Then $A_0=(r_1m_2-r_2m_1)Z\ne0$. The congruence for $xy$ and all length and width restrictions involve only these positions. The other row enters through the additional exclusions modulo small split primes. Indeed the marked second argument $xy$ determines $H$ affinely, so each other distinct center forbids one further value of $xy$ in each field coordinate away from the cleared differences. With $M$ distinct centers, the permitted fraction at a regular prime $\ell$ is exactly $[(1-1/\ell)(1-(M+1)/\ell)]^2$ as in [§4](../notes/two-marks.md#4-sieve-the-remaining-variables). Thus the same two-width calculation costs
$$
 \ll_t W(\Delta)L^{-M}(w+\xi)^2
$$
per tuple for split marks. The inert exceptions summed over all choices cost $O_t(L^{21}/S)=o(\xi^2)$ by the same square count. The diagonal has $M=10$ and total weight $O_t(L^{10})$. Separated pairs have $M=20$ and total weight $O_t(L^{20})$. Pairs sharing a center have $M\ge14$ and total weight $O_t(L^{10})$ by [the dilation and packing argument](../prior/PRIME_UPPER.md#5-averaging-and-overlaps). The retained real coordinates are prime to three, so equal centers still give identical readings. There are only 45 choices of positions on the marked row. Summing proves (3).

In particular a common failure shared across several rows costs **zero** in $X_B-U$ if each affected row has just that one failure. No independence assumption or separate term of order $wL^{-4}$ is needed. At $B=1/2$ the coverage error $\Pr(X>0)-\Pr(U>0)$ is bounded by $\mathbb E(X-U)$, also quadratic. For every $t$ the proposed coverage limit would therefore be equivalent to
$$
 \lim_{w\downarrow0}\limsup_{S\to\infty}
 \left|\Pr(U_{1/2-w,1/2}>0)-(1-e^{-s})\right|=0.
$$
This equivalence involves the distribution of the signed count, beyond (2).

## 4. Separate three-position bounds

An alternative is to estimate the two factorial moments separately. Define
$$
 P(d)=(1-d)(2-d)(3-d)/6,\quad Q(e)=(1-e)(2-e)(20-e)/40.
$$
On the integer grids $0\le d\le10$ and $0\le e\le20$,
$P(d)\le\mathbf1_{d=0}$ and $Q(e)\ge\mathbf1_{e=0}$. For $F=\sum_iP(d_i)$ and $G=\sum_{i\ne l}Q(d_i+d_l)$, this gives
$$
 F\le X_B,\qquad G\ge X_B(X_B-1),\qquad
 2jF-G\le j(j+1)\mathbf1_{X_B>0}.
$$
Use (1) with the actual nonnegative count in place of $U$ for the last inequality. The binomial expansions are $P(d)=1-d+\binom d2-\binom d3$ and $Q(e)=1-e+\binom e2-3\binom e3/20$. Thus only three marked positions in total enter a summand, even across two rows. [Pooled.lean](../../lean/Pooled.lean) checks these expansions, the separate moment bounds, and the signed and separate coverage inequalities on arbitrary lists. [Dependencies](pooled.txt). The arithmetic averaging and (3) are pencil-and-paper arguments.
