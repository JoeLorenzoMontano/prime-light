# Ten readings with bounded numbers of prime factors

**Research draft for review.** The earlier transfer through small moduli only reached $\log y=o(\sqrt{\log S})$. We can use an average theorem for prime elements instead. This allows **every** $y\to\infty$ with $\log y=o(\log S)$ in the Poisson limit for sifted starts. With a fixed power of $S$ as cutoff, we give explicit first and second moment bounds and a high-coverage result for a restricted class of almost primes. The latter is at the same logarithmic **exponent** as the prime conjecture. The constants differ. No claim of novelty or unconditional simultaneous primality is made.

## 1. Statements

Use [the radius note](RADIUS.md), especially Sections 1–5. Put $\delta=\sqrt{-3}$, $\mathcal O=\mathbb Z[(1+\delta)/2]$, $\mathcal R=\mathbb Z[\delta]$ and $N(z)=|z|^2$. Choose a prime $h\equiv1\bmod6$ uniformly from $S^2<h\le4S^2$. Write $H=c+d\delta$ with $c,d>0$, $N(H)=h$. A start is $Z=a+b\delta$ with integers $0<a\le R$, $|b|\le R$. Its readings are

$$F_{m,r}=N(mZ+r\delta H)=(ma-3rd)^2+3(mb+rc)^2.$$

Use $(1,\pm1)$ and $(5^i,\pm1),(5^i,\pm3)$ for $1\le i\le q$, with $k=4q+2$. Keep $q$ fixed. Let $C=C_{\mathcal P}>0$ and $L_y=\rho^{-1}\prod_{p\le y}t_p$ be as in the radius note, with $\rho=\pi/(3\sqrt3)$ and $t_p=p^2/|(\mathcal O/p\mathcal O)^\times|$. Then $L_y\asymp\log y$ by the split prime product. For each fixed $t>0$ take
$$R=tL_y^{k/2},\qquad \mu=2Ct^2.$$

**A. Subpower cutoff.** If $y\to\infty$ and $\log y=o(\log S)$, the number of starts with all readings free of rational prime factors at most $y$ converges in distribution to $\operatorname{Poisson}(\mu)$. Requiring distinct values, different from $h$, makes no difference to this limit.

**B. Fixed power and bounded factors.** Set $k=10$ and $y=S^{1/360}$. Count only starts whose ten readings are distinct, different from $h$, squarefree, free of prime factors at most $y$, and each a product of at most **23** rational primes. Write $Y$ for this count. The proposed bounds are

$$
\begin{aligned}
0.99963&\le\liminf\frac{\mathbb E Y}{\mu}\le\limsup\frac{\mathbb E Y}{\mu}\le 1.00001,\\
0.9959&\le\liminf\frac{\mathbb E[Y(Y-1)]}{\mu^2}
\le\limsup\frac{\mathbb E[Y(Y-1)]}{\mu^2}\le 1.00001.
\end{aligned}
$$

These use **ordered** pairs. Choose $t=\sqrt{10000/(2C)}$, so $\mu=10000$. By Cauchy–Schwarz and monotonicity of $x^2/(x+b)$ in $x\ge0$ for $b>0$,
$$
 \liminf_{S\to\infty}\Pr(Y>0)\ge
 \frac{0.99963^2}{1.00001+0.99963/10000}>0.999.
$$

Thus in the limit more than 99.9% of prime scales have such a start within a radius of order $(\log h)^5$. This is an existence statement in growing shells. It gives no explicit starting shell and makes no assertion of 99.9% coverage for genuine primes. The lower cutoff on factors is part of the count. The moment bounds do not purport to count all almost-prime starts.

## 2. What the distribution theorem supplies

Draw uniformly from all four prime-norm points $\pm H,\pm\bar H$ over each $h$. This preserves the distribution of the count by sign and reflection symmetry. **All individual tuple probabilities below use this symmetrized experiment.** The ring $\mathcal O$ is Euclidean and each nonzero ideal has six generators. A prime-norm point of odd norm is in $\mathcal R$ exactly when it is $1\bmod 2\mathcal O$.

For an ideal $\mathfrak d$ coprime to 6, let $Q(\mathfrak d)$ be its norm, $\Phi(\mathfrak d)$ its number of invertible classes, and put
$$
 E(\mathfrak d)=\max_{\alpha\in(\mathcal O/\mathfrak d)^\times}
 \left|\Pr(H\equiv\alpha\bmod\mathfrak d)-\frac{1}{\Phi(\mathfrak d)}\right|.
