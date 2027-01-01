# A sharp count for two signed-permutation orbits on the 3-sphere

**Theorem.** On the sphere of radius $2$ in $\mathbb R^4$, consider positive mixtures of two uniform signed-permutation orbits. The highest possible degree of polynomial exactness is **11**. Among such degree-11 rules, the minimum number of distinct points is **384**. It is attained by two orbits of 192 points each.

The point count is specific to this two-orbit restriction. Other symmetries and rules with more orbits can use fewer points.

## 1. What the rule integrates

Let $B_4$ act by all permutations and independent sign changes of the four coordinates. For a point $a$ with $\sum_i a_i^2=4$, write $O(a)$ for its set of distinct images. The rule is

$$
Q(f)=\frac{w}{|O(A)|}\sum_{a\in O(A)}f(a)
+\frac{1-w}{|O(B)|}\sum_{a\in O(B)}f(a),\qquad 0<w<1.
$$

Thus $w$ is the **total** weight of the first orbit. Exactness through degree $d$ means $Q(f)=\mathbb E f$ for every real polynomial of total degree at most $d$, with $\mathbb E$ the uniform probability average on the sphere.

Put $t_i=a_i^2$, $p_j=\sum_i t_i^j$, and let $e_j$ be the elementary symmetric polynomials in the $t_i$. Write $v=e_4=\prod_i t_i$. Both averages are unchanged by averaging the integrand over $B_4$. The sign average kills any monomial with an odd exponent. The permutation average then yields a symmetric polynomial in $t$ of degree at most five when $d=11$.

By the fundamental theorem of symmetric polynomials and $e_1=p_1=4$, the possible monomials in the remaining generators are $1,e_2,e_3,e_4,e_2^2,e_2e_3$. Since $p_2=16-2e_2$ and $p_3=64-12e_2+3e_3$, it suffices to match

$$
1,\quad p_2,\quad p_3,\quad v,\quad p_2^2,\quad p_2p_3.
$$

For nonnegative integer exponents $\alpha_i$ with $k=\sum_i\alpha_i$, the moments are

$$
\mathbb E\prod_i t_i^{\alpha_i}
=4^k\frac{\prod_i(1/2)_{\alpha_i}}{(2)_k},
\qquad (u)_j=\prod_{r=0}^{j-1}(u+r).
$$

Indeed, write a four-dimensional standard normal vector as $G=RU$. Its uniform direction $U$ is independent of its length $R$ by radial symmetry. Each $\mathbb E G_i^{2m}=2^m(1/2)_m$, while the chi-squared law of $R^2$ gives $\mathbb E R^{2k}=2^k(2)_k$. Divide the product of coordinate moments by the radial moment, then scale $U$ by $2$.

Expanding the relevant polynomials gives the following values. The last column will test degree 12.

| Quantity | $p_2$ | $p_3$ | $v$ | $p_2^2$ | $p_2p_3$ | $p_3^2$ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Sphere average | $8$ | $20$ | $2/15$ | $352/5$ | $192$ | $3936/7$ |

## 2. Classification and the degree-12 obstruction

Write $x=p_2-8$. Its required mean is zero and its variance is $32/5$. It is constant on each orbit, so one orbit alone cannot suffice. After a possible swap, $x_A=-s<0<x_B$. Using $Q(x)=0$ and $Q(x^2)=32/5$ gives

$$
x_A=-s,\qquad x_B=\frac{32}{5s},\qquad w=\frac{32}{32+5s^2}.
$$

On these two distinct $x$ values, $p_3$ is affine in $x$. Its intercept is $20$ and its slope is $Q(xp_3)/Q(x^2)=32/(32/5)=5$. Thus $p_3=20+5x$ on both orbits. The moment table now gives a universal obstruction

$$
Q\big((p_3-5p_2+20)^2\big)=0,
\qquad \mathbb E\big((p_3-5p_2+20)^2\big)=\frac{16}{7}.
$$

