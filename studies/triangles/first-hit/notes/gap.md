# A bound for arbitrarily small positive gaps between two prime factors

**Proof draft for review.** At the end of the divisor test, a false start can have a reading with two nearly equal prime factors. We bound the contribution of positive gaps uniformly, even for a fixed gap bound. A square has gap zero and has to be treated separately. This analysis gives an upper bound on the error, with no positive lower bound for genuine hits.

## 1. Result

Use [the ten positions](../README.md#definition-and-conjecture), $\delta=\sqrt{-3}$, $N(x+y\delta)=x^2+3y^2$, $L=2\log S$ and $R=\lfloor tL^5\rfloor$ for $0<t\le T$. Average over uniform prime scales $h=N(H)\equiv1\bmod6$ in $(S^2,4S^2]$ with the positive representative $H$. For a start $Z$ each reading is $n=N(mZ+r\delta H)$. Use the usual distinctness, size and step exclusion tests. Let $X_\beta$ count starts passing these tests with every reading free of prime divisors at most $n^\beta$. Write $Y_\beta$ for the same count with **all square readings excluded**. Thus $Y_{1/2}=X_{1/2}$ counts genuine starts.

For a fixed positive integer $j$, let $F_j(B)$ count ordered tuples of $j$ distinct starts passing the $1/3$ test, with at least one reading $pq$ for primes $p<q$ satisfying $q-p\le B$. Uniformly for $0\le B\le C S$ at fixed $C$,

$$
 \boxed{\mathbb E F_j(B)\ll_{j,T,C} t^2\frac{B}{S L}.} \tag{1}
$$

Consequently for **every** $0\le\epsilon\le1/6$, including widths depending on $S$, writing $(Y)_j$ for falling factorials,

$$
 0\le\mathbb E\big[(Y_{1/2-\epsilon})_j-(X_{1/2})_j\big]
 \ll_{j,T} t^2\epsilon. \tag{2}
$$

Indeed, for $\epsilon\le1/L$ every lost tuple has some nonsquare semiprime reading $n=pq$ with $p<q$ since three allowed factors would have product exceeding $n$. From $S^2<n<144S^2$ and $p>n^{1/2-\epsilon}$ we get $q-p<2\sqrt n\sinh(\epsilon\log n)\ll\epsilon LS$. Apply (1). For $\epsilon\ge1/L$ use the [existing endpoint estimate](endpoint.md#1-statement) for $X$.

For the original $X_{1/2-\epsilon}$ the right side of (2) may be replaced by $O_{j,T}(t^2(\epsilon+L^{10j}/S))$. A square surviving at $1/3$ must be $p^2$ for a prime $p\le12S$. Each such square has $O(1)$ representations by $N$, by the factorization below. For fixed tuple and marked position each representation determines at most one step. The number of eligible steps is $\asymp S^2/L$ by the prime number theorem in fixed progressions, so the cost of squares is $\ll_j R^{2j}(S/L)/(S^2/L)$. The square exclusion matters because for each fixed $S$ a prime square passes every power cutoff strictly below one half.

The bound for $j=1$ controls the probability of any disagreement across all subboxes. For instance, among nonsquare survivors at $1/3$ with at least one composite, let $u$ be the maximum of $\log(q/p)/(2\log(pq))$ over their semiprime readings. For each $0<\theta<1$ and $0<v\le1/6$,

$$
 \mathbb E\sum_{0<u<v}u^{-\theta}\ll_{\theta,T} t^2v^{1-\theta}.
$$

Split $u$ into dyadic intervals below $v$ and apply (2) at their upper endpoints. This estimate is uniform even for extremely small $v$.

## 2. Reduction to a difference of norms

Assume $R\ge1$. Fix the ordered tuple and mark any of its $10j$ readings. Let $D=(m/r)Z$ range over the $M$ distinct centers, and adjoin zero for the step. Write $D_*$ and $r_*$ for the marked center and coefficient. Clear fixed denominators and write $\Delta$ for the product of norms of all pairwise differences between distinct centers including zero. In the variable $P=m_* Z_*+r_*\delta H$ the marked target is zero and the other $M$ targets are

$$
 z_D=r_*(D_*-D),\qquad D\ne D_*.
$$

In fact $mZ+r\delta H=(r/r_*)(P-z_D)$, and the step is $(P-z_0)/(r_*\delta)$. At split primes $\ell$ away from fixed small exceptions and $\Delta$, these targets and zero are distinct in each of the two field coordinates. All must be avoided through the small sieve cutoff below, since every reading passes the $1/3$ test and the step has prime norm.

Fix an integer $1\le k\le B$ and take $N(P)=pq$, $q-p=k$. Then $p,q\asymp_C S$. Both primes split, since an inert prime dividing a norm divides it to even order. We may write

$$
 P=UV,\qquad N(U)=p,\quad N(V)=q,\quad U,V\in\mathbb Z[\delta].
$$

To see this, use the Euclidean ring $\mathcal O=\mathbb Z[(1+\delta)/2]$ as in [the representation argument](transition.md#passing-from-divisors-to-representations). Unique factorization first gives the decomposition in $\mathcal O$. Modulo $2\mathcal O$ we have $\mathbb F_4$, $P$ reduces to 1 and the six units cover its three nonzero classes. Multiply $U,V$ by inverse units to make both reduce to 1. This places them in $\mathbb Z[\delta]$. The same factorization bounds the representations of a prime square by $6\cdot3$.

Put $X=\sqrt S$. Write $U=x+y\delta$, $V=x'+y'\delta$ and

$$
 a=x'-x,\quad b=x'+x,\quad c=y'-y,\quad d=y'+y.
$$

All coordinates are $O_C(X)$. If $|a|<|c|$, replace $U,V$ by $\delta U,\delta V$ and recompute the coordinates. The new differences are $-3c,a$. Thus in either of two cases $a\ne0$ and $|c|\le|a|$. In the rotated case multiply the targets by $-3$ since the product becomes $-3P$. Write $K=k$ or $3k$ respectively. The equation is

$$
 ab+3cd=K.
$$

Take $g=\gcd(a,3c)>0$, $A=a/g$ (signed), $C_1=3c/g$ and $J=K/g$. Then $g\mid K$. For fixed $g,A$ the two variables to count are $C_1,d$, with

$$
 |C_1|\le3|A|,\qquad |d|\le C_0 X,\qquad
 (C_1,A)=1,\qquad C_1d\equiv J\bmod |A|.
 \tag{3}
$$

The constant $C_0$ depends only on the original gap range $C$. We may drop bounds on $b$ and integrality restrictions on $c$ and the half-sums for an upper bound. Recover $c=g C_1/3$ and $b=(J-C_1 d)/A$ for use modulo the sieving primes. Each original pair determines one such record, and the record with its case determines the pair and hence the step uniquely.

## 3. Counting the congruence in small residue classes

Here is an elementary estimate sufficient for (3). Put $m=|A|$, with $1\le m\le C_0 X$, increasing $C_0$ as necessary. For $(W,m)=1$ and any one residue pair $C_1,d$ modulo $W$, the number in (3) is

$$
 \frac{V_m}{W^2}+
 O_{\eta,C}\left((1+X/m)m^{3/4+\eta}(J,m)^{1/4}\right),
 \qquad V_m=\frac{(6m+1)(2\lfloor C_0X\rfloor+1)\varphi(m)}{m^2}
 \ll_C X. \tag{4}
$$

We include a proof to avoid requiring a sharp exponential sum theorem. Write $e_m(x)=\exp(2\pi i x/m)$ and

$$
 K_m(h,l)=\sum_{u\bmod m}^{*}e_m(hu+l u^{-1}).
$$

A fourth moment gives $|K_m(h,l)|\ll_\eta m^{3/4+\eta}(h,l,m)^{1/4}$. Indeed orthogonality makes $\sum_{h,l\bmod m}|K_m(h,l)|^4$ equal to $m^2$ times the number of unit quadruples with equal pair sums and equal sums of inverses. For a common sum $s$, write the two pairs as $(x,s-x)$ and $(z,s-z)$. With $b_0=(s,m)$, equality of the inverse sums implies

$$
 (x-z)(s-x-z)\equiv0\bmod m/b_0.
$$

For some $e\mid m/b_0$ the first factor is divisible by $e$ and the second by $m/(b_0e)$. There are at most $2mb_0$ pairs modulo $m$ per choice, since $(x,z)\mapsto(x-z,x+z)$ has kernel of size at most two. Using $\sum_{s\bmod m}(s,m)\le m\tau(m)$, the moment is at most $2m^4\tau(m)^2$. If $(h,l,m)=1$, the $\varphi(m)$ pairs $(hu,lu^{-1})$ for units $u$ are distinct and have the same sum value by substitution. This proves the bound in that case by $\varphi(m)\ge m/\tau(m)$ and $\tau(m)\ll_\eta m^\eta$. For general common divisor $e_0$, reduce the sum to modulus $m/e_0$ with multiplicity $\varphi(m)/\varphi(m/e_0)\le e_0$. Modulus one is immediate.

To apply this, partition the two intervals in (3) into intervals of at most $m$ integers. There are $O_C(1+X/m)$ rectangles. In each coordinate the indicator of the selected residue class within its interval has unnormalized Fourier coefficient at $h\bmod m$ bounded by $O(m/(1+|hW|_m))$ by the geometric series, where $|\,\cdot\,|_m$ is the least absolute residue. The zero frequency pair in the two-variable expansion gives $\varphi(m)/m^2$ times the two class lengths multiplied together. Replacing those lengths by interval lengths divided by $W$ costs $O(1)$ per rectangle. The other frequencies use $K_m(h,lJ)$ with

$$
 (h,lJ,m)^{1/4}\le (J,m)^{1/4}(h,l,m)^{1/4}.
$$

The double sum of $(h,l,m)^{1/4}/((1+|hW|_m)(1+|lW|_m))$ off $(0,0)$ is $O(\tau(m)\log^2(2m))$. In fact sum over common divisors $e\mid m$ with weight $e^{1/4}$. At least one frequency is nonzero, so its harmonic sum over multiples of $e$ costs $O(\log(2m)/e)$. Multiplication by $W$ preserves that set of multiples. Absorb divisor factors and logarithms into $m^\eta$ by first taking a smaller exponent. This proves (4).

## 4. Local restrictions on the two free variables

Take a split prime $\ell$ avoiding $6AK\Delta$ and the fixed exceptional primes. The change from $C_1$ to $c$ is bijective modulo $\ell$. Let $s$ be either root of $-3$ and put $w_s=a+sc$. The product in that field coordinate is

$$
 P_s=\frac{(b+sd)^2-w_s^2}{4}
     =\left(\frac{K}{2a}+\frac{s w_s d}{2a}\right)^2
       -\frac{w_s^2}{4}.
$$

For each sign forbid $P_s$ equal to zero or one of its $M$ other targets, imposing the exclusions just where $w_s\ne0$. Discarding the vertical fiber weakens the sieve. The fraction of pairs forbidden by the union is

$$
 \alpha_\ell=\frac{2(M+2)}{\ell}+O_j(\ell^{-2}). \tag{5}
$$

For one sign, on $w_s\ne0$ the pair $(w_s,(K+s w_s d)/(2a))$ ranges bijectively over $\mathbb F_\ell^\times\times\mathbb F_\ell$. The product is a difference of squares. Each nonzero target has $\ell-1$ factorizations before excluding equal factors and loses at most two from that exclusion. The zero target has $2(\ell-1)$ possibilities with unequal factors.

To justify the union over opposite signs, any two level equations for the different signs have only $O(1)$ intersection points off their excluded fibers. Work first as polynomials in $d$ over $\mathbb F_\ell(c)$. A nonzero level $z$ is irreducible because $w_s^2+4z$ has simple roots and is not a square there. The two monic quadratics for opposite signs have different linear coefficients $2K/(s w_s)$ and $-2K/(s w_{-s})$, since $w_s+w_{-s}=2a\ne0$. Thus they have no common factor. The zero level splits into two linear equations with roots $(-K/w_s\pm a)/s$. A root from each sign cannot agree identically, since $K(1/w_s+1/w_{-s})$ is nonconstant. A zero level and a nonzero level cannot share a factor either. Their resultant in $d$ is consequently a nonzero polynomial in $c$ of degree at most eight, by the four-by-four determinant with entries of degree at most two. Each possible $c$ gives at most two common $d$ off the excluded fibers. This proves (5).

## 5. Completing the upper bound

Set $E=X^{1/100}$ and use the preceding split primes $\ell\le E$, omitting a fixed initial segment so that $0<\alpha_\ell<1/2$. The targets must be avoided because $p,q\asymp_C S$, all other readings pass the cube-root test and the step is prime. For a fixed large $D_j$ write $W_0(u)=\prod_{\ell\mid u}(1+D_j/\ell)$ for positive integers $u$.

Use the [upper sieve square](../prior/RADIUS.md#4-step-counts-for-a-fixed-tuple) with local functions $f_\ell=(\alpha_\ell-I_\ell)/(1-\alpha_\ell)$ for the forbidden indicators $I_\ell$. They are bounded by one with mean zero and second moment $v_\ell=\alpha_\ell/(1-\alpha_\ell)$ on uniform residue pairs. Extend $f,v$ multiplicatively to squarefree products of the sieving primes, with $f_1=v_1=1$. On a survivor $\sum_{e\le E} f_e=G=\sum_{e\le E}v_e$. As in that square argument,

$$
 G\gg_j L^{M+2}/W_0(m K \Delta).
$$

Indeed, for some fixed small $\lambda_j>0$, under weights proportional to $v_e$ on all products of sieving primes through $E^{\lambda_j}$ the mean of $\log e$ is $\sum\alpha_\ell\log\ell\le(\log E)/2$, by (5) and the elementary bound $\sum_{\ell\le u}(\log\ell)/\ell\ll\log u$ over primes. At least half the product weight thus contributes to $G$. The full product of $(1-\alpha_\ell)^{-1}$ there has the indicated lower bound by (5) and [Mertens in the split progression](https://people.math.carleton.ca/~williams/papers/pdf/057.pdf). The omitted prime divisors cost at most a constant times $W_0(mK\Delta)$.

Expand the square and apply (4) with $W=[e,f]$ for each pair of indices. Its uniform main terms sum to $V_m G$ by the Chinese remainder theorem. Each cross term uses at most $W^2\le E^4$ residue pairs. Summing over the at most $E^2$ pairs of indices and dividing by $G^2\ge1$ bounds the number of surviving records for this $g,A$ by

$$
 \ll_{j,C,\eta}
 \frac{X W_0(mK\Delta)}{L^{M+2}}+
 E^6 (1+X/m)m^{3/4+\eta}(J,m)^{1/4}.
$$

Sum over the signs of $A$, $m\le C_0X/g$ and $g\mid K$. We have $\sum_{m\le H}W_0(m)\ll_j H$ by squarefree expansion and convergence of $\prod_\ell(1+D_j/\ell^2)$. Also

$$
 \sum_{m\le C_0X}m^{-1/4}(J,m)^{1/4}\ll_C X^{3/4}\tau(J)
$$

by grouping over divisors of $J$. Since $K\ll_C X^2$, the total error is $O_{j,C}(X^{1.9})$ by taking $\eta$ small and using the divisor bound. The main upper bound for a fixed tuple and gap $k$, absorbing that power-saving error and including the rotated case, is therefore

$$
 \ll_{j,C}\frac{S}{L^{M+2}}\,W_0(\Delta)W_0(k)\sum_{g\mid k}\frac1g.
$$

The sum of $W_0(k)\sum_{g\mid k}1/g$ through $B$ is $O_j(B)$ since the product is bounded by another weight of the same type. Divide by the $\asymp S^2/L$ eligible scales. For the remaining tuple sum, join starts when they have a common center. With $b$ connected components each start is a positive rational multiple of one root start in its component, using ratios from a fixed finite list because $j$ is fixed. Each component contributes at least ten centers and different components have disjoint centers, so $M\ge10b$.

For completeness, $\sum W_0(\Delta)\ll_j R^{2b}$ for each choice of these ratios, as in [the weight estimate](../prior/RADIUS.md#3-uniform-bounds-on-exceptional-prime-factors). Each cleared difference $A$ between distinct centers is a nonzero linear expression in the root starts with fixed integer coefficients, evaluated only where $A\ne0$. By Hölder it suffices to bound the average of each $W_0(N(A))^{h_0}$ for a fixed power $h_0$. Ignore finitely many primes, at bounded cost, to make some one root coefficient invertible. For squarefree $e$ on the remaining primes the condition $e\mid N(A)$ is a union of at most $2^{\omega(e)}$ choices of vanishing field coordinates at its prime divisors. At inert primes the entire field element vanishes. Fix all the other roots. Within one choice any two distinct values of the chosen root differ by an element of norm divisible by $e$, so are at distance at least $\sqrt e$ in the complex plane. Since $e\le N(A)\ll_j R^2$, disjoint disks bound their number by $O_j(R^2/e)$. Expand the weight power using $1+D'_j/\ell$ as a local upper bound. The normalized sum is bounded by a constant times $\prod_\ell(1+2D'_j/\ell^2)$, as required.

Thus the final sum is bounded by a constant times

$$
 \frac B{SL}\sum_{b=1}^j\frac{R^{2b}}{L^{10b}}
 \ll_{j,T}\frac{Bt^2}{SL}.
$$

All choices of marked position cost only a factor depending on $j$. This completes (1).

[Finite checks](../checks/check_gap.py) · [Output](../checks/check_gap.txt). They exercise the change of variables, the two local level sets and the fourth-moment argument on finite ranges. They do not certify the asymptotic estimate.