$$

For every fixed $c_0<1$, fixed $K\ge1$ and $A>0$, the following estimate holds over squarefree ideals coprime to 6:
$$
 \sum_{Q(\mathfrak d)\le S^{c_0}} K^{\omega(\mathfrak d)} E(\mathfrak d)
 \ll_{A,K,c_0}(\log S)^{-A}. \tag{1}
$$
Here $\omega$ counts distinct prime ideals. We only need $c_0=0.995$.

**Justification.** Apply [Pollack, Lemma 2.3, pp. 4–5](https://www.pollack-math.net/titchmarsh-final.pdf#page=4), the prime-element form of Huxley's Bombieri–Vinogradov theorem. The input counts prime elements in imaginary quadratic fields of class number one. Use $x=4S^2$ and subtract the counts at $S^2$ from those at $4S^2$. For each $\mathfrak d$ use a generator of $2\mathfrak d$ as modulus, of norm $4Q(\mathfrak d)\le 4S^{c_0}$. This is below $x^{1/2}/(\log x)^B$ eventually for every fixed $B$. The Chinese remainder theorem combines the prescribed class modulo $\mathfrak d$ with $1\bmod 2\mathcal O$. Since $\Phi(2)=3$, the main term is
$$
  \frac{2(\operatorname{Li}(4S^2)-\operatorname{Li}(S^2))}{\Phi(\mathfrak d)}.
$$
Inert prime elements of rational prime-square norm number $O(S)$ in the entire shell. Removing them costs at most $O(S^{1+c_0})$ in the unweighted sum, since the number of ideals of norm at most $T$ is $O(T)$ by lattice counting. Dividing by the true number of points, asymptotic to $3S^2/\log S$, proves (1) for $K=1$. Indeed the same estimate at modulus 2 gives the denominator with arbitrary logarithmic savings, and $\sum 1/\Phi(\mathfrak d)$ is polylogarithmic on this support.

A residue class has spacing at least $\sqrt{Q(\mathfrak d)}$ in the complex plane. Packing disks gives $E(\mathfrak d)\ll\log S/Q(\mathfrak d)+1/\Phi(\mathfrak d)$. The sum of $K^{2\omega(\mathfrak d)}/\Phi(\mathfrak d)$ is bounded by the product of $1+K^2/(Q(\mathfrak p)-1)$ over prime ideals of norm at most $S^{c_0}$, which grows at most as a fixed power of $\log S$. Cauchy–Schwarz with the $K=1$ result proves (1).

## 3. A uniform comparison for tuples

Fix an ordered tuple of $j$ distinct starts. At 2 survival means $a+b$ is even at each start and at 3 it means $3\nmid a$. If either test fails, both models assign zero survival. At any prime ideal $\mathfrak p$ over $p\ge5$, $r\delta$ is invertible. Each of the $kj$ positions excludes at most one invertible residue of $H$ at this ideal. Take the union of these classes. Its probability for a uniform invertible step is $b_{\mathfrak p}\le kj/(Q(\mathfrak p)-1)$. Include both prime ideals above a split $p$ as distinct tests.

For now sieve the ideals with $Q(\mathfrak p)\le y$. Write $W$ for the survival probability in the independent uniform residue model. It is the product of $1-b_{\mathfrak p}$ subject to the two deterministic tests. Difference from the rational-prime cutoff comes only from inert primes $\sqrt y<p\le y$. In the independent model their omitted factors have product $1+O_{k,j}(y^{-1/2})$. For the true step, summing single-ideal errors from (1) bounds the probability of an omitted failure by $O_{k,j}(y^{-1/2})+O_A((\log S)^{-A})$, since $y^2\le S^{0.995}$ eventually in both cases. The number of tuples is $O_{j,k,t}((\log y)^{kj})$, so the total error tends to zero, even for slowly growing $y$.

Choose a fixed large $Q_0$ and impose the tests at norms $\le Q_0$ exactly. Partition the other ideals into blocks
$$
 y^{2^{-i-1}}< Q(\mathfrak p)\le y^{2^{-i}},\qquad i=0,1,\ldots
$$
retaining only norms above $Q_0$. By [Williams, Theorem 1](https://people.math.carleton.ca/~williams/papers/pdf/057.pdf) for the split progression $1\bmod 6$, the sum of $1/(Q(\mathfrak p)-1)$ over a block $(T^{1/2},T]$ tends to $\log 2$ as $T\to\infty$. Split primes contribute twice and the inert tail is summable. Increase $Q_0$ so that $b_{\mathfrak p}\le1/20$ in the blocks and the sum of the $b_{\mathfrak p}$ in each block is at most $B>kj\log 2$. The final partial block satisfies the same bound.

Let $D_i$ be a block's survival indicator. Use inclusion-exclusion bounds $U_i\ge D_i\ge T_i$ of orders $2(r+i)$ and $2(r+i)-1$ for a positive integer $r$. Multiply by the small-prime survival indicator throughout. The joint indicator lies between $\prod_i U_i$ and
$$
 \prod_i U_i-\sum_i(U_i-T_i)\prod_{\ell\ne i}U_\ell,
$$
by telescoping and $U_i\ge D_i\ge0$. In the uniform model the survival of each block has mean at least $\exp(-20B/19)$ and its expected gap is at most $B^{2(r+i)}/(2(r+i))!$. Set
$$
 g=e^{20B/19}\sum_{i\ge0}\frac{B^{2(r+i)}}{(2(r+i))!}.
$$
Independence between blocks bounds the upper expectation by $e^g W$ and the lower expectation by at least $(1-ge^g) W$. If a small-prime test makes survival impossible, use zero directly.

Every term in each expanded bound uses a squarefree ideal of norm at most
$$
 C_0 y^{4r+4},\quad C_0=\prod_{5\le p,\ \mathfrak p\mid p,\ Q(\mathfrak p)\le Q_0}Q(\mathfrak p),
$$
because $\sum_i 2(r+i)2^{-i}=4r+4$. Here $C_0$ is fixed. Each such ideal imposes at most $(kj)^{\omega(\mathfrak d)}$ invertible classes. Each product expansion picks any given ideal at most once, and there are $O(1+\log\log y)$ products. Thus whenever this support is below $S^{0.995}$, (1) transfers the bounds to actual prime steps with additive error $O_A((\log S)^{-A})$ for arbitrary $A$, uniform in the tuple.

In case A choose $r=\lfloor(\log S/\log y)^{1/2}\rfloor$. Then $g\to0$ and the support is $S^{o(1)}$. By Sections 2–5 of [RADIUS.md](RADIUS.md), summed independent survival probabilities over distinct ordered tuples tend to $\mu^j$, with shared-center contributions negligible. The uniform bounds above give the same factorial moments for the true steps. Standard alternating binomial bounds as in that note give the Poisson law. Equalities within a start cost only $O_k(S)$ points per fixed start by slicing the nonzero quadratic difference. Union over the polylogarithmic box and divide by the shell size to see this has vanishing probability. Each reading exceeds $h$ for large $S$, since $R=o(S)$ and the shortest parent term has modulus at least $\sqrt3|H|-O_k(R)$.

## 4. Keeping the number of factors bounded

Use $y=S^{1/360}$ and the following choices. The parameter $d$ is a real exponent for the extra ideal norm budget. The integer $m$ is a subset size in this section, unrelated to the multiplier in the pattern.

| Moment $j$ | $B$ | $r$ | $d$ | $m$ | $(4r+4)/360+d$ |
|---|---:|---:|---:|---:|---:|
| 1 | 7 | 16 | 0.80 | 9 | 0.988889… |
| 2 | 14 | 29 | 0.65 | 7 | 0.983333… |

The bounds $B>10j\log2$ hold. The last column leaves room below $0.995$ for the fixed small-prime product. The rough-count bounds of Section 3 therefore apply. We must now show that relatively few surviving tuples have a reading with at least 24 prime factors.

**Repeated factors.** A reading on a surviving tuple is already free of primes through $y$ after restoring the omitted inert tests. If $p>y$ and $p^2\mid N(m' Z+r'\delta H)$, its argument belongs to one of at most three ideals of norm $p^2$ (the two squares and their product in the split case, the inert ideal otherwise). The coefficient $r'\delta$ is invertible there. As the reading is $O_k(S^2)$, $p\ll_k S$. The number of possible step points per ideal is $O_k((S/p+1)^2)=O_k(S^2/p^2)$ by packing. Summing and dividing by the shell size costs $O_{k,j}((\log S)/y)$ per tuple, negligible even after summing over the box. Likewise the loss from equalities within a start is negligible at moment level by the preceding slicing estimate.

**A weighted count of extra divisors.** Fix a single reading with argument $E=m'Z+r'\delta H$. If $N(E)$ is squarefree, all prime factors above $y$ are split rational primes, and each supplies one distinct ideal divisor of $(E)$ of that same norm. If there are at least $n=24$ such factors, take any 24 of them. For the products $\mathfrak a$ of $m$ distinct ideals from this list define
$$
 w(\mathfrak a)=\left(1-\frac{\log Q(\mathfrak a)}{d\log S}\right)_+ .
$$
The average log norm of these products is at most $(m/n)\log N(E)\le(2m/n)\log S+O_k(1)$. Their weights therefore sum to at least
$$
 \binom{n}{m}\left(1-\frac{2m}{nd}+o(1)\right),\tag{2}
$$
with strictly positive limiting parenthesis. This is a deterministic lower bound for every such reading.

For an upper bound sum $w(\mathfrak a)$ over **all** products of $m$ distinct split prime ideals of norms above $y$ dividing $(E)$. Only $Q(\mathfrak a)<S^d$ contributes. For each product, the divisibility condition specifies a single class of $H\bmod\mathfrak a$ since $r'\delta$ is invertible there. If not a unit, it contributes nothing since $h>S^2$ and the modulus has smaller norm. Multiply the upper bound of Section 3 by this indicator. The uniform expectation is at most $e^g W/\Phi(\mathfrak a)$. The errors for the whole weighted sum still cost $O_A((\log S)^{-A})$ by (1). Indeed the small-sieve ideals have prime ideal norms $\le y$, whereas every prime factor ideal of $\mathfrak a$ has norm $>y$. Thus each combined squarefree ideal determines the two parts uniquely. Its norm is at most $C_0 S^{d+(4r+4)/360}$ and the weights are at most one. This separation is why no extra factor for the number of possible $\mathfrak a$ occurs in the error.

For nonnegative $u_i$, $(1-\sum_i u_i)_+\le\prod_i(1-u_i)_+$. Consequently
$$
 \sum_{\mathfrak a}\frac{w(\mathfrak a)}{\Phi(\mathfrak a)}
 \le \frac1{m!}
 \left[\sum_{\substack{\mathfrak p\ {\rm split}\\y<Q(\mathfrak p)< S^d}}
 \frac{1-\log Q(\mathfrak p)/(d\log S)}{Q(\mathfrak p)-1}\right]^m
 =\frac1{m!}\left(\log(360d)-1+\frac1{360d}+o(1)\right)^m.
$$
For the last equality use the split-prime reciprocal sum in Section 3 and partial summation. In the variable $u=\log Q(\mathfrak p)/\log S$ the limiting integral is $\int_{1/360}^{d}(1-u/d)\,du/u$. Replacing the reciprocal norm by $1/(Q-1)$ changes the sum by $o(1)$.

Divide by (2) and use a union bound over the $10j$ readings. With $(n)_m=n!/(n-m)!$, the proportion lost, measured against $W$ and apart from negligible additive errors, is at most $e^g D_j+o(1)$, where
$$
 D_j=\frac{10j\big(\log(360d)-1+1/(360d)\big)^m}
 {(n)_m(1-2m/(nd))}.
$$
Summing over distinct tuples and using the independent moments as in Section 3 therefore traps the limiting lower and upper ratios to $\mu^j$ between
$$
 1-e^g(g+D_j)\qquad\text{and}\qquad e^g.
$$

For $j=1$, $g<0.0000070$ and $D_1<0.000354$. For $j=2$, $g<0.0000034$ and $D_2<0.003922$. This proves B with the rounded outward bounds in Section 1. [check_constants.py](check_constants.py) verifies the roundings by rational inequalities, including the coverage bound. It checks arithmetic, not the analytic input.

## 5. What would close the genuine-prime gap?

At the radius of B, all actual ten-prime starts are among the restricted starts for sufficiently large $S$. Write $X$ for their count. If the fraction of all qualifying starts in a shell that are genuinely prime has positive lower limit, then $\liminf\mathbb E X>0$. Since $X\le Y$ and the second moment above is bounded at fixed $t$, Cauchy–Schwarz implies $\liminf\Pr(X>0)>0$. This criterion is about a ratio of totals, not a separate guarantee per scale.

The proof supplies **no** such positive fraction. It controls divisibility up to a power cutoff and limits the number of larger factors. A product of two sufficiently large primes can survive every one of these tests. The separate upper estimate in [PRIME_UPPER.md](PRIME_UPPER.md) applies directly to prime readings without relaxing the test. Even there, a lower estimate is still needed.
