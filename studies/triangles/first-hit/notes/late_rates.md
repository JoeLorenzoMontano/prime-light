# A survival curve for one lattice reading

**Analytic draft for review.** A free reading has a conditional survival curve with no correction of order $1/\log X$ when the screening threshold uses that reading's own norm. This remains true in a small box and a prescribed arithmetic progression. It gives a comparison experiment around any actual reading from the prime search. The passage from a fresh nearby reading to the unchanged one remains open.

## 1. Uniform one-reading estimate

Write $\delta=\sqrt{-3}$, $\mathcal O=\mathbb Z[(1+\delta)/2]$, $\mathcal R=\mathbb Z[\delta]$, $N(z)=|z|^2$ and $L=\log X$. Take a convex region intersected with $cX<N(z)\le CX$ for fixed $0<c<C$ and denote the result by $D$. Use ordinary Euclidean area in the complex plane. Fix an ideal $\mathfrak q$ of $\mathcal O$ with $N\mathfrak q\le L^B$ for fixed $B$, allowing it to vary with $X$, and a unit class $u\bmod\mathfrak q$. Put $\varphi_K(\mathfrak q)=|(\mathcal O/\mathfrak q)^\times|$. Let $A(b)$ count the elements $z\in D\cap\mathcal O$ in that class whose norm $n$ has no rational prime divisor $\le n^b$. For every fixed $0<a<1/2$ and $H>0$, uniformly in $a\le b\le1/2$,

$$
 A(b)=\frac{6}{\pi\varphi_K(\mathfrak q)}F(b)
 \int_D\frac{d\operatorname{area}(z)}{\log N(z)}
 +O_{a,B,c,C,H}(X L^{-H}),\qquad
 F(b)=\frac{\omega(1/b)}b . \tag{1}
$$

Here $\omega$ is Buchstab's function. For $1/3\le b\le1/2$,

$$
 F(b)=1+\log((1-b)/b).
$$

For $\operatorname{area}(D)\gg X/L^J$ with fixed $J$, a uniform element in this region and class, conditioned on passing $b$, passes $d\in[b,1/2]$ with probability

$$
 \boxed{\displaystyle\frac{F(d)}{F(b)}+O_H(L^{-H})} \tag{2}
$$

for every fixed $H$, by taking a larger exponent in (1). Constants can depend on all fixed parameters. This is an asymptotic with no useful numerical error asserted at the experimental sizes.

For the free norm $x^2+3y^2$ with positive integer coordinates take the first quadrant and the class $1\bmod 2\mathcal O$. Indeed $\mathcal R=\mathbb Z+2\mathcal O$ and odd norm forces class 1 within this order. For $X<n\le 2X$, since $\varphi_K(2\mathcal O)=3$, this gives

$$
 A(b)=\frac{F(b)}{2}\int_X^{2X}\frac{dt}{\log t}
 + O_H(X L^{-H}).
$$

