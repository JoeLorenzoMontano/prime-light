# Two very late failures on the original triangular grid

**Analytic draft for review.** This estimate concerns the error when a first-order lower bound counts failures at separate positions of the same row. It keeps the genuine prime step and the original search box. It gives a power saving for very small factor gaps. The sign and size of the first-order lower bound remain open.

## 1. Estimate and consequence for the genuine mean

Take $L=\log S^2$, $R=\lfloor tL^5\rfloor$ with $t>0$ fixed, and a uniform eligible prime scale $S^2<h\le 4S^2$. Write $\delta=\sqrt{-3}$, $N(a+b\delta)=a^2+3b^2$, $H=c+d\delta$ with $c,d>0$ and $N(H)=h$. At $Z=a+b\delta$, $0<a\le R$, $|b|\le R$, the ten readings are $N(mZ+r\delta H)$ for $(m,r)=(1,\pm1),(5,\pm1),(5,\pm3),(25,\pm1),(25,\pm3)$. All are between $S^2$ and $144S^2$ eventually.

Keep the original exclusions and any screen that leaves every genuine row and requires each surviving reading to be a prime or a product $pq$ of two primes $p\le q$ with $q-p\le B$, where $1\le B\le S$. Prime squares are allowed. Let $A$ count survivors on a scale and $F$ count all their composite positions. Let $X$ count genuine rows. For any $\eta>0$,

$$
 0\le \mathbb E X-(\mathbb E A-\mathbb E F)
 \ll_{t,\eta} S^{-2+\eta}\big(B^2+B^4/S+B\sqrt S\big).                 \tag{1}
$$

In fact this bounds the expected sum over rows of the number of unordered pairs of failed positions. A row with $j$ composite positions contributes $(j-1)_+$ to the left side and $\binom j2$ to this pair sum. The bound applies unchanged after restricting the sums to any subset of starts, even selected using the full scale data, provided the genuine count is restricted to that same subset. On rows with $N(Z)$ nonsquare the $B\sqrt S$ term can be dropped.

For the ordinary power cutoff $n^{1/2-\epsilon}$ with $\epsilon L$ small enough, each surviving composite has two prime factors and
$$
 q-p\le 2\sqrt n\sinh(\epsilon\log n)\le 100\epsilon LS.
$$
Use $B=\max(1,100\epsilon LS)$ when this is at most $S$. Thus for fixed $B$ the error in the mean is $O_{t,\eta}(S^{-3/2+\eta})$. More generally it is $o(B/(SL))$ for $1\le B\le S^{2/3-\xi}$ and fixed $\xi>0$, by choosing $\eta$ small enough. This is smaller than the scale of the [single positive-gap upper bound](gap.md) throughout that range. The [two-mark estimate](two-marks.md) is more useful for fixed exponent intervals. These statements give no sign for $\mathbb E A-\mathbb E F$ beyond the pointwise lower-bound property. In particular the unknown mass of the late surviving lists remains necessary.

## 2. Two shifted norms

Fix a start and two different positions. The number of choices is a power of $L$, absorbed in $S^\eta$ throughout. Set
$$
 E_i=m_i Z+r_i\delta H,\quad U=2r_2 E_1,\quad V=2r_1 E_2,\quad
 D=V-U=2(r_1m_2-r_2m_1)Z,\quad d_0=N(D)>0.
$$
The signed ratios $m_i/r_i$ are distinct, so $D$ is nonzero and $d_0\ll_t L^{10}$. If $N(E_i)=p_iq_i$, write
$$
 x=|r_2|(p_1+q_1),\quad x+k=|r_1|(p_2+q_2),\quad
 a_1=|r_2|(q_1-p_1),\quad a_2=|r_1|(q_2-p_2).
$$
Then $x,x+k\asymp S$, $0\le a_i\le3B$, $N(U)=x^2-a_1^2$, $N(V)=(x+k)^2-a_2^2$. By the triangle inequality for complex absolute value,
$$
 |k|\le |D|+O(B^2/S).
$$
Indeed $x-|U|=a_1^2/(x+|U|)$ and similarly for $V$.

Use $\langle u,v\rangle=u_1v_1+3u_2v_2$ and $w=u_1D_2-u_2D_1$ in the integral coordinates of $U,D$. Put $s=d_0-k^2$ and $C=a_1^2-a_2^2-s$. Subtraction and the identity $\langle U,D\rangle^2+3w^2=d_0N(U)$ give
$$
 2\langle U,D\rangle=2kx+C,\qquad
 12w^2=4sx^2-4kCx-C^2-4d_0 a_1^2.                              \tag{2}
$$
Given $x,k,a_1,a_2,w$, the projection and determinant determine $U$ uniquely, and $U$ determines $H$. We may count all integral solutions in the indicated ranges, dropping the other eight tests and primality for an upper bound.

## 3. The case $s\ne0$

Completion of the square in (2) gives
$$
 (2sx-kC)^2-12s w^2=d_0(C^2+4s a_1^2).                          \tag{3}
