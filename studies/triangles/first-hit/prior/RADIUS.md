# The first successful radius for centered fives

**Research note for review.** There are three different conclusions.

| Setting | Result | Status |
|---|---|---|
| Prime readings at prime scales | Bounds for every fixed factorial moment and a bound for two starts that share a translated center | Upper bounds proved below |
| Congruence tests at a uniformly chosen unit step modulo a primorial | Poisson count and first-radius limit | Proved below |
| Prime readings at prime scales | The same limit with the arithmetic normalization | Conditional on the unproved estimate in Section 6 |

The useful prediction for a uniformly chosen eligible prime in a large shell is

$$
\Pr\{R_*(h)>t(\log h)^{k/2}\}\ \longrightarrow\ \exp(-2C_{\mathcal P}t^2),\qquad t\ge0.
\tag{1}
$$

This would give a median asymptotic to $\sqrt{\log 2/(2C_{\mathcal P})}$ in units of $(\log h)^{k/2}$. Section 6 isolates the missing step. The factor 2 is the area of the half-square. No factor for the number of representations is needed.

## 1. Counts and normalizations

Put $\delta=\sqrt{-3}$, $\mathcal R=\mathbb Z[\delta]$ and $N(a+b\delta)=a^2+3b^2$. Fix $q\ge1$ and use

$$
\mathcal P=\{(1,\pm1)\}\cup\{(5^i,\pm1),(5^i,\pm3):1\le i\le q\},\qquad k=4q+2.
$$

Let $B_R$ consist of $Z=a+b\delta$ with $a,b$ integral, $0<a\le R$ and $|b|\le R$. Its size is $n_R=\lfloor R\rfloor(2\lfloor R\rfloor+1)$. Write $F_{m,r}(H,Z)=N(mZ+r\delta H)$.

**Prime experiment.** Choose $h$ uniformly among primes $h\equiv1\pmod 6$ in $S^2<h\le4S^2$. Take $H=c+d\delta$ with $N(H)=h$. Write $X_R$ for the number of starts in $B_R$ whose readings $F_{m,r}$ are distinct primes above seven different from $h$. Distinctness is required within each start. Set $R_*=\inf\{R:X_R>0\}$, allowing infinity. Use $L=2\log S$.

Equivalently choose $H$ uniformly among the prime-norm points of the shell once $S>2$. Indeed the Euclidean Eisenstein ring $\mathcal O=\mathbb Z[(1+\delta)/2]$ has two conjugate prime ideals above $h$. Each has six generators, of which exactly two lie in $\mathcal R$. To see the last claim, reduce modulo $2\mathcal O$. The quotient is $\mathbb F_4$, the image of $\mathcal R$ is $\mathbb F_2$, and the six units cover $\mathbb F_4^\times$ twice. Thus the four choices are $\pm H,\pm\bar H$. Negating $H$ permutes the readings and conjugating $H$ also reflects $b$ to $-b$. Both preserve the count and first radius.

**Local constants.** For a rational prime $p$ let $v_p$ be the fraction of $Z\bmod p\mathcal R$ with every $F_{m,r}(1,Z)$ nonzero modulo $p$. Put

$$
\rho=\frac{\pi}{3\sqrt3},\quad
t_p=\frac{p^2}{|(\mathcal O/p\mathcal O)^\times|},\quad
C_{\mathcal P}=\rho^{-k}\prod_p t_p^k v_p.
$$

These are the constants in the recovered note *Prime patterns at almost every prime scale*, Section 4. At 2 and 3 the pairs $(t_p,v_p)$ are $(4/3,1/2)$ and $(3/2,2/3)$. For the split and inert descriptions that follow restrict to $p>3$. At a split prime, each field coordinate of $Z$ excludes the distinct values $-r\delta/m$. At an inert prime the field has $p^2$ elements and one omits positions with $p\mid m$ from the list of exclusions. At split primes $Z=0$ works, and at inert primes $Z=1$ works. Outside finitely many primes there are $k$ exclusions per coordinate at split primes, or $k$ exclusions in the field at inert primes. Thus $t_p^k v_p=1+O_k(p^{-2})$ there and $C_{\mathcal P}>0$.

**Congruence experiment.** Let $P_y=\prod_{p\le y}p$. Choose a single $H$ uniformly modulo $P_y\mathcal R$ subject to $\gcd(N(H),P_y)=1$. Count $Z\in B_R$ for which $\gcd(\prod_{m,r}F_{m,r}(H,Z),P_y)=1$ and denote this count by $X_R$ when discussing this experiment. Use