This polynomial has degree 12 in the original coordinates. Every degree-11 pair fails the same test.

Substitution into the formulas for $p_2,p_3$ gives $e_2=4-x/2$ and $e_3=(4-x)/3$. Hence **all degree-11 pairs** are obtained by choosing $s>0$ and $v_A,v_B\ge0$ satisfying

$$
w v_A+(1-w)v_B=\frac{2}{15},
$$

subject to the condition that, for each of the two pairs $(x,v)$, all four roots of

$$
F_{x,v}(z)=z^4-4z^3+(4-x/2)z^2-\frac{4-x}{3}z+v
$$

are real and nonnegative, counted with multiplicity. Use their square roots as the coordinates of a representative. This condition is necessary because $F_{x,v}(z)=\prod_i(z-t_i)$. Conversely, its coefficients ensure the correct radius and the forced relation between $p_2,p_3$. The equations for $x_A,x_B,w$ and the mean of $v$ then match all six test moments in Section 1.

For example, $s=2$, $v_A=17/80$ and $v_B=1/150$ give $w=8/13$. The quartics have alternating signs at $(0,1/4,1/2,7/4,2)$ and $(0,1/20,1/10,1,4)$ respectively, yielding four distinct positive roots each. That choice uses 768 points.

## 3. Why fewer than 384 points cannot work

First bound the parameter. Since $e_3\ge0$, we have $x_B\le4$, hence $s\ge8/5$. Write $h=1/\sqrt 3$. Direct expansion gives

$$
F_{-s,v_A}(z)=z(z-1-h)^2(z-2+2h)
+(s-4h)z(z/2-1/3)+v_A.
$$

At least one root exceeds $1$. Otherwise their sum of $4$ forces all four to equal $1$, giving $x_A=-4$ and $p_3=4$, in contradiction with $p_3=20+5x_A=0$. For $z>1$, the first term is nonnegative because $2-2h<1$. If $s>4h$ the second is strictly positive, ruling out such a root. This proves

$$
\frac85\le s\le\frac4{\sqrt 3},\qquad
\frac{8\sqrt 3}{5}\le x_B\le4,\qquad
\frac6{11}\le w\le\frac57.
$$

In particular $x_B>109/40>5/2$. For $v_B>0$, the inequality $\sum_i 1/t_i\ge16/\sum_i t_i=4$ gives $4v_B\le e_3(B)$. The same bound holds when $v_B=0$. Thus

$$
v_B\le\frac{4-x_B}{12}<\frac18<\frac2{15},
$$

so the required weighted mean forces $v_A>0$.

### Orbits with four positive squared coordinates

The centered power sums are $C_2=\sum_i(t_i-1)^2=4+x$ and $C_3=\sum_i(t_i-1)^3=4+2x$.

- A triple of equal roots would give deviations $(u,u,u,-3u)$ up to permutation. Then $C_2=12u^2$ and $C_3=-24u^3$, giving $0=C_2^3-3C_3^2=x^3+16$. This is impossible since $x\ge-4/\sqrt3$ implies $x^3+16>0$. This also excludes four equal roots.
- Two equal pairs would have $C_3=0$, so $x=-2$ and $s=2$. The deviations are two copies each of $\pm1/\sqrt2$ since $C_2=2$. Thus $v_A=1/4$ and $w v_A=2/13>2/15$, impossible since $v_B\ge0$.

The only multiplicities left are four distinct roots or one equal pair with two other distinct roots. They give $2^4\cdot4!=384$ or $2^4\cdot4!/2!=192$ distinct points, respectively.

### Orbits containing a zero

Only the second orbit can have a zero. If $v_B=0$ and $x=x_B<4$, divide $F_{x,0}$ by $z$ to obtain the cubic $g$. The following values have alternating signs.

$$
g(0)=\frac{x-4}{3},\quad
g(1/4)=\frac{40x-109}{192},\quad
g(1)=-\frac13-\frac x6,\quad
g(4)=\frac{44-5x}{3}.
$$

