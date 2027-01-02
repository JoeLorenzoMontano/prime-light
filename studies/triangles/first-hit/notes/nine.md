# How much can nine readings tell us about ten?

**A limitation of a proof method.** This note constructs artificial nonnegative weights on the actual prime readings. In the construction, very accurate comparisons for products of up to nine distinct readings coexist with zero weight on every complete ten-prime pattern. The scale primes keep their original weights. The construction does not give a counterexample for ordinary primes. Weights depend on the shell. The constants in the first version are very large. A second version uses weights at most two and gives a smaller change in the ten-point statistic.

## 1. Statement and interpretation

Write $\delta=\sqrt{-3}$, $h=N(H)=c^2+3d^2$ with $c,d>0$, and $S^2<h\le4S^2$. Average over the eligible prime scales $h\equiv1\bmod 6$ in this interval. Each reading is

$$
 n=N(mZ+r\delta H),\qquad Z=a+b\delta,\quad 0<a\le S^{1/3},\quad |b|\le S^{1/3},
$$

where $a,b$ are integers and $(m,r)$ ranges over the ten positions $\mathcal P_2$ of [the study](../README.md). This range includes every fixed multiple of $(\log S)^5$ eventually. Put $P(n)=\mathbf1_{n\ {\rm prime}}$. For each sufficiently large $S$ there is a single weight $\widetilde P(n)=w_S(n)P(n)$ on the reading values with $0\le w_S\le 3\cdot10^8$ and the following properties.

1. For every start in the range and every eligible step, $\prod_{\mathcal P_2}\widetilde P(n)=0$.
2. Fix any list of at most nine reading positions, possibly from different starts in this range. Let $D$ indicate that their numerical values $n_i$ are pairwise distinct. Uniformly over all these lists,

$$
 \left|\mathbb E_h D\left(\prod_i\widetilde P(n_i)-\prod_i P(n_i)\right)\right|
 \ll S^{-1/8}. \tag{1}
$$

The same assertion holds with any polynomial-size family of additional deterministic multipliers of absolute value at most one chosen before the weights, by the same proof. The weights can also preserve the global one-point estimates of §5. Equation (1) is much more accurate than any fixed inverse logarithm. In a polylogarithmic box we may even sum the errors over every such list.

These tests miss a relation that first appears at order ten. For example, suppose a lower bound for ten readings were deduced solely from nonnegativity, domination by the stated constant times the prime indicator, and fixed inverse-logarithmic estimates of the types above, uniformly for weights in this class. The constructed weights would violate that deduction. This conclusion excludes arguments using **only** those inputs. It leaves open methods using that the true prime indicator takes values zero and one, repeated-index tests, additional divisor identities, or sufficiently precise ten-point information.

## 2. Coordinates intrinsic to a prime norm