$$
L=\rho^{-1}\prod_{p\le y}t_p.
$$

Here $L\to\infty$ as $y\to\infty$ by Mertens' theorem for the split primes. All starts use the same step. Independence across primes holds by the Chinese remainder theorem. Dependence between starts will be handled explicitly. There is no condition on equality of integer values in this residue experiment.

## 2. A bound for multiple successes

For $j\ge1$ fixed, let $(X)_j=X(X-1)\cdots(X-j+1)$ and $u=R^2/L^k$. In either experiment, uniformly for $R\ge1$ with the extra restriction $R\le\sqrt S$ for primes, we have as $L\to\infty$

$$
\mathbb E(X_R)_j \ll_{q,j} u^j+\sum_{b=1}^{j-1}\frac{u^b}{L^{2(j-b)+2}}.
\tag{2}
$$

The first term bounds tuples with no shared center, defined below. The sum bounds the rest. In particular

$$
\Pr(X_R\ge2)\ll_q u^2+u/L^4.
$$

At $R=tL^{k/2}$, the probability of any successful pair sharing a center is $O_{q,t}(L^{-4})$. Thus the obvious arithmetic overlaps become rare even in the prime experiment. The bound gives no positive lower estimate for the probability of one hit.

### Shared centers

For a tuple $\mathbf Z=(Z_1,\ldots,Z_j)$ with distinct starts, form the set

$$
\mathcal D=\{(m/r)Z_i:1\le i\le j,\ (m,r)\in\mathcal P\}.
$$

A member $D$ specifies the translated center $-D/\delta$ in the $H$-plane since $F_{m,r}=3r^2 N(H+D/\delta)$. Join two starts if they contribute a common member. With $b$ connected components, every start in each component is a positive rational multiple of a root start. Positivity uses $a>0$. The possible ratios form a finite list depending only on $q,j$, by multiplying the finitely many possible edge ratios along paths of length at most $j-1$. There are $O_{q,j}(R^{2b})$ such tuples.

Write $M=|\mathcal D|$. When $b=j$, $M=kj$. Otherwise

$$
 M\ge kb+2(j-b)+2.
\tag{3}
$$

To prove this, take the positive multipliers $A=\{5^i:0\le i\le q\}\cup\{5^i/3:1\le i\le q\}$. If $\lambda>0$, $\lambda\ne1$, then $|A\cap\lambda A|\le |A|-2$. Indeed a nonempty intersection requires $\lambda=5^u3^v$ with $u,v$ integral. For $v=0$ a nonzero shift loses at least one point in each of the two rows of exponents. For $|v|=1$ the overlap has size at most $q\le2q-1$, and for larger $|v|$ it is empty. In a component of size $s\ge2$ order the distinct positive dilation factors. The second adds at least two positive multipliers and each further one adds at least its new maximum. The negative multipliers double that count. Thus this component supplies at least $k+4+2(s-2)$ members. Singletons supply $k$ and components are disjoint, proving (3).

## 3. Uniform bounds on exceptional prime factors

Retain one reading per member of $\mathcal D$. Fix a component configuration, including its rational dilation factors and the representatives. The $D$ are fixed rational multiples of the $b$ root variables. Adjoin $D=0$ to account for the step. Clear all denominators with a fixed integer $Q$ and put

$$
\Delta=\prod_{D<D'} N\big(Q(D-D')\big)>0,
$$

using any ordering of the distinct members including zero. Work off the equalities between those members. Omit a fixed finite set of primes containing those dividing $6Q$, any $m,r$, any nonzero integer coefficient of the linear differences after clearing denominators, and all primes $\le10(kj+1)$. Call the remaining primes regular. For any fixed $A_0>0$ define

$$
 W(\Delta)=\prod_{p\mid\Delta,\ p\ \mathrm{regular}}(1+A_0/p).
$$

For any fixed positive integer $d$, the sum of $W(\Delta)^d$ over the allowed root tuples divided by $n_R^b$ is $O_{q,j,A_0,d}(1)$. Also

$$
\frac1{n_R^b}\sum_{\text{allowed roots}}\ \sum_{p>z,\ p\mid\Delta,\ p\ \mathrm{regular}}\frac1p \ll_{q,j} \sum_{p>z}p^{-2}.
\tag{4}
$$

