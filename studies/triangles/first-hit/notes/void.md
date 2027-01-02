# A uniform first-radius bound for ten readings with at most 23 factors each

**Research draft for review.** This note uses the arithmetic inputs of [RADIUS §§1–5](../prior/RADIUS.md) and [BOUNDED_FACTORS §§2–4](../prior/BOUNDED_FACTORS.md). It uses neither a prime-tuple hypothesis nor the proposed uniformity estimates for large boxes. The prime scale is genuine. The readings may all be composite.

## 1. Result

Use experiment B of BOUNDED_FACTORS. Choose a prime $h\equiv1\pmod6$ uniformly in $(S^2,4S^2]$. Write $H=c+d\sqrt{-3}$ with $c,d>0$ and $N(H)=h$, where $N(x+z\sqrt{-3})=x^2+3z^2$. For $Z=a+b\sqrt{-3}$ with integer coordinates $0<a\le R$, $|b|\le R$, take the ten norms
$$
 N(mZ+r\sqrt{-3}H),\qquad
 (m,r)=(1,\pm1),(5,\pm1),(5,\pm3),(25,\pm1),(25,\pm3).
$$
Set $y=S^{1/360}$ and $L_y=\rho^{-1}\prod_{p\le y}t_p$ as in RADIUS, with $C=C_{10}$ its positive local constant. In this notation $\rho=\pi/(3\sqrt3)$, $t_p=p^2/|(\mathcal O/p\mathcal O)^\times|$ for $\mathcal O=\mathbb Z[(1+\sqrt{-3})/2]$, and $C=\rho^{-10}\prod_p t_p^{10}v_p$ with $v_p$ the fraction of pairs $a,b$ modulo $p$ avoiding zero in all ten norms when $H=1$. At radius $R=tL_y^5$ let $Y(t)$ count starts whose readings are distinct, different from $h$, squarefree and each a product of at most 23 primes, all exceeding $y$. Set $\mu=2Ct^2$ and $V_S(t)=\Pr(Y(t)=0)$. Then
$$
 \boxed{\displaystyle\limsup_{S\to\infty}\sup_{t\ge0}
 |V_S(t)-e^{-\mu}|\le 0.0009.} \tag{1}
$$
On $0\le\mu\le1$ the signed error satisfies the sharper bounds
$$
 -10^{-9}-o(1)\le V_S(t)-e^{-\mu}
 \le 0.000041+o(1). \tag{2}
$$
For example, put $b=\sqrt{\log 2/(2C)}$. For all sufficiently large shells the median first radius for this test lies between $(1-2\cdot10^{-9})bL_y^5$ and $(1+0.00006)bL_y^5$. Substitute these endpoints into (2), using $0.69<\log 2<0.70$. The radius has order $(\log h)^5$, with the normalization of this particular almost-prime test. Equation (1) bounds the limiting error by a fixed constant. It gives no effective starting shell.

## 2. A square with a smooth cutoff

Let $X$ count starts passing just the prime-factor cutoff. Fix $t>0$. For an ordered tuple of $j$ distinct starts set $m=10j$. Use the symmetrized representatives of the step as in BOUNDED_FACTORS §2. Their sign and reflection symmetries preserve both counts. We recall the arithmetic inputs precisely.

* Under the independent uniform unit residues, let $W$ be the probability of passing the tests at prime ideals of norm at most $y$, with the deterministic tests at 2 and 3. Summed over the tuples, $W$ tends to $\mu^j$ by RADIUS §§2–5. The omitted inert primes and coincidences of readings cost $o(1)$ in each fixed moment by BOUNDED_FACTORS §§3–4. Every reading exceeds $h$ eventually at fixed $t$.
* The estimate (1) of BOUNDED_FACTORS §2 transfers expansions over squarefree ideals prime to 6 of norm at most $S^{0.995}$ from the independent law to prime steps. The total additive error is smaller than every negative power of $\log S$ when the sum of absolute coefficients of unit residue classes per ideal $\mathfrak d$ is at most $K^{\omega(\mathfrak d)}$ for a fixed $K$, allowing a fixed power of $\log S$. Thus summing over the polylogarithmically many tuples is harmless.

For a fixed tuple let $I_i$ indicate failure at ideal $i$ of norm $q_i$ above a sufficiently large fixed threshold and through $y$. Below the threshold impose all tests exactly. A failed deterministic test gives zero contribution. Use $W_0$ for the product of passing probabilities above the threshold. Each $I_i$ is a union of at most $m$ unit classes, with independent-model probability $b_i\le m/(q_i-1)\le1/2$. Set
$$
 f_i=\frac{b_i-I_i}{1-b_i},\quad w_i=\frac{b_i}{1-b_i},\quad
 s_i=\frac{\log q_i}{\log y}.
$$
Write $f_A,w_A$ for products over subsets and $s_A$ for the corresponding sum. Under the independent law the $f_A$ are orthogonal with second moments $w_A$. In particular $W_0=\prod_i(1-b_i)$, and $W_0w_A$ is the probability that the failed set is exactly $A$. Write $T$ for $s_A$ under this law.

