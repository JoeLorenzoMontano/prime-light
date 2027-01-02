# An exact joint test and a one-bit reduction of the first-hit problem

**Mathematical proof draft for review.** A signed coefficient and the parity of a second grid count recognize the prime positions exactly. Even the parity alone recovers all labels in the conjectured box on a fraction of prime scales tending to one. The distribution of those parities across related positions remains unknown. The argument uses classical representation theory and makes no novelty claim.

## 1. Two counts from the same grid

Write $\delta=\sqrt{-3}$, $N(x+y\delta)=x^2+3y^2$ and take $n>1$, $n\equiv1\bmod6$. For any point $x+y\delta$ of norm $n$, change its overall sign so the first coordinate is $A\equiv1\bmod3$. This is always possible since $x^2\equiv1\bmod3$. Write $\mathcal C(n)$ for **all** representations with this sign, including both signs of the second coordinate, counting an axial point once.

* $T(n)$ is the [signed count of triangular-wave quartets](../tones/spacing.md). Its value is $\sum_{w\in\mathcal C(n)}\Re w$.
* $B(n)$ is the parity of the number of **positive** pairs $(i,j)$ with $\gcd(i,j)=1$ and $i^2+3j^2=n$. Equivalently, use the coefficient of $q^n$ in $\sum_{i,j>0,\ \gcd(i,j)=1}q^{i^2+3j^2}$ modulo two. Set $B(n)=0$ outside $n>1,\ n\equiv1\bmod6$.

For every point under consideration,

$$
 \boxed{\quad n\text{ is prime}\quad\Longleftrightarrow\quad
 B(n)=1\quad\text{and}\quad T(n)=2A .\quad} \tag{1}
$$

There is no prior divisor cutoff and no coprimality assumption on the **given** point. The second count includes a coprimality requirement internally. The two coefficients require whole sums. No claim of faster computation follows.

### Why the triangular coefficient is the coordinate sum