Thus the absolute count has the factor $1+(1-2\log 2)/L+O(L^{-2})$ relative to $XF(b)/(2L)$, by expansion of the integral. It cancels in the conditional rate, as do all further inverse-log terms. In particular the probability of primality from the cube-root screen is $1/(1+\log 2)$ up to the stated errors. This sharpens the [earlier leading-order annulus comparison](parity.md#2-a-reference-model-and-its-limits).

## 2. Counting products of elements

The input is [Mitsui's prime number theorem in the form stated by Kai, Theorem 1.2.1](https://arxiv.org/pdf/2209.11816#page=2). In this field the unit group has size six, the class number and regulator are one, and there is one complex place. For prime elements in a unit class, on convex sets intersected with radial intervals of norm comparable to $Y$, partial summation replaces the counting measure by

$$
 \frac{6}{\pi\varphi_K(\mathfrak q)}
 \frac{d\operatorname{area}(z)}{\log N(z)}
$$

with absolute error $O_A(Y(\log Y)^{-A})$ for every fixed $A$, uniformly for $N\mathfrak q\le(\log Y)^{O(1)}$. Intersect with disks and subtract to implement radial intervals. Boundaries cost $O(\sqrt Y+1)$ lattice points by the perimeter bound. Prime elements of inert norm $p^2$ cost $O(\sqrt Y)$ and may be omitted.

Since $b\ge a$, at most $\lfloor1/a\rfloor$ prime factors can occur. Discard norms divisible by $p^2$ with $p\ge(cX)^a$. There are $O(X^{1-a})$ such integers by summing $CX/p^2$. Each has $O_\epsilon(X^\epsilon)$ representations by unique factorization and the divisor bound. Inert primes divide a norm only to even exponent, and ramification at three is irrelevant here. For the rest write $z$ as the product of $j$ prime elements of distinct rational prime norms. In the ordered product sum each element occurs $6^{j-1}j!$ times, since the first $j-1$ units are arbitrary and the last is forced. After dividing by this factor we can allow repeated rational prime norms in the sum, again at a power-saving cost by the same square estimate and bounded $j$.

For each assignment of unit classes with product $u$, replace the prime measures one at a time, requiring every factor norm $n_i>(\prod_l n_l)^b$. With the other variables fixed and their product norm $T$, the allowed domain is a rotated and scaled convex set intersected with a radial interval of norms comparable to $X/T$. Indeed the current factor's own condition imposes a lower bound and each other factor's condition imposes an upper bound. On a nonempty domain $X/T\gg X^a$. Thus the errors sum to $O_H(X L^{-H})$. To check this, the factor $1/T$ in the individual error integrates or sums to at most a power of $L$ over all other variables by summing reciprocals of norms between $(cX)^a$ and $CX$ in dyadic blocks, even with the trivial lattice count. The number of class assignments is $\varphi_K(\mathfrak q)^{j-1}\le L^{O_B(j)}$. Increase the input saving before summing.

After replacement use the product $z$ as last variable, with area Jacobian $\prod_{i<j} n_i^{-1}$. Integrating the other angles gives $\pi^{j-1}\prod_{i<j} dn_i/n_i$. Set $t_i=\log n_i/\log N(z)$ and $t_j=1-\sum_{i<j}t_i$. The logarithm denominators leave precisely one factor $1/\log N(z)$, common to every $j$. The class counts and multiplicities above leave $6/(\pi\varphi_K(\mathfrak q))$ times the sum of

$$
 F_1(b)=1,\qquad
 F_j(b)=\frac{1}{j!}\int_{\substack{t_i>b\ (1\le i\le j)\\
 t_j=1-\sum_{i<j}t_i}}\frac{dt_1\cdots dt_{j-1}}{t_1\cdots t_j}
 \quad(j\ge2).
$$

The sum $F$ is one for $1/2\le b<1$. Below $1/2$, differentiating on the $j$ identical boundary faces and rescaling the remaining simplex by $1-b$ gives

$$
 -F'(b)=\frac{F(b/(1-b))}{b(1-b)} .
$$

This holds between breakpoints, with continuity of $F$ there and at the breakpoints. Hence $G(v)=F(1/v)$ satisfies $G'(v)=G(v-1)/(v-1)$ for $v>2$, with $G(v)=1$ on $1<v\le2$. This identifies $G(v)=v\omega(v)$ by the defining delay equation and proves (1). On $2\le v\le3$ a single integration gives $1+\log(v-1)$. The [classical limit for Buchstab's function](https://arxiv.org/pdf/2306.03347#page=2) gives $F(b)\sim e^{-\gamma_E}/b$ as $b\downarrow0$. The uniform error of (1) is claimed only with $a$ held fixed.

## 3. A nearby reading and the remaining transfer problem

For the [original row](../README.md#definition-and-conjecture) with $X=S^2$ let $E=mZ+r\delta H_0$ be any actual position element of norm comparable to $X$, even one chosen using the entire search. Use a positive integer $M\le L^B$ divisible by $m$, and suppose $\gcd(N(E),2M)=1$. For example include small primes in $M$ subject to the bound on its size. A position passing any fixed initial exponent satisfies this coprimality eventually. Sample $P$ uniformly from $\mathcal R$ in a square centered at zero of side $\sqrt X/L^D$, with fixed $D>B+1$. Put

$$
 E'=E+MP=m\big(Z+(M/m)P\big)+r\delta H_0 .
$$

The change is small relative to the size of the reading element, though large compared with the original search radius. It preserves its residue modulo $M\mathcal R$. Within that translated box the new elements range over one or two classes modulo $2M\mathcal O$, since $M\mathcal R=M\mathbb Z+2M\mathcal O$. Drop any nonunit classes, which cannot pass the initial screen for large $X$. At least the class of $E$ remains. Formula (2) applies to this union with the same ratio, uniformly after the original data have been fixed. One can therefore condition the replacement on all earlier screens through $b$ and predict its next survival probability. In the [flow comparison](flow.md#4-consequences-and-open-inputs), the resulting independent-position schedule $\alpha(b)=F(b)^{-10}$ has the required early normalization and agrees with the late formula.

The original row has no such independent displacement. Replacing all columns by independent draws would destroy the common start. The calculation supplies no estimate of the transfer error back to an unchanged reading conditioned on its neighbors, the other rows or the prime step. In particular, raising (2) to a power is an additional model assumption.

## 4. Keeping the start fixed and freeing only the step

There is a version with the original start, affine form and step region. Fix $Z$ in the original box, $(m,r)$ any designated position, and $B_0\le L^J$ a positive integer. Sample $H_0$ uniformly from $\mathcal R$ in the positive quadrant with $X<N(H_0)\le4X$, subject to membership in any nonempty set of classes modulo $B_0\mathcal R$. This set can encode small-prime tests on every reading and the step. Restrict also to $\gcd(N(mZ+r\delta H_0),6rB_0)=1$ and suppose at least one residue class remains. **The step need not be prime.** For this unchanged reading the conditional probability of passing $d$ given passage through $b$ is again (2).

Indeed the image of a step class is a coset of $r\delta B_0\mathcal R$. Split it into classes modulo $6r\delta B_0\mathcal O$ and retain only the units. This modulus has norm polynomial in $L$ and the coprimality condition is exactly the unit test. The new region is a rotated, dilated and translated quadrant-annulus. Write it as the difference of two convex sets, intersecting both with a common annulus $cX<N(z)\le CX$ that contains the entire difference, since $|mZ|$ is polylogarithmic. Apply (1) to both and subtract. Each class has the same main integral over the image, whose area is comparable to $X$. Summing over at most polynomially many classes preserves arbitrary inverse-log savings. Imposing the original exclusions of accidental norm equalities costs only $O(\sqrt X)$ exceptional steps per fixed start by [polynomial slicing](cycles.md#2-two-prime-endpoints). Returning to prime steps or requiring later tests on other positions would add conditions outside this calculation.
