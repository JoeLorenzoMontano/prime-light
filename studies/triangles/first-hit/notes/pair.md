# Two genuine prime positions in a single screened row

**Analytic draft for review.** At the original radius we can force two genuine primes in the same row, with the step and the other eight readings screened. The step itself **may be composite**. The argument uses the prime-element distribution input of the [bounded factors note](../prior/BOUNDED_FACTORS.md#2-what-the-distribution-theorem-supplies). It gives no lower bound on the original ten-prime event.

## 1. Setup and result

Write $\delta=\sqrt{-3}$, $\mathcal R=\mathbb Z[\delta]$, $\mathcal O=\mathbb Z[(1+\delta)/2]$, $\rho=\pi/(3\sqrt3)$, $c_*=2/(3\rho)$ and $L=\log S^2$. Use the ten positions of the [original experiment](../README.md#definition-and-conjecture), the box of radius $R=\lfloor t L^5\rfloor$ for fixed $t>0$, and

$$
 u=(\log\log L)^{1/100},\qquad
 y=\exp(L/u),\qquad x=\exp(L^{1/3}),\qquad
 z=\frac{\log L}{\sqrt{\log\log L}} .
$$

A label is $w$-rough if its norm has no rational prime divisor at most $w$. Choose $H$ uniformly from $y$-rough steps in the full $\mathcal R$ annulus $S^2<N(H)\le4S^2$. For a start $Z=a+b\delta$, take the ten labels in signed form $\delta H+\sigma Z$ multiplied by the corresponding $|r|$, where $\sigma=m/r$ and the sign change has no effect on the norm. Count every start satisfying all geometric exclusions and both conditions below.

* Both $\delta H+Z$ and $\delta H-Z$ have prime norm, **or** both $\delta H+Z$ and $\delta H-5Z$ do, **or** the reflected alternative with $\sigma=-1,5$ holds.
* Every remaining label is $x$-rough.

Call this count $Y$. Write $D=R^2/(L^2(\log x)^8)\asymp_t L^{16/3}$. Then

$$
 \mathbb E Y\asymp_t D,\qquad
 \mathbb E Y^2\ll_t D^2.
$$

In particular a fixed positive fraction of these steps have at least $c_tD$ such starts, for some $c_t>0$. Sign and conjugation take $Z$ to itself or its reflection in the real axis and preserve the union of the three alternatives. Thus one may restrict to positive step coordinates, giving each **point** equal weight. The axes cost negligible mass even with the worst-case count.

## 2. Short boxes of primes and their local second moment

Use a moving square of side $R$ in the two integral coordinates, with corner $C$ uniformly distributed on the lattice in
$3(S+20R)^2<N(C)\le3(2S-20R)^2$. Let $A,B$ be independent lattice points in that square given $C$. Put $f(A)=(L/c_*)\mathbf1_{N(A)\text{ prime}}$. Thus $\mathbb E f(A)=1+o(1)$ by the prime number theorem in the split progression and lattice counting. Removing or adding a rim of thickness $O(R)$ costs $O(R/S)$ in unweighted probabilities. The density $c_*/L$ follows from four signed representations per eligible prime.

Use modulus $Q=36\prod_{5\le p\le z}p$, over primes. Then $Q=L^{o(1)}$. Let $\mathcal U$ be its unit classes in the order $\mathcal R$, with uniform probability. For $w\ge3$, let $d_w$ be the product of unit fractions at primes through $w$. With $L_w=\rho^{-1}\prod_{p\le w}t_p$ from the [projection estimate](projections.md), $d_w=c_*/L_w$ and $L_w\asymp\log w$. In particular $|\mathcal U|=Q^2d_z$. Put

$$
 F_C(a)=|\mathcal U|\mathbb E[f(A)\mathbf1_{A\equiv a\bmod Q}\mid C].
$$

We need the specific bound

$$
 \mathbb E_C\|F_C\|_2^2 \le 2/0.49+o(1)<5 . \tag{1}
$$

Indeed its left side is $|\mathcal U|\mathbb E[f(A)f(B)\mathbf1_{A\equiv B\bmod Q}]$. Equal points contribute $O(Q^2L^2/R^2)=o(1)$. Given the offsets $A-C,B-C$ with nonzero difference $\Delta\in Q\mathcal R$, translate the annulus back to the full annulus of $A$, absorbing a negligible rim. Conditional on $N(A)$ prime, we claim

$$
 \Pr(N(A+\Delta)\text{ prime})\le(1+o(1))L_z/\log M,
 \qquad M=S^{0.49}.
$$

Sieve $A+\Delta$ by prime ideals above split $p>z$ with $p\nmid N(\Delta)$. At each such ideal forbid one of the $p-1$ unit classes. The centered sieve variable is $(\alpha-I)/(1-\alpha)$, for forbidden indicator $I$ and $\alpha=1/(p-1)$, with mean zero and second moment $1/(p-2)$ on units. Extend by products to squarefree ideals on this support. Sum over ideals of norm at most $M$ and square, as in the [tuple sieve](../prior/RADIUS.md#4-step-counts-for-a-fixed-tuple). Writing $G$ for the sum of their second moments, the square is $G^2$ on survivors and has expectation $G+o(1)$. Indeed the lcm norms are at most $S^{0.98}$, each lcm comes from at most $3^{\omega}$ pairs, and expanding the local products costs bounded absolute coefficient mass per ideal prime. Each resulting partial assignment of forbidden classes has modulus a divisor $\mathfrak d$ of the lcm. At primes missing from $\mathfrak d$ the constant coefficients are $O(1/p)$, so the remaining sum of divisor weights costs at most a fixed power of $L$ by Euler products. The weighted distribution estimate of the bounded factors note applies, with $S$ rescaled by $\sqrt3$. This proves the claimed expectation.

For the sharp constant,
$G\ge (1-o(1))\rho\log M\prod_{p\le z}t_p^{-1}=(1-o(1))\log M/L_z$.
To see this, lower bound each retained weight by the reciprocal ideal norm. All ideals of norm at most $M$ have reciprocal sum $\rho\log M+c_1+O(M^{-1/2})$ by counting six generators in the triangular lattice and partial summation. Exclude primes through $z$ by inclusion-exclusion. The relative main factor is $\prod_{p\le z}t_p^{-1}$, the shift in the logarithm is $O(\log z)$ after factoring out this product by logarithmic differentiation, and all errors are $M^{-1/2}L^{o(1)}$ since $Q=L^{o(1)}$. Removing higher squares of split ideal primes and inert ideal primes above $z$ costs a relative $O(\sum_{n>z}n^{-2})$, by factoring each out and using the same restricted reciprocal sum as an upper bound. Removing primes over $p>z$ dividing $N(\Delta)$ costs relatively

$$
 O\left(\sum_{p>z,\ p\mid N(\Delta)}\frac1p\right)
 \ll\frac{\log L}{z\log z}\ll(\log\log L)^{-1/2}. \tag{2}
$$

The claimed probability follows. The fraction of offset pairs congruent modulo $Q$ is $(1+o(1))/Q^2$. Multiplying by $|\mathcal U|L/c_*$ gives (1).

## 3. Simultaneously satisfying the small-prime restrictions

For $\kappa=1,5$ take
$$
 Z=(A-B)/(1+\kappa),\qquad H=(\kappa A+B)/((1+\kappa)\delta).
$$
Whenever integral, these satisfy the desired size bounds apart from the sign and possible vanishing of $\Re Z$. We impose a kernel $K_\kappa(A,B)$ on unit residues ensuring integrality and that $H$ and all readings are $z$-rough. Each local restriction is divided by its row probability on uniform units, making a doubly stochastic operator with the uniform measure.

* At 2 impose equality modulo 4. This ensures $Z$ has even coordinates, $H$ is integral at 2 with odd norm, and all readings have odd norm.
* At 3 write the coordinates of $A$ as $(a,b)$ with $a$ a unit modulo 9. Parameterize by $(a,s)$ with $s=b/a\bmod9$, and use $(a',s')$ for $B$. For $\kappa=1$ require opposite $a,a'$ modulo 3 and different $s,s'$ modulo 3. For $\kappa=5$ require $a'=4a\bmod9$ and $s'=s\bmod3$ but $s'\ne s\bmod9$. These give $H,Z$ integral at 3, and the first coordinates of $H,Z$ nonzero modulo 3. Indeed for $\kappa=5$, $5a+a'$ is divisible by nine, $(a-a')/6$ is a unit, and $5b+b'$ is divisible by three but not nine. For $\kappa=1$, $a+a'$ is divisible by three and $b+b'$ is a unit.
* At $5\le p\le100$ impose equality of $A,B$, making $Z=0$ and $\delta H=A$ in the residue ring.
* At $100<p\le z$, in each residue field $F$, exclude the ratios $B/A$ making any one of the nine other labels zero. Each exclusion uses one nonzero ratio. The labels are distinct linear forms in $A,B$ with fixed rational slopes (up to invertible multipliers). Differences of signed slopes have numerators with prime factors below 100 for the ten forms, so there are nine distinct excluded ratios. This local averaging operator contracts the mean-zero subspace in $L^2$ by at most $9/(|F|-10)<1/5$, by subtracting the nine translations from the complete sum.

Take $z>100$ throughout. For both choices the kernel values are at most $O(d_z^{-9})$ by the product of the normalizers, since the regular field factors are $(1-9/(|F|-1))^{-1}$.

The $3/5,2/5$ mixture of the two operators has quadratic form at least $-1/5$ on mean-zero functions. Indeed any tensor component nonconstant at a prime above 100 has this norm bound, and the other factors outside 3 are identities or averaging operators common to both choices. At 3, symmetrize the second operator for the quadratic form. On the coarse variables $(a\bmod3,s\bmod3)$, the first operator is the sign flip times the average over the other two slopes, hence has minimum eigenvalue $-1$. The second is the identity. On the orthogonal complement the first vanishes and the symmetrized second is, in each coarse fiber, the tensor of the two averages over the other two lifts. Its minimum eigenvalue is $-1/2$. These bounds give $-1/5$ in both cases. Tensoring with the common identity factors creates additional eigenvalues equal to one and does not lower the bound.

Hence by (1) and Jensen, for weights $w_1=3/5,w_5=2/5$,
$$
 \sum_\kappa w_\kappa\mathbb E[f(A)f(B)K_\kappa(A,B)]
 \ge \tfrac65(\mathbb E f(A))^2-\tfrac15\mathbb E_C\|F_C\|_2^2
 \ge \tfrac65-\tfrac{2}{5\cdot0.49}+o(1)>0. \tag{3}
$$

## 4. Extending the screen by four corners

For each other label multiply its indicator of avoiding prime divisors in $(z,w]$ by $d_z/d_w$, with $w=y$ for the step and $w=x$ for the eight other readings. Denote the product by $V(A,B)$, interpreting all affine maps modulo primes above $z$ even when not integral. We claim
$$
 \mathbb E f(A)f(B)K_\kappa(A,B)(V(A,B)-1)=o(1). \tag{4}
$$

Set $\nu(A)=\mathbf1_{A\text{ is }y\text{-rough}}/d_y$. Then $f\ll u\nu$. Let $A_0,A_1,B_0,B_1$ be independent points given the same $C$ and put $D_{ij}=K_\kappa(A_i,B_j)(V(A_i,B_j)-1)$. Two applications of Cauchy–Schwarz bound the fourth power of the left hand side of (4) by
$$
 O(u^8)(\mathbb E\nu(A))^2\,\mathbb E[\nu(B_0)\nu(B_1)]
 \cdot \mathbb E\left[\nu(A_0)\nu(A_1)\nu(B_0)\nu(B_1)
                 \prod_{i,j=0,1}D_{ij}\right].
$$
First apply it with measure $\nu(A)$ on $(C,A)$, then with measure $\nu(B_0)\nu(B_1)$ on $(C,B_0,B_1)$ after opening the square. The two prefactors involving $\nu$ are bounded. This follows by the same residue comparison below with one or two labels, the equal-offset contribution in the latter being $O(L/R^2)$.

Here are the details for the final expectation. Expand the four differences and fix the four small offsets $A_i-C,B_j-C$. Each large-prime test is a test on $C+\lambda$ up to an invertible multiplier, where the centers $\lambda$ are fixed linear combinations of the offsets. Use the independent uniform residue model for $C$, retaining the tests through $z$ exactly. For each of the sixteen terms the relative error is $O(\exp(-c u\log u))$ for some $c>0$, plus a negative power of $S$ as absolute error. In detail, apply the [block comparison](../prior/BOUNDED_FACTORS.md#3-a-uniform-comparison-for-tuples) on $(z,y]$ with order $\lfloor u/16\rfloor$, omitting a test at a particular prime if that label's cutoff is lower. There are at most 40 forbidden roots per field on unconditioned residues. The norm support is $S^{1/2+o(1)}$, with $S^{o(1)}$ residue terms per ideal. The exact low classes add modulus $Q=L^{o(1)}$. The normalized lattice error is $O(1/S)$ per class by tiling, even before using a gain in the modulus. All normalization costs are powers of $L$. Omitted inert primes above the corresponding square-root cutoff can instead be treated by an unweighted union bound of $O(x^{-1/2}+S^{-1+o(1)})$ times powers of $L$, negligible here (this extra error need not be a fixed power of $S$).

Below and including $z$ the common factor is the product of four $K$ and four unit indicators divided by $d_z^4$. Its average over offsets and $C\bmod Q$ is bounded. Indeed the four vertices are uniform independent modulo $Q$ up to multiplicative $1+o(1)$ from the offset square counts. Given units, in each large field the four edge restrictions each exclude nine ratios. Pair intersections cost $O(|F|^{-2})$ since two different edges on independent uniform vertices have independent ratios. Therefore the local mean after normalizing is $1+O(|F|^{-2})$. The finitely many smaller factors are bounded. A pointwise bound for the low part is $(\log z)^{O(1)}$.

Above $z$, when no centers coincide exactly, every normalized local factor is $1+O(p^{-2})$ except at primes dividing a nonzero cleared center difference norm. At these primes the bound is $1+O(1/p)$, and the total loss is $O((\log\log L)^{-1/2})$ by (2). Thus all sixteen high-prime products equal $1+O((\log\log L)^{-1/2})$ uniformly. Their constant terms cancel. Averaging the common low factor gives $O((\log\log L)^{-1/2})$ in total.

**Repeated centers.** Up to the choice of origin, the formal centers are four affinely independent vertices, and nine distinct interior or exterior points on each of the four lines joining an $A$ vertex to a $B$ vertex, excluding the endpoints. Indeed each other label is proportional to $(1-\lambda)A_i+\lambda B_j$ for some fixed rational $\lambda\ne0,1$. The four formal vertices are the standard basis vectors in the affine hyperplane of coordinate sum one. The low factor is bounded pointwise as above. For exact repeats at high primes retain only the strongest cutoff in each class of identical centers, paying $O(L)$ per discarded vertex or step test and $O(L^{1/3})$ per discarded reading test. Omitting any subset of the four groups of nine tests in the expansion can only reduce this loss. The remaining normalized product is bounded by (2).

If the rational rank of the exact coincidence equations is $r=1,2,3$, the probability over the four independent offsets is $O(R^{-2r})$ by solving for pivot variables in both coordinates. There are only finitely many possible systems. At rank one the formal configuration projects to a plane. If two vertices coalesce, the remaining three are noncollinear. Merging same-side vertices costs one vertex and two doubled lines, at most $1+2(1+8/3)=25/3$ powers of $L$. Merging opposite vertices costs one vertex and one collapsed line. With four distinct projected vertices at most three are collinear. If three are collinear, two adjacent supporting lines coincide. Among their three vertices and 18 other formal points at least 11 images survive, since one of those lines already has 11 distinct images. This loses at most ten points. The remaining sides of the projected triangle meet the doubled line only at endpoints already counted. If no three vertices are collinear, only the two opposite-side crossings can give repetitions. In these four-distinct-vertex cases all four vertices survive, so at most four step tests and six further reading tests need be discarded, costing at most $4+6/3<10$ powers. At ranks two and three, the total exponent even before discards is $4+4(1+8/3)=56/3<20$. In each case the rank cost dominates by a power. This proves (4), since $u^8(\log\log L)^{-1/2}\to0$.

## 5. Returning to individual steps

Equations (3) and (4) bound the weighted pair average with $K_\kappa V$ below by a positive constant. This weight is supported on the desired roughness conditions and bounded by $O(d_y^{-1}d_x^{-8})$. Removing $f$ and the weights therefore leaves pair probability $\gg d_y d_x^8/L^2$. The raw $O(1/R)$ bound for $\Re Z=0$ is too large here. Apply the upper sieve below for these $O(R)$ exceptional starts, excluding $Z=0$ separately. Equal offsets are excluded already by the conditions at 3. Other geometric equalities within a row or with the step for fixed nonzero $Z$ occur for $O(S)$ steps by quadratic slicing, hence are negligible.

A given ordered pair contributes at most $R^2$ possible corners $C$, and for each chosen $\kappa$ the map to $(H,Z)$ is injective. The annular margin ensures $S<|H|\le2S$ and the box ensures $|\Re Z|,|\Im Z/\sqrt3|\le R$. If $\Re Z<0$ replace $Z$ by $-Z$ and reflect the chosen pair. There are $\asymp S^2d_y$ rough steps by the block comparison. Counting the available corner and offset choices now gives the asserted lower bound on $\mathbb E Y$.

For the matching upper bounds use the [tuple sieve](../prior/RADIUS.md#4-step-counts-for-a-fixed-tuple) on unconditioned $H$ with split primes through $D_0=S^{1/10}$ and prescribed cutoffs for each form, treating genuine primes as tested through $D_0$. At regular primes away from the product $\Delta$ of cleared center differences, forbid one root per active label in each split field. The same proof lower bounds the sieve denominator by a constant times the reciprocal local survival product through $D_0^{1/200}$, since at most 21 labels occur. Mertens in the split progression and the omitted exceptional primes then give, for $j=1,2$ starts with distinct centers,
$$
 \Pr(\text{all tests})\ll W(\Delta)d_y(d_x^8/L^2)^j,
 \qquad W(\Delta)=\prod_{p\mid\Delta,\ p\ {\rm regular}}(1+C/p).
$$
Here $W(\Delta)\ll_\varepsilon R^\varepsilon$ pointwise and has bounded average over the starts by [the exceptional product estimate](../prior/RADIUS.md#3-uniform-bounds-on-exceptional-prime-factors). For the excluded $\Re Z=0$ starts the same estimate applies since $Z\ne0$. For ordered pairs sharing a center there are $O(R^2)$ choices since the ratio of starts belongs to a fixed finite set. Bound by the first-row tests alone to get $O_\varepsilon(R^\varepsilon D)$ after conditioning, absorbed by $O(D^2)$. This proves the moment claims.

[Longer cycles](cycles.md#5-a-separate-application-with-two-prime-readings) give a stronger screen and a bounded number of prime factors in a slightly larger box.

**Limit.** The two genuine labels were both in the same annulus after sign changes. For a genuine step and one reading, the normalized input primes instead live near $H$ and $r\delta H$. Estimate (1) alone cannot guarantee that their local masses occupy the same boxes. The argument does not give that genuine-step lower bound.

[Finite checks](../checks/check_pair.py) verify the two local conditions at 3 and the eigenvalues of the symmetrized mixture by exact arithmetic. [Output](../checks/check_pair.txt). They do not verify the analytic estimates.