$$
If the right side vanishes, $s$ cannot be positive, since that would require $a_1=C=0$ and then $C=-a_2^2-s<0$. For negative $s$ a zero right side gives at most one solution. Otherwise the number of solutions is $O_{t,\eta}(S^\eta)$ for fixed $a_1,a_2,k$, uniformly in these parameters, by the elementary argument below. There are $O_t(B^2(1+L^5+B^2/S))$ choices for them. This gives the first two terms of (1) after division by the $\asymp S^2/L$ prime scales, using the [prime number theorem in fixed progressions](https://www.math.tau.ac.il/~rudnick/courses/sieves2015/fixed%20progressions.pdf#page=2). If $N(Z)$ is nonsquare, so is $d_0$, completing that case.

Here is the uniform counting argument. All coefficients and variables in (3) are polynomially bounded in $S$. For $u^2-D'v^2=M$ with $D'M\ne0$, absorb square factors of $D'$ in $v$ so $D'$ is squarefree. If $D'=1$ factor the difference of squares and use the divisor bound. Otherwise remove the common divisor of $u,v$. Its square divides $M$, allowing $S^{o(1)}$ choices. For each resulting primitive equation with right side $M_0$, $v$ is a unit modulo $|M_0|$ and $uv^{-1}$ is a root of $D'$ there. There are at most $4\cdot2^{\omega(|M_0|)}$ such roots. At odd primes away from $D'$ there are at most two lifts, at primes dividing squarefree $D'$ there is no lift beyond the first power, and at 2 a unit has at most four square roots. A trivial modulus is a single class.

Two solutions in the same class have quotient $(u+v\sqrt{D'})/(u'+v'\sqrt{D'})$ in $\mathbb Z[\sqrt{D'}]$ of norm one, since the two numerator coefficients after rationalization are multiples of $M_0$. For $D'<0$ there are at most four such units. For $D'>1$ take one sign so the real numbers are positive. Consecutive distinct values in increasing order have ratio greater than one with integer half-trace at least two, so grow at least geometrically. Both the numbers and their reciprocals are polynomially bounded by the coefficient bounds and $|M_0|\ge1$. This gives $O(\log S)$ choices per class. The elementary divisor estimate $\tau(m)\ll_\nu m^\nu$ for all $\nu>0$ absorbs the factors from divisors and roots.

## 4. The case $s=0$

Now $k=\pm\sqrt{d_0}\ne0$ and $C=a_1^2-a_2^2$. If $C=0$, (2) requires $w=a_1=a_2=0$. Then $U$ is parallel to $D$ and hence $\delta H$ is parallel to $Z$. This is impossible. The ratio would be rational, so $N(\delta H)/N(Z)=3h/N(Z)$ would be a rational square, whereas $h>3$ is prime and $0<N(Z)<h$.

For $C\ne0$, (2) fixes $x$ once $w$ is given. With $m=|C|$, it implies
$$
 |w|\ll\sqrt{|k|mS},\qquad 12w^2\equiv -4d_0 a_1^2\pmod m.
$$
The number of allowed residue classes of $w$ modulo $m$ is
$\ll_\eta S^\eta\gcd(a_1,a_2)$, with $\gcd(0,b)=b$. To see this, multiply the congruence by twelve and use that the number of roots of $z^2\equiv n\bmod m$ is $\ll_\nu m^\nu\sqrt{\gcd(m,n)}$ by prime powers. At a prime power $p^e$ dividing $n$ there are $p^{\lfloor e/2\rfloor}$ roots. Otherwise a valuation $2j<e$ allows at most $4p^j$ roots, and an odd valuation allows none. The map $w\mapsto12w$ has at most twelve preimages. Finally $\gcd(m,a_1^2)=\gcd(a_1,a_2)^2$ and $d_0$ is polylogarithmic. Hence the sum over $a_1,a_2$ costs at most
$$
 S^{o(1)}\sum_{0\le i,j\le3B,\ i\ne j}\gcd(i,j)
 \left(1+\frac{\sqrt S}{\sqrt{|i^2-j^2|}}\right)
 \ll S^{o(1)}(B^2+B\sqrt S).
$$
For the unweighted sum group by the gcd and use $\sum_{g\le3B}g(B/g)^2\ll B^2\log(2B)$, including the axes by direct summation. For the other sum take $i>j$, divide both by their gcd $g$, and use $\sum_{v=0}^{u-1}(u^2-v^2)^{-1/2}\le u^{-1/2}\sum_{l=1}^u l^{-1/2}\le2$ for each $u=i/g$. Summing over $g$ costs $O(B\log(2B))$. This proves (1).

## 5. Ordered pairs and shared labels

For the second factorial moment there is a useful extension. First remove every row containing a square reading. This is an exact exclusion of false rows. On each ordered pair of distinct remaining rows count failed **distinct centers** only once, where the center of position $(m,r)$ in row $Z$ is $(m/r)Z$. Sharing a center makes the two readings identical here. Indeed the real coordinate of every surviving start is prime to 3, as otherwise every reading of size $\asymp S^2$ would be divisible by 3. Thus equality of centers forces equal $|r|$, and the common positive real half-plane forces equal signs. To use this observation impose the usual cube-root screen or otherwise discard multiples of 3 before forming the lists.

Write $A'$ for the remaining row count and $F_2$ for the sum, over ordered pairs of distinct survivors, of their numbers of failed distinct centers. Then
$$
 0\le \mathbb E[X(X-1)]-
 \big(\mathbb E[A'(A'-1)]-\mathbb E F_2\big)
 \ll_{t,\eta} S^{-2+\eta}(B^2+B^4/S+B\sqrt S).
$$
Indeed apply (2) to any two different failing centers in the pair, replacing $D$ by $2(r_1m_2 Z_2-r_2m_1 Z_1)$. All choices of rows still cost powers of $L$. The only place where the proof used a common row was $s=C=0$, which would require both gaps to be zero. These were removed. The same reasoning applies to each fixed factorial moment by summing over ordered tuples and grouping equal centers. No assumption about independence of positions or scales enters these bounds.

## 6. Formal scope

[GapConic.lean](../../lean/GapConic.lean) checks the integer Gram identity, the projection, and the conic identities (2) and (3) from two norm equations, including $s=0$. [Lean output](../survival/conic.txt) records the dependencies. Factorization, prime-step exclusions, root counts, divisor estimates and the limiting bound (1) are pencil-and-paper arguments above.