For a nonnegative function $a\le1$ supported in $[0,u]$ with $a(0)=1$ put
$$
 G=\sum_A a(s_A)w_A=W_0^{-1}\mathbb E_0 a(T),\qquad
 U=\left(\frac{\sum_A a(s_A) f_A}{G}\right)^2.
$$
The all-pass indicator lies between $(1-\sum_i I_i)U$ and $U$, since $U=1$ on passage. Multiply both bounds by the exact small tests. Before this multiplication,
$$
 W_0\le\mathbb E_0 U= W_0\frac{\mathbb E_0 a(T)^2}{(\mathbb E_0 a(T))^2}.
$$
On $I_i=1$ we have $f_i=-1$. Orthogonality in the other coordinates gives
$$
 \mathbb E_0 I_i U=\frac{b_i}{G^2}
 \sum_{A\not\ni i}\big(a(s_A)-a(s_A+s_i)\big)^2 w_A. \tag{3}
$$

For the two-sided estimates take $u=178$ and $a(s)=\min(1,(u-s)_+)$ on $s\ge0$. Put $p=\Pr_0(T\ge176)$. The difference in (3) vanishes unless $s_A\ge176$ and has magnitude at most $s_i$. Thus the upper relative excess is at most $(1-p)^{-2}-1$ and the lower relative deficit at most $p\sum_i b_i s_i^2/(1-p)^2$. For upper estimates alone we also use $a(s)=\mathbf1_{s\le u}$. Its relative excess is at most $p/(1-p)$ for $p=\Pr_0(T\ge u)$.

For fixed $\theta>0$, uniformly in tuples, the split-prime reciprocal sum used in BOUNDED_FACTORS §3 and partial summation give
$$
 \sum_i b_i s_i^2\le m/2+o(1),\qquad
 \Pr_0(T\ge v)\le \exp\left(-\theta v+
 m\sum_{r\ge1}\frac{\theta^r}{r\,r!}\right)+o(1). \tag{4}
$$
Indeed for $g(x)=x^2$ or $e^{\theta x}-1$ the sum of $g(s_i)/(q_i-1)$ tends to $\int_0^1g(x)\,dx/x$. This follows first away from zero by the reciprocal sum. The part $s_i\le\epsilon$ is $O(\epsilon)$ by $g(x)=O(x)$ and $\sum_{p\le z}(\log p)/p\ll\log z$. Inert terms vanish by dominated convergence. The second bound uses the independent exponential moment.

The square has ideal norm support at most $y^{2u}$ before the fixed small tests, or $y^{2u+1}$ with the lower multiplier. To check transfer, expand $f_i=w_i-I_i/(1-b_i)$ and reduce powers of $I_i$ to $I_i$. For a prescribed monomial on $D$, each index outside $D$ contributes at most $(1+w_i)^2$ in the absolute coefficient sum, by dropping the support restrictions. Each index in $D$ contributes a bounded factor. The product of the former bounds is at most $W_0^{-2}$, canceled up to a constant by $G^{-2}$ since $\mathbb E_0 a(T)$ is bounded below. More explicitly, the two ways for an included index to occur in just one factor cost $2/(1-b_i)$. Its occurrence in both costs at most $(1+2b_i)/(1-b_i)^2$, giving $3/(1-b_i)^2$ in total. The omitted indices contribute at most $W_0^{-2}\prod_{i\in D}(1-b_i)^2$. This bounds the normalized coefficient by $4^{|D|}/(\mathbb E_0a(T))^2$. The lower multiplier adds at most $2|D|$ possible choices for a nonconstant term. The fixed small tests and at most $m$ classes per failed ideal therefore meet the transfer bound.

Use (4) with $\theta=0.7$ for $j\le12$ and $0.55$ for $j=13$. For $j=14$ use just the upper cutoff $u=179$, $\theta=0.45$. All supports fit since $358/360<0.995$. Transferring and summing gives
$$
 \left|\mathbb E(X)_j-\mu^j\right|\le\eta_j\mu^j+o(1)
 \quad (1\le j\le13),\qquad
 \mathbb E(X)_{14}\le(1+\eta_{14})\mu^{14}+o(1),
$$
where $(x)_j$ is the falling factorial and
$$
 \eta_{1},\ldots,\eta_{11}=10^{-11}\ \text{each},\qquad
 \eta_{12}=2\cdot10^{-8},\quad \eta_{13}=5\cdot10^{-5},\quad
 \eta_{14}=7\cdot10^{-5}. \tag{5}
$$

## 3. Deleting excessive factors once

Only the first moment is needed for the deletion, since
$$
 0\le V_S(t)-\Pr(X=0)\le \mathbb E(X-Y(t)).