**Proof.** Consider a single nonzero difference $U$ in the product. Fix all but one variable in it with nonzero coefficient. For squarefree $e$ supported on regular primes, the condition $e\mid N(U)$ is a union of at most $2^{\omega(e)}$ residue conditions. At a split prime choose one of the two coordinates to vanish. At an inert prime the entire field element must vanish. Within each choice any two values of the free variable have difference of norm divisible by $e$, by invertibility of its coefficient. Thus their complex distance is at least $\sqrt e$. Also $0<N(U)\ll_{q,j}R^2$. Disjoint disks give $O_{q,j}(R^2/e)$ possibilities per choice for $e\ll_{q,j}R^2$, and no possibilities above the size bound. This proves (4) by taking $e=p$ and summing over differences.

For the moment bound, dominate the product for $\Delta$ by the separate products for all $N(U)$. Apply Hölder over the finitely many differences. Each resulting fixed power of $(1+A_0/p)$ is at most $1+C/p$ for a fixed $C$. Expansion over squarefree $e$ and the preceding count bound the normalized sum for each difference by a constant times $\prod_p(1+2C/p^2)$. This proves the claims. Restrictions on roots, such as integrality of their other dilates, can be dropped in these upper bounds so long as the difference under consideration stays nonzero.

## 4. Step counts for a fixed tuple

In either experiment the following bound holds, with a sufficiently large fixed $A_0$.

$$
 \Pr(\text{all retained readings pass}) \ll_{q,j}\frac{W(\Delta)}{L^M}.
 \tag{5}
$$


**Congruences.** Let $P_p(\mathbf Z)$ denote the probability, over $H\bmod p\mathcal R$ conditional on $N(H)$ being a unit, that the retained readings all survive. Set $f_p=t_p^M P_p$. For a regular prime with $p\nmid\Delta$ the $M$ centers and zero are distinct in each field coordinate. Thus

$$
P_p=
\begin{cases}
(1-M/(p-1))^2 & p\text{ split},\\
1-M/(p^2-1) & p\text{ inert}.
\end{cases}
$$

Consequently $f_p=1+O_{q,j}(p^{-2})$ there. At a regular prime dividing $\Delta$ there are at most $M$ excluded nonzero values per coordinate, so $f_p=1+O_{q,j}(1/p)$. At all other primes use $0\le f_p\le t_p^M$. Hence for any cutoff $y$

$$
\prod_{p\le y} P_p=L^{-M}\rho^{-M}\prod_{p\le y} f_p\ll_{q,j} L^{-M} W(\Delta).
$$

This gives (5) by the Chinese remainder theorem.

**Primes.** Here the following upper sieve extends Sections 3–4 of the recovered note *Which prime scales can work?* Let $\kappa=M+1$ and $D_0=\lfloor S^{1/10}\rfloor$. Sieve with regular split primes $p\le D_0$ not dividing $\Delta$. Each excludes a fraction $\alpha_p=1-(1-\kappa/p)^2$ of step pairs, counting the step norm itself. All desired prime norms exceed $D_0$ for large $S$ because $|mZ+r\delta H|\ge\sqrt3 S-2m\sqrt S$. Denote the forbidden indicator by $I_p$. Use $g_p=(\alpha_p-I_p)/(1-\alpha_p)$ and $w_p=\alpha_p/(1-\alpha_p)$. Then $|g_p|\le1$, its mean is zero and its mean square is $w_p$. Extend both by products to squarefree integers supported on the sieving primes, including 1. Write $G=\sum_{d\le D_0}w_d$ on this support.

On a surviving step the sum $\sum_{d\le D_0}g_d$ equals $G$. The sum of its square in $[-2S,2S]^2$ is $O(S^2G+SD_0^4)$. Indeed, modulo $[d,e]=\operatorname{lcm}(d,e)$ the cross product has mean zero unless $d=e$, in which case it has mean $w_d$. Incomplete blocks cost $O(S[d,e])$ per pair. As $G\ge1$, there are $O(S^2/G)$ survivors.

Set $Y=D_0^{1/(8\kappa)}$. Give products of sieving primes up to $Y$ probabilities proportional to $w_d$. The mean of $\log d$ is at most $2\kappa\sum_{p\le Y}(\log p)/p\le4\kappa\log Y$ by counting prime factors in $\lfloor Y\rfloor!$. Thus at least half the weight has $d\le D_0$. It follows that

