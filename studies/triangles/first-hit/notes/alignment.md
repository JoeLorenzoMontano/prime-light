# How often can exact signed counts imitate primes?

**Analytic proof draft.** The exact coordinate test becomes a substitute for prime labels outside a small exceptional set if the input coordinates are coprime. The coprimality requirement matters. The conclusion gives no estimate for how often all the tests hold.

## Statement

Put $\delta=\sqrt{-3}$. For $z=x+y\delta$ in $\mathbb Z[\delta]$ write $N(z)=x^2+3y^2$, and call $z$ primitive when $\gcd(x,y)=1$. For $N(z)\equiv1\pmod6$, choose its sign so that $x\equiv1\pmod3$. Write $T(n)$ for the signed triangular count in the [trace study](../../trace/README.md). Among primitive points of composite norm $n\equiv1\pmod6$ at most $X$, the number satisfying

$$
 T(n)=2x
$$

is $O(X^{2/3}\log(2X))$. Both signs of $y$ are counted.

Without the coprimality restriction the conclusion fails. For any prime $p\equiv1\pmod6$, let $\pi=u+v\delta$ be a canonical representation. The point $-5\pi$ is canonical of norm $25p$. Since $T(25)=-5$ and $T(p)=2u$, its signed count is $-10u$, exactly twice the first coordinate. This family alone has order $X/\log X$ by the prime number theorem in progressions. In contrast every point of prime norm is primitive.

## Proof

Use multiplicativity on coprime inputs and the prime-power recurrence from the [canonical representation formula](../coordination/proof.md#2-why-the-parity-isolates-prime-powers). For the required factorization, work in the Eisenstein integers $\mathcal O=\mathbb Z[(1+\delta)/2]$. At an odd rational prime $p$, divisibility by $p$ in $\mathcal O$ forces both integral coordinates to be divisible by $p$. This follows by multiplying the basis coordinates by two. Inert primes therefore cannot divide the norm of a primitive point. A split prime can occur on only one side of its conjugate pair. Unique factorization consequently writes the canonical point as a product of blocks $\pi_p^{e_p}$, one for each distinct rational prime, with $N(\pi_p)=p$ and first coordinate $1\bmod3$. The product is canonical, and the only unit taking a canonical point to another canonical point of odd norm is one. Indeed a non-integral unit times a point whose coordinates have opposite parity has half-integral coordinates, and the sign is fixed modulo three. Every subproduct is itself primitive. The norms of products of disjoint blocks are coprime.

There are $O(Y)$ lattice points of norm at most $Y$ for $Y\ge1$ by enclosing the ellipse in a box. Discard norms $n\le X^{1/3}$ at this cost.

### The case of two moderately sized factors

When no block has norm greater than $X^{2/3}$, choose a block of norm in $[X^{1/3},X^{2/3}]$ if available. Otherwise multiply blocks until the norm first reaches $X^{1/3}$. Write $z=\alpha\beta$ for the resulting product and its complement. Then $X^{1/3}\le N(\alpha)\le X^{2/3}$ and $N(\beta)\le X^{2/3}$, allowing the complement to be 1.

For a primitive canonical factor $w=a+b\delta$ with $T(N(w))\ne0$, define the real point $P(w)=(a,b)/T(N(w))$. This map is injective because equal images force the same slope, primitive vectors of the same slope agree up to sign, and the sign is fixed. Zero denominators cannot contribute to a match since $x\ne0$ and $T(n)=T(N(\alpha))T(N(\beta))$.

The equality is the point-line incidence

$$
 2 P_1(\alpha)P_1(\beta)-6 P_2(\alpha)P_2(\beta)=1.
$$

Each $\beta$ gives a distinct line, since its constant term is fixed and nonzero. Group $\alpha$ by $M\le N(\alpha)<2M$ with $M$ dyadic. There are $O(M)$ points and $O(\min(X^{2/3},X/M))$ lines. Enlarge to all such primitive canonical factors, dropping coprimality between factors as a restriction on which incidences to count. The [Szemerédi–Trotter theorem](https://www.math.wustl.edu/~feres/MathClubTalks/sztrotter.pdf#page=2) bounds the number of incidences between $P$ distinct real points and $Q$ distinct real lines by $O((PQ)^{2/3}+P+Q)$, hence $O(X^{2/3})$ here. Each pair determines its product. Summing over $O(\log(2X))$ bins proves the desired bound in this case.

### One large block

Write $z=\beta(u+v\delta)^e$ where $p=u^2+3v^2$ is prime and $p^e>X^{2/3}$. There are $O(X^{1/3})$ choices of $\beta=a+b\delta$, since $N(\beta)\le X^{1/3}$. Define homogeneous polynomials $F_0=1$, $F_1=2u$, and

$$
 F_j=2uF_{j-1}-(u^2+3v^2)F_{j-2}.
$$

Thus $F_e=T(p^e)$ for canonical prime representations. Each polynomial is even in $v$, and $F_e(u,0)=(e+1)u^e$ by induction. The required homogeneous equation is

$$
 2\Re\big(\beta(u+v\delta)^e\big)-T(N(\beta))F_e(u,v)=0.
$$

If $b\ne0$, the coefficient of $u^{e-1}v$ is $-6eb\ne0$. If $b=0$, primitivity and sign force $\beta=1$. Then $e\ge2$ because $n$ is composite, and the coefficient of $u^e$ is $2-(e+1)\ne0$. Thus the polynomial is nonzero. As $u\ne0$, it has at most $e$ slopes $v/u$. Each gives at most one primitive canonical pair. For $e=1$, [Lean checks the direction and uniqueness argument](../../lean/AngleLock.lean) directly, including the exclusion of a nonunit real cofactor for a primitive product. Summing over $1\le e\le\log_2 X$ costs $O(X^{1/3}\log^2(2X))$. This proves the statement.

## Transfer to the original experiment

Fix depth $q$ and write $L=\log(S^2)$. Keep distinct readings greater than seven, different from $h$, and require $n\equiv1\pmod6$ at every position. In place of primality require primitivity and the exact equality with the predicted signed count. For every start $(a,b)$ in a radius $R\le S$ and fixed position $(m,r)$, the mapping

$$
 (c,d)\mapsto (ma-3rd,mb+rc)
$$

is injective since $r\ne0$. The norms are at most $C_q S^2$. Canonicalizing the sign costs at most two. There are $\asymp S^2/\log S$ eligible prime scales, so a union bound over positions and $O(R^2)$ starts shows that, for $1\le R\le S$, the probability of any false match at any one position is

$$
 O_q(R^2 S^{-2/3}\log^2(2S)).
$$

Prime positions always pass. Therefore with probability tending to one all the labels on this entire box agree simultaneously whenever $R\le S^{1/3-\epsilon}$ for fixed $\epsilon>0$. For $R\ll L^{k/2}$ the error is smaller than every fixed negative power of $L$. The same is true for the error on any fixed factorial moment of the number of hits, multiplying the probability by $O_j(R^{2j})$. This also controls first-hit events uniformly over every radius up to the cap. The transfer says nothing about the distribution of the signed test itself.

If the original early cutoff $y$ is retained, one may even drop primitivity at the cost of $O_q(R^2\log(2S)/y)$ extra probability for $y\ge2$. A point surviving the screen with a common prime divisor of both coordinates must have that divisor $p>y$, and its norm is divisible by $p^2$. For each such $p\ll_q S$ there are $O_q(S^2/p^2)$ points of nonzero norm at most $C_qS^2$. Sum and use the same injective mapping. This suffices for the early cutoff growing faster than any fixed power of $L$ in the rank experiment.
