# From short products to higher uniformity

This part proposes a two-dimensional extension of the short-interval method. We use fixed degree and track the class of quantitative losses. We do not assume that the integer short-interval theorem applies to number fields.

## 1. Claim and analytic inputs

Let $L=\log S$, $J=\log L$, $U=S^\eta$, $R=S/U$ and $0<\eta<1/4$ fixed. Use the family of squares of (T1), rounding centers to the lattice. Take each square to be a translate of an integer square of side comparable to $R$. The Gowers norm is normalized by the number of additive cubes entirely in the square. For each fixed $k\ge2$ and $A>0$, we aim to prove
$$
 \sum_c R^2\|\Lambda_K-W^*\|_{U^k(B_c)}
 \ll_{A,k,\eta} S^2 L^{-A}. \tag{U}
$$
Here $W^*$ uses the exceptional-character threshold $\exp(J^K)$ in (T1) with $K$ fixed sufficiently large in terms of $A,k,\eta$. We may choose a common $K$ for a finite list of applications.

Set $d=k-1$. Use $B=\exp(J^C)$ as a changing bound with fixed exponents as in the coefficient argument. Dimension bounds are $J^{O(1)}$. A significant correlation means an absolute sum $\ge R^2/B$. We use the following inputs.

1. Apply the inverse theorem of Leng, Sah and Sawhney on a two-dimensional cube, as in [Kai, Theorem A.1 and its proof](https://arxiv.org/pdf/2306.16983v5#page=59), only to **one-bounded** functions. For norm $\ge L^{-C_0}$ with fixed $C_0$, it gives correlation $\ge 1/B$ in average with $F(g(w)\Gamma)$ of degree $\le d$, dimension $J^{O(1)}$, complexity and Lipschitz bound $\le B$ and $|F|\le1$. One can encode two centered coordinates as digits in a base exceeding four times the side and extend by zero to an interval of comparable volume. Cube faces force both digit relations without carries. The pullback along the integer linear map is polynomial.
2. We use [Leng's efficient equidistribution, Theorem 4](https://arxiv.org/pdf/2312.10772#page=5) in the form of [Teräväinen, Theorem 3.13 and its proof, Lemmas 3.10 and 3.12](https://arxiv.org/pdf/2610.03707#page=9). For a fixed number of parameters on a product of intervals each longer than every $B$, a vertical nilcharacter with nonzero frequency and average of modulus $\ge1/B$ gives a list of at most the dimension many horizontal characters. Their heights and the smoothness norms of their compositions are $\le B$. On the common kernel the vertical frequency annihilates all iterated commutators of length the nilpotency step. These are real-valued horizontal homomorphisms integral on the lattice, with kernels taken over the reals. For such a list smooth on the original square, Lemma 3.12 gives a smooth times subgroup times rational factorization through its common kernel with bounds of class $B$.
3. We follow the four-corner argument of [Teräväinen, §5](https://arxiv.org/pdf/2610.03707#page=26). Its step reduction uses the commutator conclusion for the list. The dilation and abelian arguments here are for the triangular lattice.

The dependence after the inverse theorem uses bounds of the form $(M/\delta)^{(D+1)^{O_d(1)}}$ for complexity $M$, dimension $D$ and correlation $\delta$. These preserve our class. We iterate by nilpotency step at most $d$ times.

## 2. The local reduction

Fix a square with $\|\Lambda_K-W^*\|_{U^k}\ge L^{-A-1}$. Divide the difference $f$ by $O(L)$ to apply the inverse theorem. We have a significant sum of $f$ against a nilsequence. Throughout the induction we allow restriction of the original $w$ to a subrectangle and one coordinate residue class modulo an integer $\le B$. At step zero the sequence is constant. The estimates of (T1) and the high twist argument will exclude this and the general abelian outcome on all but sufficiently few squares.

At positive step $s$ expand vertically on the final lower central torus. Lemma 3.10 applies without change on the square since its proof is a uniform Fourier approximation followed by the triangle inequality. Normalize the arithmetic weight to be one-bounded first. Either a significant correlation remains on a quotient of lower step or we obtain a significant correlation with a vertical nilcharacter $F$ of nonzero frequency $\xi$ on a quotient of step $s$ whose final lower central group is one-dimensional. The size and Lipschitz bounds, including frequency, are of class $B$. The normalized correlation can be divided by $B$ at each of the finitely many selections without leaving the class. Denote the new manifold again by $G/\Gamma$ and the polynomial sequence by $g$.

We show that this latter correlation forces one of two outcomes.

* There is a list of horizontal characters of $G$, smooth on $g$ on the original square, whose common kernel has step at most $s-1$.
* When $s=1$ the vertical nilcharacter is a scalar multiple of a phase $e(P(w))$ with $\deg P\le d$. In the bilinear case it has representation (P).

The first outcome reduces the step for a correlation of **the same original weight** $f$. This is why it suffices to analyze the large pieces of a convolution decomposition without proving cancellation in every piece on the exceptional phases.

### Returning from a common kernel

Take an independent sublist, multiplying its members by any required bounded denominators. The kernel stays unchanged. Applying the common-kernel lemma to $g$ on the original square gives $g=\epsilon h\gamma$, with $h$ in the lower-step group $H$, $\epsilon$ of size $\le B$ and adjacent distances $\le B/R$, and $\gamma$ rational with bound $B$. All polynomial degrees are at most $d$.

For clarity, the coset $\gamma(w)\Gamma$ has an ordinary coordinate period $\le B$. The argument of Teräväinen's Lemma 3.8 works in two variables. Use rationality at the $(d+1)^2$ interpolation grid points to put all second-kind Mal'cev coordinates on one denominator of class $B$. These coordinates are polynomials in binomial coordinates of degree $\le d$ for an adapted basis. The finite differences thus have a common denominator of this class. In the rational polynomial group law, the coordinates of $\gamma(w)^{-1}\gamma(w+v)$ are rational polynomials with common denominator of class $B$ and zero constant in $v$. Taking both entries of $v$ divisible by this denominator suffices. The coordinate changes, multiplication, inversion, rational-point reduction and metric estimates here are those in [Leng, Appendix B](https://arxiv.org/pdf/2312.10772), with fixed degree and bounds polynomial in the exponent in dimension. Alternatively for the denominator assertion, the group law in these coordinates has bounded degree and rational coefficients of height $\le B$, so clearing all its $J^{O(1)}$ coefficients still costs $\le B$.

Partition into residue classes for the period, then into subboxes of side $R/B_1$ with $B_1$ of class $B$ sufficiently large. Freeze $\epsilon$ at one value $\epsilon_0$ per piece. The right-invariant metric bounds the total error by $O(R^2 L B^2/B_1)$ using the preceding smoothness and Lipschitz bounds. The original sum was significant, hence some piece retains significance. Intersections of coordinate classes are empty or one coordinate class with modulus at most the product.

Choose a bounded fundamental-domain representative $\gamma_0$ of the fixed coset, using rational reduction in the same coordinates. Its coordinates and denominators are bounded by $B$. On that piece the remaining sequence takes the form
$$
 F(\epsilon_0 h(w)\gamma_0\Gamma)
 =F'(\gamma_0^{-1} h(w)\gamma_0\Gamma),\qquad
 F'(x)=F(\epsilon_0\gamma_0 x).
$$
The real common kernel $H$ is normal. Conjugation preserves its induced filtration since the ambient filtration subgroups are normal. The rational subgroup with its intersection lattice, and the translated Lipschitz function restricted to it, still have complexity at most $B$ by the metric and basis estimates of Appendix B cited above. Thus the next iteration has the original degree bound and strictly smaller step.

## 3. Finding a large product sum

For the prime weight use ideal convolution with subscripts $s,l$ here denoting restriction to generator length $\le S^{1/3}$ and its complement. Vaughan's identity is
$$
 \Lambda=\Lambda_s+\mu_s*\log N-\mu_s*\Lambda_s*\boldsymbol1+
 \mu_l*(\Lambda_l*\boldsymbol1).
$$
This follows from $\mu*\boldsymbol1$ being the convolution identity and $\Lambda*\boldsymbol1=\log N$. The first term vanishes in our annulus. For two ideal factors pass to element products $uv=w$ with weight $1/6$, since the ring is principal with six units. The middle two terms have a first factor of length $\le S^{2/3}$ and coefficient $O(L)$ by the same logarithm identity. Their second factor has coefficient $1$ or $\log N v$. Call this Type I. In the last term each length is $\gg S^{1/3}$ and both separate coefficients are $O(L)$ in absolute value. Call this Type II.

For the model, first freeze any power $(Nw)^{\beta-1}$ at $(Nc)^{\beta-1}$ at a total cost $O(R^2 L/U)$. A retained character has coordinate period $F\le B$, so refine the original congruence accordingly. Apply the inclusion-exclusion of Part V §5 through order $\lceil L^{1/5}\rceil-1$ to the small-prime indicator. The absolute remainder costs $\ll R^2\exp(-L^{1/10})$ even with the prefactor. Each divisor ideal is squarefree of norm $S^{o(1)}$, counted once. Express its divisibility by summing over its six generators $u$ with weight $1/6$ and setting $v=w/u$. Grouping all these coefficients into one function of $u$ gives Type I with coefficients bounded by $O(L)$. There is no loss proportional to the number of ideals in the selection of a large sum.

Split $u$ dyadically, writing $|u|\asymp M$, $N=S/M$. A relevant product forces $|v|\asymp N$. By the triangle inequality, one of $O(B)$ choices now gives a significant product sum against the same $F(g(uv)\Gamma)$, with the product restricted to a subrectangle and a coordinate class modulo $q\le B$. Here and in what follows a bound by $B$ may be enlarged by any fixed power or by a power $J^{O(1)}$.

### Type I

Put $H_0=R/M\gg S^{1/3-\eta}$. For fixed $u$ the preimage of the subrectangle is a parallelogram of diameter $O(H_0)$ near $c/u$. The trivial estimate and the large total imply that at least $M^2/B$ choices of $u$ give inner sums of modulus at least $H_0^2/B$. Tile each parallelogram by coordinate squares of side $H_0/B_1$ for sufficiently large $B_1$ of class $B$. Discarding boundary squares costs $O(H_0^2/B_1+H_0+1)$ lattice points. On whole squares freeze any log weight at cost $O(1/B_1)$ per point and split the $v$ coordinates modulo $q$. For each selected $u$ some progression square of physical side $\ge H_0/B$ gives an unweighted nilcharacter average of modulus $\ge 1/B$. Endpoints on such grids may differ in length by one lattice spacing.

Apply the equidistribution input to $g(uv)$ on each of these squares. The same list of horizontal characters works for at least $M^2/B$ values of $u$, by pigeonholing among at most $B^{O((D+1)^2)}$ choices, where $D$ denotes the dimension. For each character apply Part III §3 to its composition with $g$. This gives smoothness on the original square after multiplying the character by a positive integer $\le B$. Clearing denominators does not change the real common kernel. All length-$s$ commutators in this kernel are trivial because the nonzero real vertical frequency on the one-dimensional final lower central group kills them. For $s=1$ this says the kernel is trivial. This is the step reduction of §2.

## 4. The bilinear case

Write $I=M/U$, $K'=N/U$. Both exceed a fixed positive power of $S$. Tile the two factor planes by squares of sides $I/B_1,K'/B_1$ for a sufficiently large $B_1$ of class $B$. Include dyadic and annular cuts in the two weights by extension by zero. On a product tile meeting the allowed region the product changes by $O(R/B_1)$. The tiles meeting a boundary of the product rectangle can be discarded. For each $u$ the relevant boundary strips have
$$
 O\big((R/M)^2/B_1+R/M+1\big)
$$
lattice points in the $v$ plane. After summing over $u$ and inserting all weights this cost is smaller than half the available correlation for $B_1$ sufficiently large.

For each $u$ tile the $v$ tiles lie within $O(K')$ of $c/u$ for a representative $u$. There are $O(B_1^2)$ possible $v$ tiles, and the reverse bound holds too. The total number of product tiles is $O(U^2 B_1^4)$. Split each into pairs of residue grids modulo $q$. The product class is constant on each such pair. A pair carries at most $O(I^2(K')^2)$ points before weights. Since $U^2 I^2(K')^2=R^2$, there must be at least $U^2/B$ pairs on which the weighted average has modulus $\ge 1/B$. This follows by bounding the sums on the discarded pairs by the chosen threshold times the total number of points, and then using the maximum on the rest. Even after fixing the residues or any common choice among $B$ possibilities by pigeonholing, the selected pairs project to at least $M^2/B$ distinct $u$ and $N^2/B$ distinct $v$. Indeed each projected tile occurs at most $O(B_1^2 q^4)$ times, and each grid has $\gg I^2/B$ or $\gg (K')^2/B$ lattice points.

Divide the two weights by their supremum bounds and apply Cauchy–Schwarz twice. On each retained pair the unweighted average of the fourfold product of $F,\bar F,\bar F,F$ at
$$
 (g(uv),g(u'v),g(uv'),g(u'v'))
$$
has modulus $\ge1/B$, where each variable runs independently over its corresponding grid. This is a polynomial sequence on $G^4$ of degree at most $2d$, using the filtration with index $j$ given by $(G_{\lceil j/2\rceil})^4$. This follows by polynomial substitution in adapted coordinates. Its lower central step remains $s$. There are eight integer parameters with lengths exceeding fixed powers of $S$.

When $s=1$ the phase of the product is the corner of $P$. Apply the equidistribution input directly to this scalar corner phase on the circle. It supplies a nonzero integer multiplier $\le B$ making this corner smooth. Pigeonhole this multiplier and the grid spacings. Parts III and IV give (P) for every fixed degree, since $M,N\gg S^{1/3}$ and $\eta<1/4$.

The two copies of each variable use exactly the same grid, so the following diagonal restrictions preserve the parameter ranges. When $s>1$ apply the same input to the fourfold nilcharacter. Pigeonhole a common list of horizontal characters $\lambda=(\lambda_1,\lambda_2,\lambda_3,\lambda_4)$ on $G^4$. Set $v'=v$, fix $u'$ and vary $u$. Smoothness on the product grids gives smoothness of
$(\lambda_1+\lambda_3)g(uv)$ as a function of $u$ for every $v$ in the selected grids. Setting $u'=u$ instead gives smoothness of $(\lambda_1+\lambda_2)g(uv)$ in $v$. Part III §3 and the two projection bounds give both sums of characters smooth on the original square after bounded integer multipliers.

Let $H$ be the real common kernel of all these sums. For $z_1,\ldots,z_s$ in $H$ the elements
$$
 (z_1,z_1,1,1),\quad(z_2,1,z_2,1),\quad
 (z_j,z_j,1,1)\quad (3\le j\le s)
$$
lie in the kernel of every $\lambda$. The iterated commutator has only its first coordinate possibly nontrivial. Thus the signed product frequency kills the first-coordinate commutator here. Since $\xi$ is injective on the final real central line, the commutator vanishes. This gives step at most $s-1$ for $H$ and proves the other outcome in §2.

## 5. Summing over the squares

After at most $d$ step reductions we reach a constant or (P). Refine the rectangle and class once more to absorb the periodic factor and freeze the smooth factor, using the gradient bound as for $\epsilon$ in §2. The original difference $f$ then has a sum of modulus $\ge R^2/\exp(J^C)$ on some subrectangle and class modulo $\le\exp(J^C)$ against a twist
$$
 \exp(i t\log Nw+i m\arg w),\qquad m\in\mathbb Z,\quad |m|+|t|\le S^{d+2}.
$$

For the plain model the deduction gives some fixed $C_0$ independent of the conductor threshold. Choose $K>2C_0+2$ in (T1). Whenever the correction is omitted its hypotheses now apply. When retained, restart the deduction with the permitted conductor bound $\exp(J^K)$. This gives a possibly larger fixed $C_1(K)$, allowed in the retained version of (T1).

Use Part V for $|m|+|t|\ge S^\zeta$ and Part VIII with frequency ceiling $S^\zeta$ for the rest, as explained at the end of Part V. The total $R^2$ mass of the squares above our starting Gowers threshold is at most
$$
 O\big(S^2 \exp(J^C-L^{1/20})\big).
$$
Use the trivial $O(L)$ norm on those squares and $L^{-A-1}$ on the remainder. This proves (U) subject to the stated inputs and reductions.