Every prime norm $n>7$ of interest determines a unique pair of positive integers $(x,y)$ with $x^2+3y^2=n$, by [prime-norm rigidity](../prior/geometry.md#1-when-shared-primes-force-a-chain). Use $j=1$ when $3S/2\le\sqrt n\le4S$ and $j=3$ when $5S\le\sqrt n\le11S$. These ranges are disjoint and contain the readings of the corresponding $|r|=j$ for large $S$. For a prime in these ranges define its point and a binary label

$$
 U(n)=(3x/j,3y/j),\qquad e(n)=\mathbf1_{x\equiv1\bmod3}.
$$

The point is integral and distinct primes give distinct points, since a change of $j$ would force a ratio of nine between the norms. Use weight one for primes outside these ranges or without such a representation.

Divide the point plane into squares of side $B=S^{3/4}$ aligned with the origin. Assign weight zero if the point is within distance $S^{1/2}$ of any grid line, including either axis. Call these the boundary strips. All ten points of any all-prime window are within $O(S^{1/3})$ of $(9d,3c)$ in each coordinate by the absolute-value inequality. Thus if every point avoids the strips, they lie in one square and the original coordinate signs are fixed by $r$. In that square they satisfy the exact identities

$$
 U(n_i)=(9d,3c)+t_i(-3a,3b),\qquad
 x_i\equiv-\operatorname{sgn}(r_i)m_i a\bmod3,\qquad t_i=m_i/r_i. \tag{2}
$$

We have $3\nmid a$ when all readings are prime, since the readings exceed 3. The ten slopes in order are

$$
 (1,-1,5,-5,5/3,-5/3,25,-25,25/3,-25/3).
$$

Let $c_i$ be the list obtained by replacing each entry of $(19531250,500500,-13030875,11,-37908)$ by the entry and its negative. The integer vector is primitive and satisfies

$$
 \sum_i c_i t_i^b=0\quad(0\le b\le8),\qquad
 A=\sum_i|c_i|=66201088,\qquad
 \left|\sum_i c_i e(n_i)\right|=32023728=:D_0 . \tag{3}
$$

For the last identity substitute $a=1,2$ modulo 3 in (2). All identities are checked by [exact rational arithmetic](../checks/check_nine.py).

## 3. Constructing the weight

Choose a prime $p>10^4 A^2+1000S$. Independently in each square, draw a bivariate polynomial $f$ over $\mathbb F_p$ of total degree at most eight by choosing all 45 coefficients independently and uniformly. At any $s\le9$ distinct points the outputs are independent uniform values. Indeed, for a given point, take a product of $s-1$ affine linear functions, each zero at a different other point and nonzero at the given one. Rescaling these products interpolates arbitrary outputs. The size of $p$ prevents any coordinate wrap identifying distinct points in use.

Put $M=\lfloor p/(4A)\rfloor$ and let $b_0$ be the nearest integer to $p/(2D_0)$. For a prime point outside the strips in the two specified ranges give weight $p/M$ when

$$
 f(U(n))-b_0 e(n)\bmod p\ \in\{0,\ldots,M-1\},
$$

and zero otherwise. The expected weight at each such point is one and $p/M<3\cdot10^8$. Every product on up to nine distinct points outside the strips has expectation one.

If all ten weights in a prime window were positive, (2) makes the ten evaluations values of a univariate polynomial of degree at most eight at the slopes $t_i$. Therefore their $c_i$-weighted sum is zero modulo $p$. The same sum of their prescribed shifts is $\pm D_0 b_0$, at circular distance at least $p/2-D_0/2$ from zero. But the remaining errors have total absolute contribution at most $A(M-1)<p/4$. This contradiction establishes assertion 1 for every realization.

## 4. Simultaneous control of the averages

For any one prescribed reading, each point square contains at most $O(B^2)$ possible step pairs. Indeed $(c,d)$ maps to the point by separate affine scalings followed by absolute values, with bounded multiplicity. Across both ranges the boundary strips affect at most $O(S^{7/4})$ lattice step pairs per reading, by counting $O(S/B)$ lines with strips of width $O(S^{1/2})$ and length $O(S)$. There are $\asymp S^2/\log S$ eligible prime scales. Thus the difference of expectations in (1) is $O(S^{-1/4}\log S)$ before random fluctuations.

For one list let $N_i$ be the number of affected scale rows in square $i$, and $N$ the number of scales. Then $\max_i N_i\ll B^2$ and $\sum N_i\le9N$. Changing the random polynomial of square $i$ changes the average by at most a fixed constant times $N_i/N$. The sum of squared bounds is $O(S^{-1/2}\log S)$. The bounded differences inequality gives probability at most $2\exp(-cS^{1/4}/\log S)$ of error exceeding $S^{-1/8}$ about its expectation, with a possibly very small absolute $c>0$. This inequality follows by revealing the independent square choices in order, applying the bounded-variable exponential moment bound to each centered conditional increment and optimizing the exponential parameter. A union bound proves (1), since the number of lists is polynomial in $S$.

## 5. Optional simultaneous one-point estimates

Here the weight is still chosen separately for each large shell. On $\mathcal O=\mathbb Z[(1+\delta)/2]$ let $g(z)=(\widetilde P(Nz)-P(Nz))\log N(z)$ and put $g(0)=0$. Its support has $|z|\le11S$. Every point in the support is obtained from its positive representative by a unit and possibly conjugation. These are a fixed finite set of plane isometries. This follows by splitting the prime in the Euclidean Eisenstein ring, whose units have six elements. The passage from the representative to $U$ also involves only a scaling by 1 or 3.

For every ideal of norm $Q\le S$, every residue class and every rectangle in integral coordinates optionally intersected with a circular annulus, the sum of $g$ in the specified class and region is

$$
 \ll S^{2-1/8}/Q . \tag{4}
$$

To see this, within each of the finitely many transformations the class has point spacing at least $\sqrt Q$. Disk packing bounds its occupancy by $O(S^2/Q)$ in the support disk, $O(B^2/Q)$ per square and $O(S^{7/4}/Q)$ in all strips, since even the strip width is at least $\sqrt Q$. For the sum divided by $S^2/Q$, the squared bounded differences total $O(S^{-1/2}\log^2 S)$, and the expected error is $O(S^{-1/4}\log S)$. The preceding concentration argument applies. Only polynomially many distinct subsets arise from cutting the finite support by the rectangles and annuli, since each endpoint crosses only polynomially many values. The ideal and class choices also number at most polynomially many by lattice counting. This proves (4) simultaneously. Summing the maximum over squarefree ideals with weights $K^{\omega}$ for fixed $K$ still gives a power saving relative to $S^2$, since $\sum K^{\omega}/Q$ here is bounded by a fixed power of $\log S$ by the prime reciprocal sum.

We can also require any fixed finite list of global Gowers norm estimates. Extend $g$ by zero on the group of integral coordinates modulo $200\lceil S\rceil+1$ using centered representatives. For a fixed order $d\ge2$ take a uniform additive cube. Each vertex is uniform and any two different vertices are independent uniform points. The chance of a vertex in a boundary strip inside the support disk is $O_d(S^{-1/4})$. The chance two vertices in the disk correspond to prime points in the same square is $O_d(B^2/S^2)$ by the occupancy bound. Otherwise the expected alternating product is zero by independence and centering, or a vertex contributes zero. Hence $\mathbb E\|g\|_{U^d}^{2^d}\ll_d S^{-1/4}\log^{2^d} S$. By Markov's inequality we may require $\|g\|_{U^d}^{2^d}\le S^{-1/8}$ at the same time as (1) and (4). These are global estimates. They give no uniform relative control on a tiny individual box.

## 6. What changes if every weight must be at most two?

Here is a version that changes the ten-point average by a fixed fraction instead of suppressing it completely. Use the same squares, fields, polynomials and strips. Let $A_j$ be the set of absolute coefficient values $|c_i|$ belonging to offset magnitude $j$. It has three members at $j=1$ and two at $j=3$. Give an interior prime point the weight

$$
 1+\frac1{|A_j|}\sum_{u\in A_j}\sigma(u,e(n))
 \cos(2\pi u f(U(n))/p).
$$

Use sign $+1$ everywhere except at $u=19531250,e(n)=1$, where we use $-1$. All weights are in $[0,2]$. The expectations for up to nine distinct points outside the strips are unchanged. For an interior full prime window the expectation of the product of all ten weights is exactly

$$
 1-\frac{2}{6^6 4^4}.
$$

Indeed the polynomial evaluations are uniform on the nine-dimensional hyperplane with normal $c$ by (2), (3) and interpolation. An exponential term survives averaging exactly when its frequency vector is a scalar multiple of $c$ modulo $p$. Each frequency is zero or a signed member of the appropriate $A_j$. Every two-by-two minor with $c$ has magnitude at most $2A^2<p$. Hence proportionality holds over the rationals as well. Primitivity and the maximum frequency leave just $0,c,-c$. For each of the latter two there is exactly one negative sign since the two positions of absolute frequency 19531250 have opposite nonzero first residues modulo 3. The coefficients now give the displayed factor. Taking every sign positive gives the corresponding increase.

The same concentration proof applies also to each of the polynomially many full windows averaged over $h$ at fixed start. The boundary and fluctuation errors are power-saving absolute errors. Thus the modified ten-point average is the stated factor times the genuine one up to $O(S^{-1/8})$, meaningful as a relative change when the genuine average dominates that error. This conditional comparison implies no positive lower bound for the genuine average. The purpose is to identify a specific relation invisible to the lower-order tests.