$$
The square and equality exceptions cost $o(1)$ by BOUNDED_FACTORS §4. For a remaining reading with at least 24 prime factors, select 24. Sum the weights $(1-\log Q(\mathfrak a)/(d\log S))_+$ over products of ten of their prime ideals, where $Q$ denotes ideal norm and $d=0.9$. The sum is at least
$$
 \binom{24}{10}\left(1-\frac{20}{24d}+o(1)\right)
$$
by averaging logs as in that section. For an upper estimate allow all ten-element subsets of split prime ideals of norm above $y$ dividing the argument of that reading. Each product specifies at most one unit class. Multiply by the upper square of §2 with $m=10$, hard cutoff $u=17$, $\theta=1$. Its independent mean including the fixed tests is at most $(1.023+o(1))W$ by (4). The product has norm support within the allowed range since $d+34/360<0.995$. Small and additional ideals are disjoint and uniquely recovered from their product, so the same coefficient bound transfers the weighted sum.

The sum over all ten-element subsets of split prime ideals above the cutoff, with each weight divided by the unit group size of its product, tends to $J/10!$, where
$$
 J=\int_{x_i\ge1}\left(1-\frac{\sum_{i=1}^{10}x_i}{324}\right)_+
 \prod_{i=1}^{10}\frac{dx_i}{x_i}.
$$
Here $x_i=\log q_i/\log y$ and $324=360d$. The split-prime reciprocal sum gives convergence on this compact support by approximation by rectangles. Repeated ideals have vanishing mass since the largest individual reciprocal tends to zero. Summing over ten readings shows
$$
 \mathbb E(X-Y(t))\le
 \frac{10\cdot1.023 J}{(24)_{10}(1-20/(24d))}\mu+o(1)
 \le 0.00004\mu+o(1). \tag{6}
$$

To bound $J$, let $F_r(z)$ integrate $\prod dx_i/x_i$ over $r$ coordinates satisfying $x_i\ge1$ and $\sum_i x_i\le z$, and set $F_0(z)=1$ for $z\ge0$. Then $F_r(z)=0$ for $z\le r$ when $r>0$ and
$$
 zF_r'(z)=r F_{r-1}(z-1),\qquad
 J=\frac1{324}\int_0^{324}F_{10}(z)\,dz .
$$
For the derivative at $z>r$, integrate on the slice of sum $z$, eliminating one coordinate. Multiplication by $z=\sum x_i$ cancels one denominator at a time, giving the $r$ equal terms. The check uses mesh $1/100$. On each interval bound the numerator of the derivative at the right endpoint and its denominator at the left, rounding each increment up to a multiple of $10^{-16}$. A final upper sum gives (6).

## 4. Integer polynomial bounds for the void probability

This step applies to any nonnegative integer count satisfying the moment bounds. For a list of positive integers $A$ put
$$
 P_A(x)=\prod_{a\in A}(1-x/a)(1-x/(a+1)).
$$
On nonnegative integers $P_A$ bounds the indicator of zero from above, and $(1-x)P_A$ bounds it from below. Use seven pairs for the upper bound and six pairs for the lower. Expand the chosen polynomial $P(x)=\sum c_j(x)_j$ with $c_j=\Delta^j P(0)/j!$ for forward differences. The leading upper coefficient is positive, which is why the fourteenth moment needs only an upper bound.

For each such test the one-sided error around $e^{-\mu}$ is at most
$$
 \left|\sum_{j\ge0}c_j\mu^j-e^{-\mu}\right|
 +\sum_{j\ge1}|c_j|\eta_j\mu^j+o(1), \tag{7}
$$
adding $0.00004\mu$ on the upper side for (6). Indeed the first term is the error of the polynomial on a Poisson variable, and the second follows from (5). On $[a,b]$ the first term is bounded by its value at $b$ times $e^{b-a}$, since multiplying by $e^\mu$ gives a series with nonnegative coefficients $|P(n)|/n!$ for $n\ge1$.

The accompanying [rational arithmetic check](../checks/check_void.py) gives the lists of root pairs and certifies these bounds with rational arithmetic on subintervals of length $1/100$. It uses $e^{b-a}\le1/(1-b+a)$ and Taylor bounds for the exponential. The upper error through $\mu=9$ is below $0.000896$ and the lower error through $7.5$ is below $0.000885$. For larger means use monotonicity of the void probability on the upper side and $e^{-7.5}$ on the lower side. The check also verifies (2).

The arithmetic estimates so far hold at each fixed $t$, including the trivial case $t=0$. To pass to uniform bounds on a compact interval, use a fixed finite mesh in $\mu$ on which the variation of $e^{-\mu}$ in each cell is at most $\epsilon$. Sandwich the void probability between its values at the endpoints, take the limit superior, then let $\epsilon$ tend to zero. The preceding tail argument proves (1) on the full half-line.

For the ten genuine primes, (7) would apply directly without (6) if the required moment bounds were proved for their count. None of the divisor estimates here supplies those bounds. Even a product of two large primes can pass every test in this note.
