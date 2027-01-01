# A local criterion that becomes sufficient on longer edges

This is a proof argument using [Wataru Kai, *Linear patterns of prime elements in number fields*, v5, Theorem 12.1 and Remarks 12.2–12.4, pp. 54–55](https://arxiv.org/pdf/2306.16983v5#page=54). We use the result as stated in that preprint. The deduction below has not had external peer review.

## What varies

Write $\delta=\sqrt{-3}$, $R=\mathbb Z[\delta]$ and $N(A+B\delta)=A^2+3B^2$. Start with the pair $Z-\delta H,Z+\delta H$, with $Z,H\in R$. Their difference $W=2\delta H$ has squared length $12N(H)$. Within a run, the same step is used in every row. Stretch the two endpoints by $m$, insert the $m-1$ interior points separated by $W$, and choose any neighboring interiors as the next pair. Only the original parents and the new interiors must be prime. Products like 555 refer to three successive stretches by five.

* $H=1$ gives a shortest vertical step of squared length 12. This orientation alone is sufficient for our constructions.
* A variable $H$ lets the step rotate and grow. We can require **$N(H)$ itself to be prime**, so the step is still primitive in the difference lattice of the original grid. Indeed differences with first coordinate divisible by 3 and coordinate sum even have norm divisible by 12. If $W$ were a multiple $j\ge2$ of a shorter collinear lattice difference, $j^2$ would divide the prime $N(H)$. A lattice intersected with a line through a nonzero lattice vector is cyclic, so this excludes skipped points. The containing grid coset may change from row to row when the first coordinate changes sign modulo 3.

## Criterion

Fix any finite route of fives and sevens and all choices of neighboring pairs. We can also prescribe a finite collection of routes on the same starting pair. Record each requested point as

$$
L_i=M_i Z+k_i\delta H.
$$

Initially $(M,k)=(1,\pm1)$. A pair with midpoint $MZ+b\delta H$ gives interiors $(mM,mb+2i-m)$ for $1\le i<m$. Selecting interiors $i,i+1$ gives new midpoint offset $mb+2i+1-m$. The offsets of the points are odd, and each $M$ is a product of 5s and 7s. Merge duplicate forms. Require the fractions $k_i/M_i$ to be distinct. This is automatic for a single route since each step inserts fractions strictly inside a subinterval between adjacent earlier fractions. If two different forms have equal fractions, their values are proportional with a fixed rational ratio, precluding simultaneous arbitrarily large distinct prime norms.

The following are equivalent.

1. For every rational prime $p$ there is some $Z$ modulo $pR$ such that **at $H=1$** none of $N(L_i)$ vanishes modulo $p$. The witness $Z$ can depend on $p$.
2. For any fixed positive modulus $L$ there are infinitely many configurations with $H\equiv1\bmod LR$ for which **all** requested norms and $N(H)$ are distinct primes, simultaneously as large as desired.

The implication from 2 to 1 takes $L=p$. Even without that choice, when $p\nmid N(H)$ we can divide by $H$ modulo $pR$ using its conjugate, reducing to the same fixed-step test. Thus a local obstruction affects every large prime-norm step. Conversely the construction below can approach the short-edge geometry in *relative* length, with $|W|/|Z|\ll_B(\log |Z|)^{-B}$ for any fixed $B>0$. It gives no absolute bound on step length.

## Why the theorem applies

Let $\mathcal O=\mathbb Z[(1+\delta)/2]$. The index of $R$ in $\mathcal O$ is two. For the primes dividing $L$, combine witnesses in 1 by CRT into one $Z_0$. Put $Z=Z_0+Lx$ and $H=1+Ly$ where $x,y\in R$ have four free integer coordinates in total. Use the affine maps $L_i$ and $H$ from $\mathbb Z^4$ to $\mathcal O$ with its integral basis. They have fixed coefficients.

**Rank.** The kernel of the linear part of map $j$ contains $(x,y)=(-k_j\delta v,M_jv)$ for all $v\in R$. Map $i$ on this kernel contains $L\delta(k_iM_j-M_i k_j)R$, of finite index in $\mathcal O$. The map $H$ on the same kernel contains $LM_jR$. On the kernel of the linear part of $H$ use $(v,0)$ to get $LM_iR$. This checks the stronger finite-cokernel condition for every ordered pair of maps. Fixing $H$ or varying it along a single real axis would fail this particular rank test.

**Local factors.** At each $p\mid L$ use the fixed residues. Elsewhere take $y=0$ and choose $x$ to realize any witness from 1. This gives a simultaneous nonzero norm for every map, including $H$, modulo each $p$. Remark 12.3 makes the product of local factors positive.

**From the weighted formula to actual primes.** Choose convex coordinate boxes with $|Z|\asymp T$ and $|H|\asymp T/(\log T)^B$, with all four variable coordinates in $[-T,T]$. For example take both coordinates of $x$ in $[T/4,T/2]$ and those of $y$ in $[T/(4(\log T)^B),T/(2(\log T)^B)]$. One can narrow to fixed angular sectors by taking smaller boxes, including sectors with positive inner product of $Z$ and $\delta H$ to order both parents and all rows. The volume is comparable to $T^4/(\log T)^{2B}$. Apply Theorem 12.1 with error exponent greater than $\max(1,2B)$. For $s$ maps the sum of products of number-field von Mangoldt weights has a positive main term of this order.

Each image is $O(T)$ in complex absolute value. Each possible image has $O(T^2)$ preimages in the box by rank two. A prime ideal power contributing a norm other than a rational prime has norm $p^e\ll T^2$ with $e\ge2$, including the inert case. There are $O(T\log T)$ such image values since each prime has at most two ideals above it and there are six units. Removing these tuples costs $O(T^3(\log T)^{s+1})$ in weighted mass. Equalities of two norms are nonzero quadratic equations by the distinct fractions and positive $M_i$, or by the absence of $Z$ in $H$. Each removes $O(T^3)$ tuples by the polynomial root bound. No map produces a small norm in these boxes for sufficiently large $T$.

The remaining positive mass, divided by $O((\log T)^s)$ per tuple, gives $\gg T^4/(\log T)^{2B+s}$ configurations. This proves 2, including the relative length assertion.

## Two consequences

**Every fixed centered depth works on a common longer edge.** Prescribe *all* paths through a fixed depth consisting of sevens followed by fives, allowing either count to be zero and always keeping the middle pair. For $M=7^a5^b$ the new offsets are $\pm1,\pm3$ and also $\pm5$ when $b=0$. The parents use $\pm1$. All fractions are reduced. At $p=2$ or $p\ge7$ take $Z=0$ and $H=1$. At 3 and 5 take $Z=1,H=1$. At 5 the norm is anisotropic and $5\mid M$ implies $5\nmid k$. Thus condition 1 holds. In particular the four-five, 18-position pattern occurs infinitely often under the longer-edge rule. The explicit [verified example](README.md) is independent of Kai's theorem. This result concerns each **finite** depth with the start allowed to change.

**Counting possible routes.** For pure sevens, condition 1 agrees with the [route test](ROUTES.md). At 2, 3, 5 choose as above. At 7 the interiors have offsets nonzero modulo 7 and $Z=0$ works. For larger split primes each of the two coordinates of $Z$ can be chosen independently to miss all forbidden residues. At larger inert primes the offsets exclude points on a single line in the two-dimensional residue field. Thus the route counts there are also counts of patterns admitting infinitely many prime-norm step realizations, subject to the cited theorem. For globally shortest steps they remain necessary local tests, with possible small equalities handled separately.

The same local witnesses extend the [almost-prime result](LOWER.md) to any locally admissible fixed route. At the finitely many primes in its auxiliary modulus choose these witnesses in place of the centered ones, retaining $Z=0\bmod4\mathcal O$ at 2. Outside that modulus the determinant, local proportion and square-divisor arguments only use distinct fractions and nonzero leading coefficients. These two results trade different conditions. The almost-prime argument retains the shortest step, while the theorem here retains primality of every position.