$$
 G\ge\tfrac12\prod_{p\le Y\ \text{sieving}}(1-\kappa/p)^{-2}
 \gg_{q,j}(\log S)^\kappa/W(\Delta).
$$

The last inequality uses [Williams, Theorem 1](https://people.math.carleton.ca/~williams/papers/pdf/057.pdf) in the progression $1\bmod 6$ and $(1-\kappa/p)^{-2}\ge(1-1/p)^{-2\kappa}$ at the included primes. Fixed exclusions cost a constant and $W$ covers the remaining losses. By the [prime number theorem in fixed progressions](https://www.math.purdue.edu/~sahay5/mth598.pdf#page=9) and the four representations, the denominator in the step probability is asymptotic to $3S^2/\log S$. This proves (5).

**Conclusion for (2).** Every successful tuple passes all retained tests. Sum (5) over each configuration of $b$ roots using Section 3. Its contribution is $O_{q,j}(R^{2b}/L^M)$. Now use (3) and the finite number of configurations. Ordered distinct tuples give the factorial moment exactly.

## 5. Averaging the singular series and the congruence limit

Call a tuple *separated* if it has $kj$ distinct centers. Repeated starts are thereby excluded. For these tuples put

$$
\mathfrak S_y(\mathbf Z)=\rho^{-kj}\prod_{p\le y} f_p(\mathbf Z),\qquad
\mathfrak S(\mathbf Z)=\lim_{y\to\infty}\mathfrak S_y(\mathbf Z).
$$

The limit exists by the bounds in Section 4 and may vanish. As $R\to\infty$ and $y\to\infty$ independently,

$$
\frac1{n_R^j}\sum_{\mathbf Z\in B_R^j\ \text{separated}}\mathfrak S_y(\mathbf Z)
\ \longrightarrow\ C_{\mathcal P}^j.
\tag{6}
$$

The same holds with $\mathfrak S$. Here the average includes the normalizing power of $\rho$.

**Proof.** First truncate at fixed $z$. With $M=kj$, define the local factors for all tuples using every reading, even repeats, for this finite calculation. Nonseparated tuples occupy $O_{q,j}(R^{-2})$ of the box and have bounded truncated factors for fixed $z$. By equidistribution of the box modulo $P_z$, the limiting average factors prime by prime. Conditional on any unit $H\bmod p$, multiplication by $H^{-1}$ permutes each midpoint residue. The fraction of surviving tuples is therefore $v_p^j$. The truncated mean tends to $(\rho^{-k}\prod_{p\le z} t_p^k v_p)^j$.

To remove the truncation take $z$ above the fixed exclusions. For any $y\ge z$ including infinity, telescoping the products on separated tuples gives

$$
 |\mathfrak S_y-\mathfrak S_z|
 \ll_{q,j} W(\Delta)\left(\sum_{p>z}p^{-2}+\sum_{p>z,\ p\mid\Delta}p^{-1}\right).
$$

Indeed every partial product is bounded by a constant times $W$ and the individual differences from 1 have the stated bounds. The second sum in parentheses has mean tending uniformly to zero by (4). It is bounded by a constant times $W$ by expansion. Cauchy–Schwarz, applied to its square root times $W$ times its square root, and the third moment bound of Section 3 give a vanishing mean error. This proves (6).

**Poisson law in the congruence experiment.** Take $R=tL^{k/2}$ for fixed $t>0$. For separated tuples the joint probability equals $L^{-kj}\mathfrak S_y$. By (6) and $n_R/L^k\to 2t^2$, their contribution to the factorial moment tends to $(2C_{\mathcal P}t^2)^j$. All other ordered distinct tuples contribute $o(1)$ by (2). Thus

$$
 X_{tL^{k/2}}\ \Longrightarrow\ \operatorname{Poisson}(2C_{\mathcal P}t^2).
\tag{7}
$$

For completeness, for fixed $m\ge0$ the partial sums of $\sum_{i\ge0}(-1)^i\mathbb E(X)_{m+i}/(m!i!)$ bound $\Pr(X=m)$ from above at even cutoffs and below at odd cutoffs. This follows from the alternating binomial sum for $X-m$ multiplied by $\binom Xm$ when $X\ge m$. Pass to the limit at each fixed cutoff and then let the cutoff grow to get the Poisson probabilities. In particular the first congruence survivor lies beyond $tL^{k/2}$ with limiting probability $\exp(-2C_{\mathcal P}t^2)$. At $t=0$ the box is empty.

## 6. What is missing for primes

Use the prime experiment with $L=2\log S$ and $R=tL^{k/2}$. For a separated tuple let $A_S(\mathbf Z)$ be the fraction of prime-norm step points of the shell for which all $kj$ readings are prime, temporarily allowing equal values.

**Hypothesis H.** For each fixed $j\ge1$, $t>0$ and $\epsilon>0$,

$$
 \#\{\mathbf Z\in B_R^j\ \text{separated}:
 |L^{kj}A_S(\mathbf Z)-\mathfrak S(\mathbf Z)|>\epsilon\}=o(n_R^j).
