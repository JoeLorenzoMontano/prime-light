# A prime or semiprime in a chosen pair at logarithmic radius

Research draft for checking. The scale itself is prime. We adapt the three-factor switch in Chen's sieve to a single chosen reading, retaining nine other tests and controlling the second moment. The conclusion allows the chosen reading to have **two** prime factors. It gives no lower bound requiring even one reading to be prime.

## 1. Statements

Write $X=S^2$, $L=\log X$, $\delta=\sqrt{-3}$, $\mathcal O=\mathbb Z[(1+\delta)/2]$, $\mathcal R=\mathbb Z[\delta]$ and $N(w)=|w|^2$. Choose $h$ uniformly among the primes $X<h\le4X$, $h\equiv1\pmod6$, using its positive representation $h=N(H)$, $H=c+d\delta$ with $c,d>0$. For $Z=a+b\delta$, take the ten readings
$$
 N(mZ+r\delta H),\qquad
 (m,r)=(1,\pm1),(5,\pm1),(5,\pm3),(25,\pm1),(25,\pm3).
$$
Fix **any one** of the five displayed pairs in advance. The following uses
$$
 \sigma=1/7500,\qquad y=X^\sigma,\qquad z=1/10.
$$
Require ten distinct squarefree readings above $h$, all prime factors exceeding $y$. Require at least one member of the chosen pair to be prime or a product of two primes, with all its factors at least $X^z$. Cap the factors of each remaining reading at $c_*$.

* At the single fixed start $Z=14$, there are $\gg X/L^{11}$ distinct prime scales in the shell satisfying these conditions with $c_*=21$.
* In the box $0<a\le R$, $|b|\le R$ use $R=tL_y^5$ and $\mu=2Ct^2$ for any fixed $t>0$. Here $C=\rho^{-10}\prod_p t_p^{10} v_p$, $L_y=\rho^{-1}\prod_{p\le y}t_p$, $\rho=\pi/(3\sqrt3)$, $t_p=p^2/|(\mathcal O/p\mathcal O)^\times|$, and $v_p$ is the fraction of $Z\bmod p\mathcal R$ avoiding zero in all ten readings modulo $p$ at $H=1$. Thus $R$ has order $(\log h)^5$. The table gives strict lower bounds for the limiting inferior of the mean number of qualifying starts divided by $\mu$. It also gives strict lower bounds for the limiting inferior of the fraction of scales with at least one such start if $\mu\ge10^6$.

| $c_*$ | Mean ratio | Coverage |
|---:|---:|---:|
| 21 | $0.085\sigma$ | $0.000012$ |
| 22 | $0.17\sigma$ | $0.000048$ |

The proof selects one fixed **signed** member in the experiment with the four equally weighted representatives $\pm H,\pm\bar H$. Passing to positive $c,d$ can interchange the signs and reflect $b$. This preserves the box and the fixed start $14$, giving the stated lower bounds by inclusion.

The proof uses the earlier RADIUS and BOUNDED_FACTORS calculations for unit steps, the linear sieve of §3, and the elementary character large sieve reviewed below. It does not require the proposed short-box progression estimates of the Growth notes.

## 2. Ordinary distribution and small primes

Write $Q$ for ideal norm and $\Phi$ for the number of invertible classes. Averages over the symmetrized steps divide by
$$
 N_0\sim 2\Delta X/L,\qquad \Delta=4-1=3.