By the [four-dimensional reflection](../../PHASE.md#a-four-dimensional-reflection-gives-the-counts), $T(n)$ is the coefficient of $q^{(n-1)/6}$ in $\prod_{j\ge1}(1-q^j)^4$. Euler's pentagonal series times Jacobi's cubic series gives one term
$(-1)^{(u-1)/6+(v-1)/2}v$ for each $u^2+3v^2=4n$ with $u\equiv1\bmod6$ and $v$ positive odd. Switching $v$ to $-v$ leaves the term unchanged. Choose the unique sign with $v\equiv u\bmod4$. Then

$$
 A=(u+3v)/4,\qquad D=(v-u)/4
$$

give an element of $\mathcal C(n)$. Conversely $u=A-3D,\ v=A+D$ recovers that choice, since $A,D$ have opposite parity. The sign exponent is $2(A-1)/3$, even. The resulting sum of $A+D$ is the sum of $A$ by conjugation. This works for composites and for squares, including $T(1)=1$.

## 2. Why the parity isolates prime powers

Use unique factorization in $\mathbb Z[(1+\delta)/2]$. Its triangular lattice is norm Euclidean by nearest-point rounding. For primes above three, reduction of $X^2-X+1$ modulo $p$ shows that $p$ splits into conjugate factors for $p\equiv1\bmod6$ and is inert for $p\equiv5\bmod6$ (roots have order six). The following details account for signs and the index-two subring. See also [Hirschhorn, equation (1)](https://www.mat.univie.ac.at/~slc/wpapers/s42hirsch.pdf#page=1) for the classical unrestricted count.

An element of odd norm is nonzero modulo 2 in the field of four elements. Among its six associates exactly two reduce to one, because the six units map two-to-one onto the three nonzero residues. These are the two opposite associates with integral coordinates in the basis $1,\delta$. Of the two, exactly one has first coordinate $1\bmod3$ for norms prime to three. Products of these canonical choices remain canonical. Division by an odd rational prime in the maximal order, when possible, forces both integral coordinates to be multiples of that prime.

An inert prime in a represented norm forces such common divisibility. A split prime with exponent $e$ in the norm gives $e+1$ allocations of its factors between the two conjugates. Primitivity allows only two, putting all $e$ factors on one side or the other. Hence the number of positive primitive representations is zero in the inert case, and otherwise

$$
 2^{\omega(n)-1},
$$

where $\omega(n)$ counts distinct rational prime divisors. Indeed there are $2^{\omega(n)}$ canonical primitive points, and conjugation pairs them. There are no primitive points on the axes for $n>1$ in this class. Choosing positive coordinates removes this last pair of signs. Thus $B(n)=1$ exactly when $n=p^e$ for a prime $p\equiv1\bmod6$ and $e\ge1$.

The canonical choices also show that $T(mn)=T(m)T(n)$ on coprime represented inputs in this class. Every canonical point of norm $mn$ is a unique product by separating the prime allocations, and each sum of canonical points is real.

## 3. Why the signed count removes higher powers

Let $\pi=a+b\delta$ be a canonical point above a split prime $p$. For $e\ge0$ put $T_e=T(p^e)$. The full canonical list gives

$$
 T_e=\sum_{j=0}^e \pi^j\bar\pi^{e-j},\qquad
 T_0=1,\quad T_1=2a,\quad T_{e+2}=2a T_{e+1}-pT_e .
$$

Consequently $T_e\equiv(2a)^e\bmod p$ is nonzero since $0<|a|\le\sqrt p<p$ and $p$ is odd. At $e=1$ the two canonical points give $T_1=2A$. If $e\ge2$, there are two cases.

* For an imprimitive point, $p$ divides $A$, so $2A$ cannot equal $T_e$.
* For a primitive point the two endpoint terms contribute $2A$. All the interior terms sum to $pT_{e-2}$, which is nonzero. Again $T_e\ne2A$.

This proves (1). For example $49=1^2+3\cdot4^2$ has one positive primitive representation. The axis point $(7,0)$ adds seven to the signed sum, giving $T(49)=9$ instead of two. Conversely $1120411$ has four positive primitive representations. At $(368,573)$ the signed count agrees with twice the canonical first coordinate, $2(-368)=-736$, but the parity is even. [Reproduced examples](verify.txt).

## 4. Parity alone gives the same limiting first radius

Use the [original experiment](../README.md#definition-and-conjecture) at any fixed depth $q$ with $k=4q+2$, $L=\log S^2$ and a prime step $h=c^2+3d^2$ uniform in $(S^2,4S^2]$, $h\equiv1\bmod6$. At a position $(m,r)$ of a start $(a,b)$ the point is

$$
 E=(ma-3rd)+(mb+rc)\delta.
$$

Keep the original exclusions on size, distinctness and equality with $h$. Use $B(N(E))$ in place of each primality indicator. A prime above seven represented on this grid always has residue one modulo six. A disagreement therefore requires $N(E)=p^e$ with $e\ge2$ and $p$ split.

There are $O_q(S/\log S)$ such **points**, counting all signs, up to norm $C_q S^2$ for fixed $C_q$. For $e=2$ there are at most three canonical points per prime, and $\pi(\sqrt{C_q}S)\ll_q S/\log S$. For $3\le e\ll_q\log S$, summing $O(e+1)$ representations over at most $O_q(S^{2/3})$ bases per exponent costs $O_q(S^{2/3}\log^2 S)$, absorbed by the first bound.

For any fixed start and position with $r\ne0$, the displayed map from $(c,d)$ to $E$ is injective. The triangle inequality bounds all norms for $R\le S$ by $C_qS^2$. There are $\asymp S^2/\log S$ eligible prime scales by the [prime number theorem in fixed progressions](https://www.math.purdue.edu/~sahay5/mth598.pdf#page=9). Summing over $O_q(R^2)$ sites for $1\le R\le S$ proves

$$
 \Pr_h(\text{any disagreement anywhere through radius }R)
 \ll_q R^2/S. \tag{2}
$$

No independence assumption is needed. Thus all first-hit events through any $R=o(\sqrt S)$ agree simultaneously with probability tending to one. At $R\le tL^{k/2}$ the error is $O_{q,t}(L^k/S)$. Every fixed ordered factorial moment of the count transfers too, with absolute error $O_{q,t,j}(L^{k(j+1)}/S)$ from the maximum possible count. These are asymptotic bounds, without a numerical constant for the finite trials.

## 5. A target involving only the grid

Allow **all** positive integer $(c,d)$ with $S^2<c^2+3d^2\le4S^2$. Weight a step by $B(h)$, including every positive representation. The extra steps above higher powers number $O(S/\log S)$ by the same count. Prime steps each occur once. Let $J_Z(H)$ be the product of the $k$ parity bits at start $Z$, set to zero on any of the original geometric exclusions. With $\mathcal B_R$ the original start box, set

$$
 V_S(t)=
 \frac{\displaystyle\sum_H B(h)
 \prod_{Z\in\mathcal B_{\lfloor tL^{k/2}\rfloor}}(1-J_Z(H))}
 {\displaystyle\sum_H B(h)} .
$$

This is a finite expression using grid counts, with no prime labels. Its distance from the original empty-box probability at this common radius is $O_{q,t}((1+L^k)/S)$ by (2) and the extra steps. Therefore the general law is equivalent to

$$
 V_S(t)\longrightarrow e^{-2C_k t^2}\qquad(t\ge0).
$$

The common radius can replace $t(\log h)^{k/2}$ in either direction by squeezing between fixed parameters $t\pm\varepsilon$, using $\log h=L+O(1)$ and continuity. At zero the box is empty.

**What is still needed.** Equation (2) controls mistakes when replacing prime labels. It gives no estimate for $V_S(t)$ itself. Even the first proposed moment, a weighted average of $\sum_Z J_Z(H)$ tending to $2C_k t^2$, requires correlations of $k+1$ parity bits. An estimate of that mean would still leave the joint occurrences at different starts to be controlled.