\tag{8}
$$

This is a typical-shift prime-tuple estimate in the two step coordinates, with the condition that the step norm itself is prime. The logarithmic scale is natural since every reading has logarithm $L+O_q(1)$ uniformly in the box. The special factor at $p=h$ in the finite fixed-step model tends uniformly to 1 as $h\to\infty$. Equation (8) is an assumption. The large-box argument of the earlier notes does not establish it. Fixing the shifts makes the maps depend on the same two coordinates with parallel linear parts, and the earlier absolute errors for variable shifts are too large on these boxes.

**Conditional deduction.** Both quantities inside the difference in (8) are $O_{q,j}(W(\Delta))$ by Section 4. They have bounded second moments over tuples by Section 3. Cauchy–Schwarz on the exceptional tuples and the bound $\epsilon$ elsewhere show that their mean absolute difference is $o(1)$. Hence (6) applies to the normalized counts. To restore distinctness, every reading exceeds $h$ for large $S$ in these boxes. Two readings from different centers cannot be identical quadratic polynomials in $(c,d)$ since their unique minima have different locations. A nonzero quadratic in those coordinates has $O(S)$ zeros in the step square by slicing, including at most two exceptional slices if it depends on the sliced variable. Thus deleting all equalities costs $O_{q,j}(n_R^j\log S/S)=o(1)$ in the factorial moment. The shared centers cost $o(1)$ by (2). This proves (7) for primes under H.

Taking the zero-count probability gives (1) first with $L$ in place of $\log h$. Since $L<\log h\le L+\log4$, squeeze between fixed nearby $t$ values and use continuity to obtain (1) as written.

**A shorter intermediate target.** Assuming (8) only at $j=1,2$ gives $\mathbb E X_R\to\mu=2C_{\mathcal P}t^2$ and $\operatorname{Var}X_R\to\mu$. Then Cauchy–Schwarz and the first moment give

$$
 \frac{\mu}{1+\mu}\le\liminf\Pr(R_*\le R)
 \le\limsup\Pr(R_*\le R)\le\min(1,\mu).
$$

These two inputs alone would locate the first-radius scale in probability. A direct estimate for the mean signed discrepancy at each of these orders also suffices. Neither estimate follows from the upper sieve.

## 7. Scope and precedents

The factorial-moment method follows the line of Gallagher and [Kowalski, Theorem 1.3](https://people.math.ethz.ch/~kowalski/singular-series-distribution.pdf#page=4) for polynomial patterns in short intervals. Here the varying objects are two-dimensional norm shifts with a common prime step. The dilation calculation, the lattice bound for products of differences and the conditional local factors address this setting. This note makes no priority claim and has not been independently peer reviewed or formally verified.

The congruence experiment samples all unit steps modulo a primorial. This sample space can be enormously larger than the prime shell. The [partial transfer](earlier/TRANSFER.md) retains the true prime step while testing only small divisors of the readings. Making the readings themselves prime requires further input such as (8). At currently tested scales a search radius can greatly exceed $\sqrt h$, whereas the asymptotic calculation eventually has $R=o(\sqrt h)$. Finite forecasts should retain the varying logarithms and actual cutoffs. The limit here gives no certified finite forecast, no guarantee for a specified prime and no bound on the largest first radius.

**Reproducibility.** Run `python3 check_radius.py` with Python 3.10 or later and assertions enabled. For depths 1 through 4 it checks 3,650 sets of two to four rational dilations in which every other dilate intersects the first. It also checks the finite first- and second-moment identities, covering 185,300 ordered residue pairs across those depths and primes 2, 3, 5, 7, 11, 13. A separate direct count tests the two formulas for separated centers at 223 and 227. These are finite checks of the local calculations only.
