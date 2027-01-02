# Empty neighborhoods of prime scales and the cost of testing a whole pattern

**Analytic proof draft.** For one reading there is a positive lower bound on the probability of finding **no** prime for every fixed multiple of the natural radius. The experiment conditions on a prime scale and tests each reading for genuine primality. We also identify why the same weighting argument fails to give such a conclusion at large multiples of the ten-reading radius. Neither claim proves the conjectured distribution.

The [patch argument](patches.md) applies these estimates to many disjoint squares at once on the original grid.

## 1. A genuine empty-box result

Let $L=\log S^2$, $\delta=\sqrt{-3}$, $N(x+y\delta)=x^2+3y^2$. Take a uniform eligible prime $h=N(H)$ in $(S^2,4S^2]$ as in [the original study](../README.md#definition-and-conjecture). For every fixed $t>0$ the proposed result is

$$
 \boxed{\displaystyle\liminf_{S\to\infty}
 \Pr\big\{N(Z+\delta H)\text{ is composite for every }
 Z=a+b\delta,\ |a|,|b|\le t\sqrt L\big\}>0.} \tag{1}
$$

In particular both signs $N(Z\pm\delta H)$ are composite in this square, by changing $Z$ to $-Z$. For all large $S$ the norms exceed $h$. The center $Z=0$ gives $3h$. The radius here is the one-reading scale, far smaller than the ten-reading scale $L^5$. No useful numerical value for the lower bound is asserted.

The construction adapts the alternating sum over subsets in [OpenAI, *Positive lower density of large prime gaps*, §§3–5](https://github.com/openai/math/tree/main/preprints/Positive-lower-density-of-large-prime-gaps-September-25-2026). Here the center depends on an already prime step. We avoid needing a theorem on simultaneous primality at two shifts by using a smooth divisor-square upper bound at the marked reading **after** evaluating its contributions to the signed sum. Section 6 gives a limitation specific to deleting a whole block of readings.

## 2. The two experiments and the weights

Use the Euclidean ring $\mathcal O=\mathbb Z[(1+\delta)/2]$ and its suborder $\mathbb Z[\delta]$. Choose uniformly among all four step representatives $\pm H,\pm\overline H$ per scale. The empty-square event in (1) is invariant. All weight moments below are taken over these four representatives as well as over the scale. We do not require individual weights to be invariant. Use either of two lists of starts and readings.

* For (1), use the full integer square of radius $\lfloor t\sqrt L\rfloor$ and one reading element $Z+\delta H$, with $k=1$.
* For comparison, use the [original half-square and ten positions](../README.md#definition-and-conjecture), $k=10$, radius $\lfloor tL^5\rfloor$, and reading elements $mZ+r\delta H$.

Keep only starts with $a+b$ even and $3\nmid a$. These conditions are necessary by testing the norm at 2 and 3. Call the resulting set $\mathcal V$. Its size is $O_t(L^k)$. Use the parameters

$$
 \rho=\pi/(3\sqrt3),\qquad
 \lambda=\begin{cases}8t^2/(3\rho)&k=1,\\2C_{10}t^2&k=10,\end{cases}
 \qquad \alpha_j=\lambda^j/j!.
$$

The [Euler product](../prior/RADIUS.md#1-counts-and-normalizations) defines $C_{10}$. Here $\lambda$ is an arithmetic normalization. Its appearance below requires no conjecture for the actual number of prime patterns.

Fix $0<\tau\le1/16$. Choose finitely many real smooth functions $f_j$ of $j$ blocks of $k$ coordinates each, symmetric under permutations of the blocks, supported compactly inside the positive simplex of total coordinate sum less than $\tau$. Take $f_0$ to be any real constant. Extend the list by zeros. Define the coordinatewise cumulative integral $F_j(\mathbf v)=\int_{\mathbf u\ge\mathbf v} f_j(\mathbf u)\,d\mathbf u$ on the nonnegative orthant, with $F_0=f_0$. For any such $F$ and list of nonzero elements $\mathbf E=(E_i)$ put

$$
 D_F(\mathbf E)=\sum_{\substack{\mathfrak d_i\mid(E_i)\\(\mathfrak d_i,6)=1}}
 F\left((\log N\mathfrak d_i/L)_i\right)\prod_i\mu_{\mathcal O}(\mathfrak d_i).
$$

Here $N$ on ideals is the index, and the ideal Möbius function is zero on nonsquarefree ideals and $(-1)^r$ on products of $r$ different prime ideals. For $A\subseteq\mathcal V$ concatenate the reading elements of its members to form $\mathbf E_A$. Let

$$
 U=\sum_j\sum_{\substack{A\subseteq\mathcal V\\|A|=j}}D_{F_j}(\mathbf E_A),
 \qquad
 (Tf)_j(\mathbf u)=\int_{\mathbb R_+^k} f_{j+1}(\mathbf u,\mathbf z)\,d\mathbf z,
 \qquad
 \|f\|_\lambda^2=\sum_j\alpha_j\|f_j\|_2^2.
$$

All function norms integrate over nonnegative orthants with the scalar convention in dimension zero. Choose a smooth $k$-variable function $g$ with the same support restriction and integral one, and let $G$ be its cumulative integral.

For each marked start $v$, form $U_v$ from $\mathcal V\setminus\{v\}$ with functions $f+Tf$. If every reading at $v$ has prime norm, the only ideals in its divisor sums meeting the support are unit ideals, because $\log N(E_i)/L\to1$. Thus $D_G(\mathbf E_{\{v\}})=1$ and $U=U_v$ there. Indeed terms containing $v$ turn into terms with a block evaluated at zero, which cumulatively integrates the deleted variables. Let $V$ count starts with all reading norms prime. Then pointwise

$$
 U^2 V\ \le\ W:=\sum_{v\in\mathcal V} D_G(\mathbf E_{\{v\}})^2 U_v^2. \tag{2}
$$

Distinctness and step exclusion can be required as well. Only an upper bound for the marked prime count is used.

## 3. Analytic calculation of the divisor moments

For every fixed choice above we obtain

$$
 \mathbb E U^2\to\|f\|_\lambda^2,\qquad
 \mathbb E U^4=O_{t,f}(1),\qquad
 \mathbb E W\to \lambda\|g\|_2^2\|f+Tf\|_\lambda^2. \tag{3}
$$

We give details to track both the prime conditioning and the uniformity over the growing set of shifts.

**Prime steps.** In a product of at most four divisor sums the least common multiple of all ideal variables has norm at most $\exp(4\tau L)\le S^{1/2}$. The weighted estimate in [BOUNDED_FACTORS §2](../prior/BOUNDED_FACTORS.md#2-what-the-distribution-theorem-supplies), from [Pollack, Lemma 2.3](https://www.pollack-math.net/titchmarsh-final.pdf#page=4), allows us to compute the average as if $H$ had independent uniform unit residues at prime ideals away from 6. The error for each product is $O_A(L^{-A})$ for every fixed $A$. Indeed at each participating prime ideal the divisibility conditions either specify one unit residue or are inconsistent with a prime step. The coefficient $r\delta$ is invertible there. A nonunit step at one of these ideals is impossible by the norm bound. The number of assignments per least common multiple $\mathfrak d$ is at most $K^{\omega(\mathfrak d)}$ with fixed $K$ depending only on the number of slots. Even all choices of starts cost only a fixed power of $L$.

**Uniform residue calculation.** Consider any such product. Index all its slots by $i$, and group them by their common centers $(m/r)Z$. Call the resulting groups $B_1,\ldots,B_b$. In the one-reading case each center is simply $Z$. For a prime ideal $\mathfrak p\nmid6$ of norm $q$ let $\nu_{\mathfrak p}$ be the number of distinct unit residue classes for the step prohibited by the centers. Write

$$
 \mathfrak S=\rho^{-b}
 \prod_{\mathfrak p\mid6}(1-1/q)^{-b}
 \prod_{\mathfrak p\nmid6}\left[(1-1/q)^{-b}
   \left(1-\frac{\nu_{\mathfrak p}}{q-1}\right)\right].
$$

For each cumulative function use a smooth compactly supported extension to Euclidean space, obtained by integrating the same smooth functions and cutting off on negative coordinates. Fourier inversion applied to the extension times $\exp(\sum v_i)$ gives
$F(\mathbf v)=\int\widehat F(\boldsymbol\xi)\exp(-\sum_i z_i v_i)\,d\boldsymbol\xi$ for $z_i=1+i\xi_i$, absorbing normalization into the rapidly decreasing transform. Use the product of these transforms for the joint integrand.

The independent expectation of the exponential divisor sums factors over $\mathfrak p\nmid6$ with local factor

$$
 1+\frac1{q-1}\sum_{\mathcal C}
 \left[\prod_{i\in\mathcal C}(1-q^{-z_i/L})-1\right],
$$

where $\mathcal C$ runs over clusters of slots imposing the same unit class at this ideal. This follows by conditioning on the class of $H$ at the ideal. Absolute expansion is legitimate since $\prod_\mathfrak p(1+O(q^{-1-1/L}))\ll L^{O(1)}$ for fixed slot count. Put $z_A=\sum_{i\in A}z_i$. Factor out

$$
 \prod_{a=1}^b\prod_{\emptyset\ne A\subseteq B_a}
 \zeta_{\mathbb Q(\delta)}(1+z_A/L)^{(-1)^{|A|}}. \tag{4}
$$

Away from fixed primes and the divisors of the product $\Delta$ of norms of the cleared differences between distinct centers including zero, the clusters are exactly the $B_a$. At each such ideal the terms of order $q^{-1}$ match by expanding the displayed local factor, leaving a ratio $1+O(q^{-2})$ with derivatives in $z_i/L$ bounded by $O(q^{-2}\log q)$ for nonnegative real parts. At exceptional ideals the ratio has absolute value at most $1+O(1/q)$ and derivative $O((\log q)/q)$, increasing constants for small primes. Here $1\le\Delta\ll L^{O(1)}$ since zero centers have been excluded and different centers were grouped separately. Thus the exceptional products cost at most $(1+\log L)^{O(1)}$ by the ordinary Mertens estimate. These bounds follow directly by differentiating the finite local products whose denominators are bounded away from zero. They are additive error bounds even if a local survival probability vanishes.

For $|\xi_i|\le L^{1/3}$ the ratio product therefore equals its value at $z_i/L=0$ up to $O(L^{-2/3}(1+\log L)^{O(1)})$. That value is $\rho^b\mathfrak S$. The Dedekind zeta function satisfies $\zeta_{\mathbb Q(\delta)}(1+w)=\rho/w+O(1)$ near $w=0$, also obtained by counting nonzero lattice points in $\mathcal O$ up to norm $x$ and dividing by six. Each ideal has six generators and the disk count gives $\rho x+O(\sqrt x)$ ideals. Substituting in (4) now shows that the independent average of the product of divisor sums is

$$
 L^{-b}\mathfrak S\int\left(\prod\widehat F\right)
 \prod_{a=1}^b
 \prod_{\emptyset\ne A\subseteq B_a} z_A^{(-1)^{|A|+1}}\,d\boldsymbol\xi
 +O(L^{-b-1/3}). \tag{5}
$$

The factors in the integral have at most polynomial growth since $\Re z_A\ge1$. The omitted Fourier tails cost arbitrary negative powers of $L$ by the polynomial absolute bound and rapid decay. All constants here can depend on the fixed functions and number of slots.

**Averaging the centers.** For $d$ different starts with no common center between different starts, $b=kd$ and

$$
 L^{-kd}\sum_{\text{ordered, separated}}\mathfrak S\ \longrightarrow\ \lambda^d. \tag{6}
$$

For ten readings this is [RADIUS §5](../prior/RADIUS.md#5-averaging-the-singular-series-and-the-congruence-limit). The two deterministic restrictions implement the factors at 2 and 3. For one reading the same proof is elementary. Truncate to finitely many primes and use the Chinese remainder theorem in the square. Given any unit step the admissible fraction for each start is $1/3$ at 2 and 3 combined. At every ideal away from 6 averaging a uniform start removes the factor $(1-1/q)^{-1}$ since avoidance has probability $1-1/q$. The two ideals over a split prime have independent start residues. The factors remaining at 2 and 3 give $(1-1/4)^{-1}(1-1/3)^{-1}=2$. The area is asymptotic to $4t^2 L$, giving the stated $\lambda$.

For the truncation error the argument of [RADIUS §3](../prior/RADIUS.md#3-uniform-bounds-on-exceptional-prime-factors) applies unchanged to full squares and single centers. Away from the exceptional primes the discarded factors are $1+O(q^{-2})$. The exceptional weights $\prod_{p\mid\Delta}(1+C/p)$ have bounded mean square, and the mean of $\sum_{p>P,p\mid\Delta}1/p$ is $O(\sum_{p>P}p^{-2})$. For each difference, fixing other starts and requiring its norm divisible by squarefree $e$ leaves $O(2^{\omega(e)}R^2/e)$ choices of the varying start by lattice spacing. Expanding over $e$ and applying Hölder to the fixed list of differences gives those bounds, also for any fixed weight power. Telescoping and Cauchy–Schwarz give a vanishing mean truncation error.

For ten readings there can also be tuples of distinct starts sharing a center. If there are $r<d$ connected components from center sharing, there are $O(L^{kr})$ choices and $b>kr$ by [RADIUS §2](../prior/RADIUS.md#shared-centers). The uniform bound in (5) with $\mathfrak S\ll(1+\log L)^{O(1)}$ makes their total contribution vanish. Repetitions of the identical start in different subsets are already included by first counting the distinct starts. The one-reading case has no center sharing between distinct starts.

## 4. Evaluation of the main terms

For $U^2$ each center on a separated tuple has multiplicity one or two. Its factor in (5) is $z_i$ in the first case and $z_i z_{i'}/(z_i+z_{i'})$ in the second. Integrate the reciprocal as $\int_0^\infty e^{-(z_i+z_{i'})u}\,du$. The factors $z_i$ take a negative derivative in each coordinate of the cumulative integral, recovering $f_j$. A singleton is evaluated at coordinate zero, making the result zero by interior support. Only identical subsets remain, giving $\|f_j\|_2^2$ per subset after taking out the arithmetic factor. Equation (6) with the unordered factor $1/j!$ gives the first claim of (3). The empty subset uses the scalar convention.

For $U^4$ each fixed integral in (5) is finite. There are finitely many incidence types for the four subsets since the maximum size is fixed. The separated types have bounded total by (6), and the others vanish as above. For $W$ the marked start lies outside both spectator subsets. Its block appears twice, giving $\|g\|_2^2$. Only identical spectator subsets remain in the limit by the same derivative argument for $f+Tf$. There are $j+1$ distinct starts with one marked, so the factor is $\lambda^{j+1}/j!$. This proves (3).

## 5. Making empty squares for one reading

Take $k=1$. The cancellation argument from §4 of the paper linked in §1 can be seen as follows. Fix $0<\beta<\gamma<\tau$ and a smooth cutoff $\chi$ on nonnegative reals between zero and one, equal to one through $\beta$ and zero from $\gamma$ on. There exists a nonnegative smooth function $\phi$ compactly supported inside $(0,\infty)$ with

$$
 \int\phi^2=1,\qquad \int\phi=\sqrt\lambda,\qquad
 \int u\phi(u)^2\,du<\beta.
$$

Indeed take $1/u$ on $[2,B]$ smoothly cut off outside $[1,2B]$ and normalize its $L^2$ norm. For this function $\psi$ we have $\int\psi\asymp\log B$ and $\int u\psi^2=O(\log B)$. The dilation $a^{-1/2}\psi(u/a)$ with $a=\lambda/(\int\psi)^2$ works for sufficiently large $B$.

Let $N$ be a large auxiliary integer and $r=\lfloor\sqrt N\rfloor$. Use only the levels $N-r+1\le j\le N$, with

$$
 f_j(\mathbf u)=\frac{(-1)^j}{\sqrt{r\alpha_j}}\,
 \chi\left(\sum u_i\right)\prod_{i=1}^j \sqrt N\,\phi(Nu_i).
$$

Under the squared product density the sum $s=\sum u_i$ has mean bounded strictly below $\beta$ and variance $O(1/N)$. Hence $\|f\|_\lambda^2=1+O(1/N)$. At a level where both $j$ and $j+1$ occur, the multiplier in $(f+Tf)_j$ after removing the signed product prefactor is

$$
 \chi(s)-\sqrt{\frac{j+1}{\lambda N}}\int\phi(v)\chi(s+v/N)\,dv.
$$

It equals $1-\sqrt{(j+1)/N}$ except on a set of squared product probability $O(1/N)$, by Chebyshev's inequality and bounded support of $\phi$. Everywhere its absolute value is at most one. The levels at the two ends, where only one term contributes, each cost at most $1/r$ in squared norm. Thus $\|f+Tf\|_\lambda^2\ll r^{-1}+(r/N)^2+N^{-1}\to0$.

Fix any admissible $g$, then freeze $N$ large enough that the limit of $\mathbb E W$ is less than half the positive limit of $\mathbb E U^2$. The arithmetic limits in (3) are needed only at these fixed parameters. By (2),

$$
 \mathbb E[U^2\mathbf1_{V=0}]\ge\mathbb E U^2-\mathbb E W.
$$

The limit inferior is positive. The fourth moment in (3) and Cauchy–Schwarz prove (1).

## 6. Why the same cancellation fails for ten readings

Take any $k\ge2$ in the **function-space calculation**. For $r\ge1$,

$$
 \|T^r f\|_\lambda^2
 \le \frac{1}{((k-1)r)!}
 \left(\frac{\tau^k}{(k-1)\lambda}\right)^r\|f\|_\lambda^2. \tag{7}
$$

Indeed integrate out $r$ whole blocks from a function of $n=j+r$ blocks. Write $s_i$ for the coordinate sum of block $i$. Apply Cauchy–Schwarz with weight $\prod_{i=j+1}^n s_i$ on the squared function. The integral of the reciprocal weight over the deleted blocks is at most

$$
 \int_{\sum s_i<\tau}\prod_{i=j+1}^n\frac{s_i^{k-2}}{(k-1)!}\,ds_i
 =\frac{\tau^{(k-1)r}}{(k-1)^r((k-1)r)!}.
$$

The integral is finite because $k\ge2$. After integrating also over the retained blocks, use symmetry of $|f_n|^2$ to replace the weight by its average over the $n!/(n-r)!$ ordered selections of $r$ different blocks. The sum of those products is bounded by $(\sum_i s_i)^r\le\tau^r$. Multiplication by $\alpha_j/\alpha_n=n!/((n-r)!\lambda^r)$ gives (7).

Since $T$ lowers the number of blocks, the finite inverse expansion $f=\sum_{r\ge0}(-T)^r(f+Tf)$ holds for every finite family. Estimate (7) gives

$$
 \|f\|_\lambda\le\|f+Tf\|_\lambda
 \sum_{r\ge0}\frac{(\tau^k/((k-1)\lambda))^{r/2}}{\sqrt{((k-1)r)!}}.
$$

The series converges for every fixed $\lambda>0$, independently of the number of levels. Thus arbitrary suppression by the particular marked upper bound (2) is impossible. More concretely, $\|g\|_2^2\ge k!/\tau^k$ by the simplex volume and $\int g=1$. At the proposed ten-prime median $\lambda=\log2$, (7) for $r=1$ gives $\|Tf\|_\lambda\le\|f\|_\lambda/2$. For any fixed nonzero family it follows from (3) that

$$
 \lim_{S\to\infty}\frac{\mathbb E W}{\mathbb E U^2}
 \ge\frac{(\log2)\,10!}{4\tau^{10}}>1.
$$

This rules out obtaining a positive lower bound for the empty probability by making the subtraction $\mathbb E U^2-\mathbb E W$ positive at that radius in this family. It says nothing adverse about the prime law itself. Other ways to majorize a prime pattern, or weights not built from complete starts, need separate analysis.

## 7. Finite checks

The [checker](../checks/check_holes.py) uses a sieve of ordinary integers for the complete one-reading experiment over the 28,235 eligible prime scales in $(250000,1000000]$. At integer square radii 1 through 5 the numbers with no prime were 10,347, 2,089, 596, 12 and 1, respectively. It also checks 2,040 small local identities from the residue calculation and 48 instances of (7) on symmetric step functions supported inside the unit simplex with $\lambda=1$. [Recorded output](../checks/check_holes.txt). The chosen finite radii are illustrative. They do not estimate the lower bound in (1) or establish a limiting law.