$$
Each eligible prime has four generators in $\mathcal R$. An element of odd norm in $\mathcal O$ belongs to $\mathcal R$ precisely when it is $1\bmod 2\mathcal O$. We use [Pollack, Lemma 2.3](https://www.pollack-math.net/titchmarsh-final.pdf#page=4) as in BOUNDED_FACTORS §2. In this normalization the sum over squarefree ideals $\mathfrak d$ prime to 6 of norm at most $X^{.4995}$ of the maximum absolute probability error for a unit class versus $1/\Phi(\mathfrak d)$ is $O_B(L^{-B})$ for arbitrary fixed $B$, even with weight $K^{\omega(\mathfrak d)}$ for any fixed $K$.

For one start or an ordered pair of distinct starts, denote the probability of passing all tests of ideal norm through $y$ under independently uniform unit steps by $W$. This includes the deterministic rules $a+b$ even, $3\nmid a$ at each start. For prime ideals above $p\ge5$ each label prohibits at most one unit class. From RADIUS §§2–5 and BOUNDED_FACTORS §3 we use $\sum W\to\mu$ on singles and $\sum W\to\mu^2$ on ordered distinct pairs. At $Z=14$, $W\asymp L^{-10}$. Indeed the tests at 2 and 3 pass, at 7 all shifts have numerator divisible by 7 and hence no unit exclusion, and every other relevant ideal has $Q-1>10$. At all sufficiently large prime ideals the ten classes are distinct and nonzero. The split-prime reciprocal sum gives the order claimed.

Use the block polynomials from BOUNDED_FACTORS §3. Denote the actual indicator of passing the small ideal tests by $I$. Write $U$ for the upper polynomial and $T$ for the difference between the upper and lower polynomials. They are nonnegative integer weights, with
$$
 U-T\le I\le U,\quad W\le\mathbb E_0 U\le G W,\quad
 \mathbb E_0 T\le g G W,\qquad G=1.00001,\quad g=0.000007,
$$
where subscript 0 refers to the independent law. For singles take block mass 7 and parameter 16, for pairs mass 14 and parameter 30. The respective supports have norms at most a fixed constant times $y^{68},y^{124}$. The numerical bounds follow by bounding $e^{20B/19}\sum_{j\ge0}B^{2r+2j}/(2r+2j)!$ by its first term times a geometric factor for the two choices $(B,r)$. The same inequalities apply under the switched residue model of §5, with the same $W$ for singles.

In counts with actual steps, prime squares at any reading with $p>\sqrt y$ may be discarded with error $O(L/\sqrt y)$ per start before weighting. For fixed $Z$, the square requires one of at most three ideal congruences on $H$ of norm $p^2$ and costs $O((\sqrt X/p+1)^2)$ lattice points, with $p\ll\sqrt X$. This also removes missed inert divisors. Equalities of two readings cost $O(\sqrt X)$ points by slicing a nonzero polynomial. All readings exceed $h$ eventually. Polynomial weights from the small tests and multiplicities from bounded lists of additional divisors cost $X^{o(1)}$ pointwise by the divisor bound on the nonzero products. These errors remain negligible compared with every inverse power of $L$.

## 3. A linear sieve after the small tests

Fix a signed target with argument $E=mZ+\alpha H$, $\alpha=r\delta$. We write $D=.49$ and $u=.334$. For split primes $p>y$ the condition $p\mid N(E)$ uses one class at either prime ideal over $p$. Both are unit classes since $0<N(mZ)<y$ eventually. The sum of the two probabilities is $g_1(p)=2/(p-1)$. Using the sum in place of their union changes counts only by the square error in §2. For $V=U$ or $T$, one can first prescribe a squarefree product $\mathfrak b$ of a bounded number of split prime ideals of norm above $y$ dividing a specified argument, and omit their rational primes from the new sieve. Write $b=Q(\mathfrak b)$. For a squarefree product $d$ of remaining split primes above $y$, the main mass with $d\mid N(E)$ is
$$
 \frac{\mathbb E_0 V}{\Phi(\mathfrak b)}\prod_{p\mid d} g_1(p).
$$
We use additive errors summed absolutely over prescriptions and $bd\le X^D$. They total $O_B(L^{-B})$ for every fixed $B$. Indeed the resulting ideal including the small tests has norm at most $O(X^{D+68\sigma})<X^{.4995}$. Each retained ideal has at most a logarithmic power times a fixed exponential in $\omega$ possible allocations of its factors, residues and polynomial terms. Overcount of simultaneous divisibility at both split components, summed with all multiplicities, is covered by §2. The estimate there and the weighted distribution estimate give the assertion even after summing over starts.

Use [Ford, Theorem LS, p. 3](https://ford126.web.illinois.edu/Sieve_methods_notes_part6.pdf#page=3) with these remainders. The sieve sequence repeats elements according to the nonnegative integer weights. The dimension-one product hypothesis follows by the reciprocal-prime estimate in the fixed progression $1\bmod6$ as in the split-prime argument of BOUNDED_FACTORS §3. In fact the product of $1-g_1(p)$ for allowed $y<p<X^w$ tends to $\sigma/w$ uniformly for $\sigma\le w\le D$. The corresponding reciprocal product between any $v,v'$ with $1.5\le v\le v'$ is at most $(\log v'/\log v)(1+O(1/\log v))$. Removing any fixed number of primes above $y$ changes the main product by $1+o(1)$.

Write $F,f$ for the upper and lower linear sieve functions and $\gamma$ for Euler's constant. The upper function through $1\le s\le5$ is
$$
 F(s)=\frac{2e^\gamma}{s}(1+J(s)),\qquad
 J(s)=\int_{2}^{\max(2,s-1)}\frac{\log(v-1)}{v}\,dv .
$$
For $4\le s\le 5$ the lower function satisfies
$$
 f(s)=\frac{2e^\gamma}{s}
 \left(\log(s-1)+\int_3^{s-1}\frac{J(v)}{v}\,dv\right).
$$
These formulas follow by integrating $(sF(s))'=f(s-1)$ for $s>3$ and $(sf(s))'=F(s-1)$ for $s>2$ with $sF(s)=2e^\gamma$ through 3, $f=0$ through 2. In particular $F(s)$ is bounded on all compact intervals used here. For $s=D/z=4.9$ we use $F(s)\le 2$. This follows also by monotonicity and $F(3)=2e^\gamma/3<2$. Below the charge for $T$ uses $F(s)/e^\gamma\le 1$ by the same bound at 3.

## 4. Subtracting excessive factors on the target

All costs in §§4–6 are measured in units $e^\gamma\sigma W$ per start, with a uniform $o(1)$ in the multipliers and additive errors $O_B(L^{-B})$ for arbitrary fixed $B$. Omit impossible starts. Among starts passing the small tests, require $N(E)$ to have all factors at least $X^z$. Apply the lower sieve to $U$ and subtract the upper sieve on $T$. This gives the lower multiplier
$$
 A-Gg/z,\qquad
 A=\frac{2}{D}\left(\log(D/z-1)+\int_3^{D/z-1}\frac{J(v)}{v}\,dv\right).
$$

For a squarefree surviving target write $j$ for the number of its factors below $X^u$. Give it weight
$$
 1-\tfrac12 j-\tfrac12\mathbf1_{\{\text{exactly three factors, exactly one below }X^u\}} .
$$
This is at most the indicator of having at most two factors. Indeed three factors at least $X^u$ would exceed the size bound $N(E)\ll X$ since $3u>1$. Any target with four or more factors therefore has $j\ge2$.

For the charge $j/2$, mark one prime divisor $p$ in $[X^z,X^u)$ at a time and apply the upper sieve to $U$ with remaining level $X^D/p$. The resulting upper multiplier is $G B_1$, where
$$
 B_1=\int_z^u \frac{1+J((D-v)/z)}{v(D-v)}\,dv .
$$
Here $1<(D-u)/z\le(D-v)/z<5$, and summing $2/(p-1)$ on split primes gives $dv/v$ in the limit. The factor $1/2$ cancels the 2 in the upper sieve. The final charge requires the switch below.

## 5. Distribution for three prime factors

Put $d_0=N(\alpha)=3r^2$. The target of the last charge has three distinct split rational prime factors. Work in the full element lattice $\mathcal O$. Use products $w=\pi_1\pi_2\pi_3$ of prime elements of rational prime norms $p_1,p_2,p_3$, with
$$
 X^z\le p_1<X^u,\qquad p_2,p_3\ge X^u,
 \qquad d_0 X(1-1/L)\le p_1p_2p_3\le4d_0 X(1+1/L).
$$
The shell contains every relevant target since $Z$ is polylogarithmic. Divide the count by $2\cdot6^2=72$. The two orders of the last factors and the six units on each of two independently chosen generators give exactly this multiplicity for the actual squarefree targets. Extra products in this upper count are harmless.

Use an outer union of product boxes by partitioning the three norm ranges into half-open intervals of ratio exactly $1+1/L$, except at boundary cuts, split at the displayed individual thresholds, and retaining boxes meeting the product shell. Endpoints can be assigned consistently, including any upper endpoint. There are $O(L^6)$ disjoint boxes. The resulting weights $a(w)$ are bounded by an absolute constant by unique factorization. Their total mass satisfies
$$
 M=\sum_w a(w)=(6d_0\Delta I_3+o(1))X/L,
 \qquad I_3=\int_z^{1-2u}\frac{\log((1-v-u)/u)}{v(1-v)}\,dv .
 \tag{1}
$$
To see this, the outer shell differs by relative $O(1/L)$ at either boundary. Each element count has density $6\,dp/\log p$ in the prime number theorem, with arbitrary inverse-log savings at endpoints by Pollack's lemma at the unit modulus after removing $O(\sqrt p)$ inert elements. Thus all products of interval counts may be replaced by integrals with total error $o(X/L)$ because each box has product of upper endpoints $O(X)$. Set $v=\log p_1/L$, $s=\log p_2/L$ and $t=p_1p_2p_3/X$. The integral gives $X/L$ times $dt\,dv\,ds/(vs(1-v-s+\log t/L))$. Its limiting region is $d_0\le t\le 4d_0$, $z\le v\le1-2u$, $u\le s\le1-v-u$. The inner integral in $s$ gives twice the logarithm in (1) divided by $1-v$. The factor $6^3/72=3$ gives the stated constant.

### 5.1. Summed progression error

For every fixed $K,B$ we have
$$
 \sum_{Q(\mathfrak d)\le X^{.4995}} K^{\omega(\mathfrak d)}
 \max_{a\bmod\mathfrak d}^{*}
 \left|\sum_{w\equiv a\bmod\mathfrak d} a(w)
       -\frac{M}{\Phi(\mathfrak d)}\right|
 \ll_{K,B} X L^{-B}.
 \tag{2}
$$
The maximum is over invertible classes. In this formula the residue variable $a$ is unrelated to the coefficient function $a(w)$. We include the proof because an estimate for ordinary primes alone does not directly assert (2).

First prove the unweighted estimate. For the principal character, replacing the mass coprime to $\mathfrak d$ by $M$ costs $O(X^{1-z})$ per modulus before division by $\Phi(\mathfrak d)$. Indeed a common prime ideal must have norm at least $X^z$, only boundedly many can divide $\mathfrak d$, and its multiples in the box number $O(X/Q(\mathfrak p))$ by packing. The sum of $1/\Phi(\mathfrak d)$ is polylogarithmic by an Euler product.

Consider one product box. By character orthogonality each nonprincipal character carries coefficient of absolute value at most $1/\Phi(\mathfrak d)$. Write $\mathfrak d=\mathfrak f\mathfrak g$ with $\mathfrak f$ its conductor and $\chi$ the primitive character inducing it. This uses the ordinary finite unit groups, with no angular characters. In the box the character sum factors into a sum over $\pi_1$ and a sum over $\pi_2\pi_3$, with elements not coprime to $\mathfrak g$ deleted from both. Their norm scales are $U,V$, where $UV\asymp X$ and $U,V\gg X^z$. Their coefficients have squared sums $O(U),O(V)$ by unique factorization and lattice counting, uniformly in $\mathfrak g$.

For $1<Q(\mathfrak f)\le L^C$ the first sum is $O_{C,J}(U L^{-J})$ for arbitrary fixed $J$. Sum the prime-element estimate of Pollack's lemma over unit classes of $\mathfrak f$ against $\chi$ with sufficient precision. The main term cancels and inert elements cost $O(\sqrt U)$. At most $O(L)$ additional prime elements are deleted for $\mathfrak g$. The second sum is $O(V)$. Summation over these conductors and $\mathfrak g$ costs at most a power of $L$ since $\Phi(\mathfrak f\mathfrak g)\ge\Phi(\mathfrak f)\Phi(\mathfrak g)$.

For the larger conductors use the elementary finite character large sieve
$$
 \sum_{Q(\mathfrak f)\le 2F}\ \sum_{\chi\bmod\mathfrak f}^{*}
 \left|\sum_w c_w\chi(w)\right|^2
 \ll (F^2+U)\sum_w|c_w|^2
$$
on elements of norm $O(U)$, with star now denoting primitive characters. For completeness, normalized additive Fourier expansion on the residue ring gives disjoint frequency sets across conductors. A primitive character is supported in frequency only at additive characters of exact conductor, since multiplication by a unit trivial on a proper quotient and nontrivial under the character forces any lower-conductor coefficient to vanish. Unit reduction is surjective. For a given conductor the Fourier coefficient vectors are orthogonal with squared norm $\Phi(\mathfrak f)/Q(\mathfrak f)\le1$. Bessel's inequality reduces the estimate to additive frequencies. Distinct frequencies have torus distance $\gg1/F$ since their difference is annihilated by the product ideal, generated by an element of size $O(F)$. Its transposed multiplication matrix takes a nonzero lift to a nonzero integer vector. For the additive bound take a nonnegative Schwartz majorant of the lattice box at scale $\sqrt U$ with compact Fourier support after rescaling, obtained from the square modulus of a smooth band-limited function nonzero near the origin. In the dual quadratic form, Poisson summation restricts interacting frequencies to distance $O(1/\sqrt U)$ and gives entries $O(U)$. Each row has $O(1+F^2/U)$ entries by spacing. This proves the bound.

Fix $\mathfrak g$ and $F<Q(\mathfrak f)\le2F$. Cauchy–Schwarz, the large sieve twice, and $1/\Phi(\mathfrak f)\ll L^{O(1)}/F$ bound the contribution, up to powers of $L$, by
$$
 \frac{X}{\Phi(\mathfrak g)}
 \left(\frac{F}{\sqrt X}+\frac1{\sqrt U}
       +\frac1{\sqrt V}+\frac1F\right).
$$
As $L^C\ll F\le X^{.4995}$ this suffices after summing the boxes, dyadic ranges and $\mathfrak g$, by choosing $C$ large and then $J$ large. Lastly the discrepancy for each modulus is $O(X/\Phi(\mathfrak d))$ by the bounded coefficients and lattice packing. Cauchy–Schwarz and $\sum K^{2\omega(\mathfrak d)}/\Phi(\mathfrak d)\ll L^{O_K(1)}$ give the weighted version (2).

### 5.2. Switching the roles of the step and the target

Write $H'=(w-mZ)/\alpha$. Impose $H'\equiv1\bmod 2\mathcal O$ and $H'$ a unit modulo $\delta$, including integrality of $H'$. This gives exactly two classes of $w$ modulo $2\alpha\delta\mathcal O$. Both are units since the deterministic tests give $Z\equiv0\bmod 2\mathcal O$ and $mZ\not\equiv0\bmod\delta$. The unit group has size $6d_0$. By (1) the main mass after imposing the two classes and dividing by $N_0$ is $I_3+o(1)$.

At all remaining ideals of prime norm or prime-square norm through $y$, $w$ is a unit because all three prime norms are at least $X^z$. Require $H'$ a unit there and require the other nine readings to pass. In terms of unrestricted $H'$ the prohibited set is the union of zero and all ten zero classes. If the original ten exclude $k$ **nonzero** classes the union has size $1+k$. The unit condition on $w$ already excludes exactly one class of this union. Thus the failure rate conditional on $w$ being a unit is precisely $k/(Q-1)$, including when some shifts coincide or vanish. This gives the same $W$ and the same block upper estimate as before, now with $w$ distributed modulo the varying ideals by (2).

For $y<p<X^{D/2}$ split, prohibit $p\mid N(H')$. At either ideal this specifies $w\equiv mZ$, a unit, giving the same sieve density $2/(p-1)$. The transfer of absolute errors follows as in §3 by (2), allowing also the fixed modulus $2\alpha\delta\mathcal O$. Simultaneous divisibility at both split components costs a negligible square error by the same packing argument on $H'$, since the weight on $w$ is bounded. If $H'$ is an actual step, it passes all these conditions. Consequently the linear upper sieve at level $X^D$ and cutoff $X^{D/2}$, with $F(2)=e^\gamma$, gives an upper charge for the three-factor term including its $1/2$ of
$$
 G B_2,\qquad B_2=I_3/D .
$$
This only bounds the exceptional products. It does not assume any distribution of genuine simultaneous primes.

## 6. Charging excess factors elsewhere

Use $(n,l)=(22,9)$ for cap 21 and $(23,10)$ for cap 22. Suppose one other reading has at least $n$ factors and select any $n$ of them. On the squarefree survivors these are distinct split ideal divisors of prime norms above $y$. Over all products $\mathfrak b$ of $l$ of the selected divisors give weight $(1-v/D)_+$ where $v=\log Q(\mathfrak b)/L$. The sum of weights is at least
$$
 \binom nl\left(1-\frac{l}{nD}-O(1/L)\right)
$$
by the size bound on the whole reading.

For the upper count with such a product prescribed, retain the small tests and the target condition of no factors below $X^z$. Use $U$ and apply §3 with remaining level exponent $D-v$, omitting the rational primes of the product when sieving the target. If the exponent exceeds $3z$ cap it at $3z$, and if below $z$ decrease the cutoff to the level. If below $\sigma$, use the unsifted upper mass. This gives, after multiplication by the weight and in our units, an upper bound of
$$
 \frac{G}{\Phi(\mathfrak b)}\,K(v),\qquad
 K(v)=\frac{2}{3z}\max\{1-v/D,3z/D\}
 \quad(0\le v<D).
$$
Indeed the upper sieve gives $2/\min(3z,D-v)$ before the weight, since $F(s)=2e^\gamma/s$ through 3. The unsifted mass also fits for $D-v<\sigma$. At $v\ge D$ set $K(v)=0$. All actual sieve levels used are bounded below by $X^\sigma$ and the estimates are uniform. Aggregate errors were accounted for in §3.

Put $m_0=200$, $J_0=m_0D=98$ and
$$
 P(x)=\log(1/(m_0\sigma))+
 \sum_{i=1}^{J_0-1}\log((i+1)/i)x^i .
$$
Allowing all ordered lists, including repeats in the main bound, and dividing by $l!$ bounds the cost. The coefficients are the limiting sums of $1/(p-1)$ over both ideals at split primes with $i\le m_0\log p/L<i+1$, $p>y$. The sum of the bin indices divided by $m_0$ underestimates the total exponent $v$ and $K$ is nonincreasing. The total charge over nine readings is therefore at most $G B_3$, with
$$
 B_3=\frac{9\sum_{i=0}^{J_0-1} K(i/m_0)[x^i]P(x)^l}
 {l!\binom nl(1-l/(nD))}.
$$

## 7. Mean and coverage

The checker gives
$$
 A-G(g/z+B_1+B_2+B_3)>
 \begin{cases}
 .05 & (c_*=21),\\
 .10 & (c_*=22).
 \end{cases}
$$
The mean lower bounds follow from $e^\gamma>1.7$, summing over starts in §2. At $Z=14$ use the same inequalities with $W\asymp L^{-10}$ and multiply by the number of prime scales. This proves the fixed-start assertion.

Let $Y$ be the signed count in the symmetrized experiment. For two distinct starts in the box, use the small-test upper weight $U$ for pairs. Retain from the extra tests only that the two targets avoid split prime ideals with $y<p<X^z$. At each ideal these two classes of $H$ are distinct nonzero since $0<N(m(Z_1-Z_2))<y$ and both numerators are nonzero modulo the ideal. Thus the failure probability is $b_{\mathfrak p}=2/(p-1)$. Use a square of sieve weights on these tests. Explicitly, for failure indicator $I_{\mathfrak p}$ put
$$
 h_{\mathfrak p}=(b_{\mathfrak p}-I_{\mathfrak p})/(1-b_{\mathfrak p}),
 \qquad w_{\mathfrak p}=b_{\mathfrak p}/(1-b_{\mathfrak p}).
$$
Sum their multiplicative extensions over squarefree ideals supported on the extra tests of norm at most $X^{.24}$, obtaining $H_0,W_0$. On survivors the square $(H_0/W_0)^2$ is one. The independent expectation is $1/W_0$ by orthogonality of the centered terms, whose second moments are $w_{\mathfrak p}$. The transfer to actual steps is valid since $.48+124\sigma<.4995$. To see that the coefficients satisfy the error estimate, a retained prime ideal has at most three memberships in the square, bounded indicator coefficients and at most two residues. Omitted factors contribute constants $O(1/p)$ each, summing with their multiplicities to a bounded Euler product on this interval. The small tests contribute the same factors as in §3.

The ratio of $1/W_0$ to the independent survival probability is the reciprocal of
$$
 \Pr\left(\sum J_{\mathfrak p}\log p\le .24 L\right)
$$
for independent Bernoulli variables of means $b_{\mathfrak p}$, by expanding the product probabilities. The expected sum is at most $(2z+o(1))L$ by the split-prime sum and partial summation. Markov's inequality gives a limiting upper ratio at most $1/(1-2z/.24)=6$. The independent survival probability tends to $(\sigma/z)^2$. Accordingly
$$
 \limsup \mathbb E[Y(Y-1)]\le 6G(\sigma/z)^2 \mu^2 .
$$
If $v$ denotes the lower mean ratio in the table, Cauchy–Schwarz and monotonicity give limiting lower coverage at least $v^2/(v/\mu+6G(\sigma/z)^2)$. This yields the stated strict bounds.

## 8. Numerical verification and scope

Run check_switch.py under Python 3 with assertions enabled. The script uses rational inequalities and directed rounding. For $0\le b\le1$,
$$
 J(3+b)=\int_0^b\frac{\log(1+x)}{2+x}\,dx .
$$
For the lower bound use $(x-x^2/2)/3$ in the integral and $1/v\ge1/4$ in the correction to $A$. For the upper bound multiply the fifth Taylor polynomial of $\log(1+x)$ by $1/2-x/4+x^2/8$. Both are nonnegative upper bounds on this interval. In $B_1$ integrate the leading part exactly and use left rectangles on the correction supported on $[z,D-3z]$, where both the corrected numerator and $1/(v(D-v))$ decrease. The integrand of $I_3$ also decreases on its range. The logarithm enclosures use the positive inverse hyperbolic tangent series and a geometric tail. Polynomial coefficients are rounded upward. The checker concerns the numerical comparisons only.

The proof uses the classical linear sieve, the distribution of individual prime elements in progressions, and the prime number theorem and reciprocal-prime estimates in the fixed split progression. The switch estimates triple products by a separate progression bound. Its sign in the proof is subtractive. It does not give a positive lower bound for the target being prime, nor guarantee the same start or scale for two different choices of target pair.