So there are three distinct positive roots and one zero in the quartic. This gives $2^3\cdot4!=192$ points.

If $v_B=0$ and $x_B=4$, the quartic is $z^2(z^2-4z+2)$ and the second orbit has $2^2\cdot4!/2!=48$ points. But then $s=8/5$, $w=5/7$ and $v_A=14/75$. The first quartic has signs $+,-,+,-,+$ at $0,1/4,1/2,3/2,3$. It gives four distinct positive roots and hence 384 points by itself. This case uses 432 total.

In all cases the disjoint orbits contain at least 384 points altogether.

## 4. An exact pair attaining 384 points

Make the first quartic have a repeated root $c$, and give the second orbit a zero. Define

$$
X(c)=\frac{4(3c^3-9c^2+6c-1)}{3c-1},\qquad
V(c)=\frac{c^2(c-1)(3c^2-6c+2)}{3c-1}.
$$

The factorization

$$
F_{X(c),V(c)}(z)=(z-c)^2\left(z^2-(4-2c)z+\frac{V(c)}{c^2}\right)
$$

follows by expansion. On $I=[42/25,17/10]$, the quadratic has positive sum and product of roots since $c<2$ and $3(c-1)^2>1$. Its discriminant $-8(2(c-1)^2-1)/(3c-1)$ is positive. Also

$$
X'(c)=\frac{12(6c(c-1)^2-1)}{(3c-1)^2}>0,\qquad
-\frac{21}{10}<X(42/25)<X(17/10)<-2.
$$

Set $s=-X(c)$, $v_A=V(c)$, $v_B=0$ and use Section 2 for $x_B,w$. Then $3<x_B<16/5$, so the second quartic has exactly one zero and three distinct positive roots by the cubic sign test.

It remains to make $wV(c)=2/15$. Clearing denominators gives the sextic

$$
P(c)=90c^6-180c^5-90c^4+360c^3-258c^2+72c-7.
$$

Indeed $240V(c)-(32+5X(c)^2)=16P(c)/(3c-1)^2$. Since $P(42/25)=-468289283/48828125<0$ and $P(17/10)=340961/100000>0$, the intermediate value theorem gives a root in $I$. Choose any such root. The classification now proves exactness, and Section 3 excludes a triple or a second equal pair in the first orbit. Each orbit therefore contains exactly 192 points.

The exact construction uses the polynomial root. The decimals below are provided for inspection.

| Orbit | Squared coordinates | Total weight |
| --- | --- | ---: |
| A | 1.695026531, 1.695026531, 0.176189336, 0.433757603 | 0.607238106 |
| B | 0, 0.155762124, 0.556054272, 3.288183604 | 0.392761894 |

## 5. Reproduction and related work

Run `python -B check.py` in this directory with Python 3 and SymPy. The script checks the moment identities, polynomial algebra, rational inequalities, and root isolation. A separate numerical check enumerates the distinct signed permutations and directly tests all 1,365 monomials of total degree at most 11. The argument above is the proof. The floating-point check helps catch implementation errors.

- [Nozaki and Sawa, *Note on cubature formulae and designs obtained from group orbits*](https://arxiv.org/abs/1102.4891) discuss Sobolev's reduction to invariant polynomials.
- [Tanino, Tamaru, Hirao and Sawa, *More on the corner-vector construction for spherical designs*](https://arxiv.org/abs/2501.11437) study generalized corner vectors and weighted hyperoctahedral designs, including examples on the 3-sphere. Their count of “proper” orbits excludes ordinary corner orbits. Here every orbit counts.
- [De la Harpe, Pache and Venkov, *Construction of spherical cubature formulas using lattices*](https://arxiv.org/abs/math/0505510) discuss smaller degree-11 examples on the 3-sphere, including Schur's 144-point formula and the 120 vertices of the 600-cell. The two-orbit restriction is essential to the result here.

This note makes no claim of priority.
