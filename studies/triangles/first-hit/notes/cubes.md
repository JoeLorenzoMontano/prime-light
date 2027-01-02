# Why the small-box Gowers estimate breaks down

**Proof draft for review.** At the proposed first-hit radius, repeated vertices in additive cubes make the ordinary local Gowers norm of the prime-model difference large. For ten readings its average over an annulus has order $(\log S)^{237/256}$. Even if we restrict to the special boxes arising from the search, a small-norm estimate would imply *vanishing* coverage. This obstruction concerns the method of proof. It is consistent with both the [power-sized box draft](uniform.md) in its stated range and the conjectured law.

## 1. Result

Use the [prime-element weights](twists.md#1-the-estimate) in $\mathcal O=\mathbb Z[(1+\sqrt{-3})/2]$, with its integral coordinates. Let $L=2\log S$, $Q=\exp((\log S)^{1/10})$ and $f=\Lambda_K-W^*$. The proof also applies to any model in place of $W^*$ satisfying

$$
 |W^*(w)|\ll (\log Q)\,\mathbf1_{\gcd(Nw,\prod_{p\le Q}p)=1}.
$$

For the stated model the possible character correction costs at most two, and the product bound follows by Mertens in the split progression, as in [RADIUS §1](../prior/RADIUS.md#1-counts-and-normalizations).

Fix $b>1$, $R\asymp L^{b/2}$ and $d\ge2$. Tile the plane by disjoint lattice squares of side $\lceil R\rceil$, and take those entirely in $S<|w|\le2S$. Write $\mathbb E_B$ for their uniform average. We use all additive $d$-cubes contained in $B$, allowing repeats, with the standard normalization by their count. Put

$$
 e_s=2^d-2^s-b(d-s),\qquad e=\max_{0\le s\le d}e_s .
$$

If $e$ is achieved for some $1\le s<d$, then

$$
 \mathbb E_B\|f\|_{U^d(B)}
 \asymp
 \left(\mathbb E_B\|f\|_{U^d(B)}^{2^d}\right)^{1/2^d}
 \asymp L^{e/2^d}. \tag{1}
$$

The upper bounds hold without this proviso. The contribution to the average $2^d$-th power of cubes with **all vertices distinct**, even with absolute values inside, is $O(1)$.

For the [first-hit problem](result.md#2-replacing-the-weights-locally) take $b=d=k$ with $k$ the number of readings. The proviso holds for every $k\ge2$ since $e_1>e_0$ and $e_{k-1}\ge e_k=0$. For $k=10$ the maximum occurs at $s=4$ and equals 948, giving $948/1024=237/256$. This explains why extrapolating the averaged upper bound (U) to this radius would fail. Simply deleting the repeated vertices need not preserve the inequalities used in the Cauchy–Schwarz argument.

## 2. A bound for shifted weights

Let $v_1,\ldots,v_m\in\mathcal O$ be distinct shifts of size $O_d(R)$. Set $\Delta=\prod_{i<j}N(v_i-v_j)$ with empty product one. Use the [exceptional weight](../prior/RADIUS.md#3-uniform-bounds-on-exceptional-prime-factors) $W(\Delta)$, with sufficiently large fixed coefficient and with regular primes exceeding $10m$. If $a_i\ge1$ are integers summing to $D\le2^d$, then

$$
 S^{-2}\sum_{S<|x|\le2S}\prod_{i=1}^m |f(x+v_i)|^{a_i}
 \ll_d L^{D-m} W(\Delta). \tag{2}
$$

We may use any fixed comparable annulus. Each extra power costs $O(L)$. Expand the remaining product by $|f|\le\Lambda_K+|W^*|$. Suppose $u$ of the factors are $\Lambda_K$. We may discard the $O_d(S\log^2 S)$ base points with one of these nonzero at a composite prime-power norm, at negligible normalized cost. Indeed, up to $O(S^2)$ there are $O(S\log S)$ such powers, each with $O(\log S)$ representations by unique factorization.

For the rest, use the [mixed sieve square](radial.md#3-proof-of-1) on the integral coordinates of $x$ with level $D_0=\lfloor S^{1/10}\rfloor$. At regular split primes $p\le D_0$ away from $\Delta$ we impose the $u$ prime tests and, if $p\le Q$, the other $m-u$ tests. The forbidden fraction is $1-(1-\kappa_p/p)^2$ with $\kappa_p=u+(m-u)\mathbf1_{p\le Q}$. Distinctness of residues in each field component follows from $p\nmid\Delta$. There is no extra primality test on the base. As in the linked calculation, the count in an enclosing square is $O(S^2/G+SD_0^4)$ where

$$
 G\ge\tfrac12 \prod_{\substack{p\le D_0^{1/(8m)}\\
 p\ \mathrm{regular,\ split},\ p\nmid\Delta}}(1-\kappa_p/p)^{-2}
 \gg_d L^u(\log Q)^{m-u}/W(\Delta).
$$

Here $Q<D_0^{1/(8m)}$ eventually. This cancels the factor $O_d(L^u(\log Q)^{m-u})$ on the support, proving (2). The same sieve with two genuine prime tests gives the bound $O(S^2 W(N(v_1-v_2))/L^2)$ for two prime norms.

## 3. Counting the collision patterns

Write the vertices as $x+\omega\cdot h$ for $\omega\in\{0,1\}^d$, where the entries of $h$ are two-dimensional increments of size $O(R)$. Group by the exact partition of the vertices into classes of equal points. For each partition occurring, impose all the homogeneous equalities $(\omega-\omega')\cdot h=0$ from the classes. Write $s$ for the nullity of this system over $\mathbb Q$ in the $d$ indices, before accounting for two coordinates. Choose $s$ increments as free variables. All increments are fixed rational combinations of them. Among vertices using only the free indices, no two can coincide, since that would give a relation on the free variables in the defining system. Thus the number $m$ of classes satisfies $m\ge2^s$.

For the $m$ distinct shifts, sum the weight $W(\Delta)$ in (2) over the increments of this pattern. This costs $O_d(R^{2s})$. Indeed, clear the fixed denominators. Each difference of distinct classes is a nonzero linear combination of free variables, and every allowed tuple avoids its zero set. The [weight argument in RADIUS §3](../prior/RADIUS.md#3-uniform-bounds-on-exceptional-prime-factors) applies in integral coordinates. To recall it, fix all but one variable with a nonzero coefficient and omit the finitely many primes dividing that coefficient. For squarefree $a$ on the remaining primes, divisibility of the norm by $a$ allows at most $2^{\omega(a)}$ choices of local field conditions. Each choice spaces the variable by at least $\sqrt a$, so gives $O_d(R^2/a)$ points when $a\ll_d R^2$. Larger $a$ are impossible for any nonzero difference. Expanding powers of the weight and applying Hölder over the differences proves the bound. For $s=0$ there is only one shift.

Each square has $\asymp_d R^{2(d+1)}$ cubes, by taking small increments for the lower bound. The number of squares is $\asymp S^2/R^2$. Since a given base belongs to at most one square, the contribution of this partition in absolute value to the average $2^d$-th power is at most

$$
 \ll_d R^{-2d}R^{2s} L^{2^d-m}\ll_{b,d} L^{e_s}.
$$

There are finitely many partitions. In particular $s=d$ for cubes with all distinct vertices, giving the asserted $O(1)$ bound. This proves the upper side of (1) by the power-mean inequality.

**Which cubes dominate?** For $b=d=10$ the terms with $s\ne4$ have $e_s\le946$. For $s=4$, all patterns with $m>16$ contribute $O(L^{947})$ in total. If $s=4$ and $m=16$, write $V$ for the set of 16 shifts from the four free increments. For each remaining increment $h_i$, one has $V+h_i\subseteq V$. A finite nonempty subset of the lattice has no nonzero translation preserving it, so each such increment is zero. Conversely, six zero increments and sixteen distinct shifts from the other four have precisely this pattern. Thus, by the lower bound below, these trivial repetitions alone account for the signed average 1024th power up to relative error $O(1/L)$. Each of the sixteen values appears 64 times.

## 4. Matching lower bound

For any square $B$ of side comparable to $R$, extend $f|_B$ by zero to $G=(\mathbb Z/n\mathbb Z)^2$ for $n$ a sufficiently large fixed multiple of the side. Every supported cube lifts to a lattice cube by its square-face identities. Therefore the group norm is at most the box norm by the count normalization. For $1\le j<d$,

$$
 \|f\|_{U^d(B)}
 \ge |G|^{-j/2^d}\left(\mathbb E_G |f\mathbf1_B|^{2^j}\right)^{1/2^j}. \tag{3}
$$

Indeed, apply the group identity $\|g\|_{U^a}^{2^a}=\mathbb E_h\|\Delta_hg\|_{U^{a-1}}^{2^{a-1}}$ with $\Delta_h g(x)=g(x+h)\overline{g(x)}$. Each summand is nonnegative. Retain the zero increment in each of $j$ successive applications, then use $\|g\|_{U^{d-j}}\ge|\mathbb E g|$. This avoids discarding individual signed cube products.

Let $P_B$ count elements of prime rational norm in $B$. Then

$$
 \sum_B P_B\gg S^2/L,\qquad
 \sum_B P_B^2\ll S^2/L+S^2 R^2/L^2. \tag{4}
$$

The first bound follows from the split-prime number theorem in the interior annulus $1.2S<|x|\le1.8S$. The diagonal of the second sum is bounded by the same theorem on the full annulus and the bounded number of generators per prime norm. For the other pairs sum the two-prime version of (2) over nonzero displacements of size $O(R)$ using the weight bound from §3. This argument also gives the second bound for any disjoint comparable squares in a fixed comparable annulus, and for square coordinates in the suborder $\mathbb Z[\sqrt{-3}]$ by the fixed index.

Since $R^2\asymp L^b$ with $b>1$, (4) and Cauchy–Schwarz imply $P_B\gg R^2/L$ on a positive fraction of the squares. At every such prime element $|f|\gg L$ by the pointwise model bound. Take $j=d-s$ in (3) for a maximizing $1\le s<d$. On these squares we obtain

$$
 \|f\|_{U^d(B)}\gg L^{1-2^{-j}-bj/2^d}=L^{e/2^d}.
$$

This proves (1).

## 5. Even boxes selected by the prime steps

The [actual local replacement argument](result.md#2-replacing-the-weights-locally) uses only step cells $C$ containing an eligible step and an associated box $B_i(C)$ containing all possible reading elements at a fixed position $i$ for that cell. Suppose these have side comparable to $R\asymp L^5$ and use $d=10$. For a cell with any genuine hit, $B_i(C)$ contains at least one element of prime norm of size comparable to $S^2$. Using just this one element in (3) with $j=9$ gives

$$
 \|f\|_{U^{10}(B_i(C))}
 \gg L^{1-10/512-90/1024}=L^{457/512}.
$$

Let $\alpha$ be the fraction of eligible scales covered at the origin. By (4) in the step plane the number of cells housing these $\asymp\alpha S^2/L$ successful steps is at least $\gg\alpha^2 S^2/R^2$, by Cauchy–Schwarz. Consequently

$$
 \frac{R^2}{S^2}\sum_{C\ \mathrm{eligible}}\|f\|_{U^{10}(B_i(C))}
 \gg \alpha^2 L^{457/512}. \tag{5}
$$

Thus even a bounded left side in (5) would force $\alpha\to0$. Controlling only the correlation for the prescribed distinct forms could in principle avoid this obstruction. No such estimate is claimed here.

The [finite checker](../checks/check_cubes.py) tests (3) on cyclic groups, the collision inequality in small dimensions and the exponents. [Output](../checks/check_cubes.txt).
