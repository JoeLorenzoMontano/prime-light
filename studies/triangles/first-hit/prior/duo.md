# The two-point configuration at a radius smaller by a power

**Research draft for independent checking.** This argument uses classical theorems about Hecke $L$-functions. The moving-window and local bilinear estimates are derived below. The claim concerns the first two points only and is separate from the conjectured logarithmic radius. No claim of priority is intended.

## 1. Claim and normalization

Let $\delta=\sqrt{-3}$, $\mathcal R=\mathbb Z[\delta]$, $\mathcal O=\mathbb Z[(1+\delta)/2]$, $N(w)=|w|^2$ and $\rho=\pi/(3\sqrt3)$. Use the positive representation $H=c+d\delta$ of a prime $h=N(H)\equiv1\bmod 6$ in $S^2<h\le4S^2$. Write $L=\log S$. For a fixed $0<\eta<1/4$ take $R=S^{1-\eta}$ and $B_R=\{Z=a+b\delta:0<a\le R,\ |b|\le R\}$ in $\mathcal R$. Let $n_R=|B_R|$. Count $X_R(h)$ starts in this box for which the two readings
$$
 N(\delta H+Z),\qquad N(\delta H-Z)
$$
are distinct primes above seven different from $h$. Put
$$
 t_p=\frac{p^2}{|(\mathcal O/p\mathcal O)^\times|},\quad
 v_p=p^{-2}\#\{z\bmod p\mathcal R:p\nmid N(\delta+z)N(\delta-z)\},\quad
 C_2=\rho^{-2}\prod_p t_p^2 v_p .
$$

The conclusion of the argument is that for any fixed $A>0$, except on a proportion $O_{\eta,A}(L^{-A})$ of these prime scales,
$$
 X_R(h)=\frac{n_R}{(\log(3h))^2}\left(C_2+O_{\eta,A}(L^{-A})\right). \tag{1}
$$
In particular for every $\epsilon>0$, almost all such scales admit a genuine two-prime start of radius at most $h^{3/8+\epsilon}$. Choose $1-\eta$ strictly between $3/4$ and $\min(1,3/4+2\epsilon)$. The conjectured median radius is of order $\log h$.

Here $v_2=1/2$ because the two norms have the same parity and $v_3=2/3$ because the real coordinate must be nonzero modulo 3. At split primes $p>3$ the two forbidden residues in each component are different, giving $v_p=(1-2/p)^2$. At inert primes $p>3$ there are two prohibited field elements, giving $v_p=1-2/p^2$. Thus the factors are positive and $1+O(p^{-2})$ for $p>3$.

The special feature is the relation $w_++w_-=2\delta H$ for $w_\pm=\delta H\pm Z$. This is an additive convolution of two functions on the lattice. A uniform bound for **linear** exponential sums in small regions will control its error for most target centers. Restricting the centers to prime scales costs just a logarithm in this estimate. Six and ten simultaneous tests do not have this two-function structure.

## 2. Local Fourier estimate

Use coordinates in the integral basis of $\mathcal O$, Lebesgue measure with fundamental cell volume one, and $e(u)=\exp(2\pi i u)$. Let $w_0$ have size comparable to $S$ and let $g$ be a fixed smooth compactly supported function of two real coordinates. Put $g_R(w)=g((w-w_0)/R)$. Use $\Lambda_K(w)$ for the ideal von Mangoldt function evaluated at $(w)$ and set it to zero at zero. For $Q=L^B$ write
$$
 W(w)=\rho^{-1}\prod_{p\le Q} t_p\ \mathbf 1_{\gcd(Nw,\prod_{p\le Q}p)=1}.
$$
For every fixed $D>0$, with $B$ sufficiently large depending on $D$, uniformly in the center and $\alpha\in\mathbb R^2/\mathbb Z^2$,
$$
 \left|\sum_{w\in\mathcal O} g_R(w)e(\alpha\cdot w)(\Lambda_K(w)-W(w))\right|
 \ll_{D,\eta,g}R^2 L^{-D}. \tag{2}
$$
The proof occupies Sections 3 through 6. The major arcs here are larger than the usual inverse box width. They comprise
$$
 \alpha=b/q+\beta,\quad 1\le q\le L^B,\quad
 |\beta|\le L^B S/R^2,\qquad b\in\mathbb Z^2. \tag{3}
$$
Take the rational vector with least common denominator $q$. Coordinates of lifts are understood modulo one.

## 3. True prime weight outside (3)

Write $M_u$ for the real matrix of multiplication by $u$ in the integral basis. For $u\in\mathcal O$ its entries are integers, its determinant is $N(u)$, and its two singular values are comparable to $|u|$. For $\gamma\ne0$ the real-linear map $u\mapsto M_u^{\mathsf T}\gamma$ likewise has both singular values comparable to $|\gamma|$.

We use the following elementary observation. Suppose at least $J^2 L^{-C}$ lattice vectors $u$ in $|u|\ll J$ satisfy $\|M_u^{\mathsf T}\alpha\|_{\mathbb T^2}\le \xi$, where $1\le J\ll S$ and $\xi\le S^{-c}$ for fixed $c>0$. Suppose also at least one such vector is nonzero. Then
$$
 \alpha=b/q+\beta,\qquad q\le L^{O_C(1)},\qquad |\beta|\le L^{O_C(1)}\xi/J .
$$
Indeed two such points lie within $L^{O_C(1)}$ of each other by packing, or for a set of size one its nonzero member has that size. Inverting the integer matrix of the difference or member gives a rational approximation of denominator $q\le L^{O_C(1)}$ and error $|\beta|\ll\xi$. If $\beta\ne0$, the image $M_u^{\mathsf T}q\beta$ has spacing $\gg q|\beta|$, size $\ll Jq|\beta|$, and must lie within $q\xi$ of a lattice point. Hence the count is
$$
 \ll (1+Jq|\beta|)^2(1+\xi/|\beta|)^2 .
$$
On taking square roots and dividing by $J$, the terms $q|\beta|+q\xi$ are negligible and the desired bound follows, including bounded $J$.

Use the following identity for ideal convolution. Subscript $s$ restricts to ideals with generator of size at most $S^{1/4}$ and $l$ to the complement, $\boldsymbol1$ is constant one and $\mu$ is the ideal Möbius function.
$$
 \Lambda=\Lambda_s+\mu_s*\log N-\mu_s*\Lambda_s*\boldsymbol1
                 +\mu_l*(\Lambda_l*\boldsymbol1).
$$
This follows from $\boldsymbol1*\Lambda=\log N$ and $\mu*\boldsymbol1$ being the convolution identity. The first term vanishes on our support for large $S$. Every ideal is principal and products can be summed over element pairs $uv=w$ with a factor $1/6$ for units. In dyadic ranges $|u|\asymp M,\ |v|\asymp P$, we have $MP\asymp S$. All coefficients on each side have square sum $\ll M^2 L^{O(1)}$ or $\ll P^2 L^{O(1)}$, since the truncated convolutions against $\Lambda$ or $\mu_s*\Lambda_s$ here are bounded in magnitude by $\log N$ on the relevant ideals. There are $O(L^2)$ ranges. Smooth dyadic partitions may be used.

For the second and third terms, take the short variable to be $|u|\ll S^{1/2}$ and sum the smooth or log-weighted $v$ variable first. The support has diameter $O(R/M)$, and finite differencing in one coordinate gives an upper bound
$$
 \ll L(R/M)^2(1+(R/M)\|M_u^{\mathsf T}\alpha\|_{\mathbb T^2})^{-1}.
$$
This follows by shifting by one in the coordinate with maximal frequency distance. Derivatives of the smooth weight there cost $O(M/R)$ times the log bound. If a range contributes $\gg R^2L^{-D-3}$, Cauchy–Schwarz with the coefficient square sum forces $\gg M^2L^{-O_D(1)}$ nonzero $u$ with distance $\le L^{O_D(1)}M/R$. Namely discard the tail above this threshold with a sufficiently large log power, then use the square sum on the remainder. The observation gives width $L^{O_D(1)}/R$, within (3).

For the last term $M,P\gg S^{1/4}$, $M,P\ll S^{3/4}$. Use Cauchy–Schwarz in $u$, keeping only a smooth nonnegative dyadic majorant in the expanded square. The support and lower cutoff on $u$ can be included in its coefficient before Cauchy–Schwarz. Two inner variables $v,v'$ in this square must differ by $d$ of size $\ll J=R/M$. The remaining smooth $u$ sum is bounded by
$$
 \ll I^2(1+I\|M_d^{\mathsf T}\alpha\|_{\mathbb T^2})^{-1},\qquad I=R/P.
$$
Both $I$ and $J$ exceed a fixed positive power of $S$ by $\eta<1/4$. For each $d$ the sum of the absolute coefficient products in $v,v'$ is at most $P^2 L^{O(1)}$ by Cauchy–Schwarz. Thus the squared contribution of the range is at most
$$
 \ll M^2P^2 I^2 L^{O(1)}
       \sum_{|d|\ll J}(1+I\|M_d^{\mathsf T}\alpha\|_{\mathbb T^2})^{-1}.
$$
Since $M^2P^2 I^2J^2=R^4$, a large contribution would require $\gg J^2L^{-O_D(1)}$ differences with distance $\le L^{O_D(1)}/I$. The zero difference alone is insufficient. The observation gives width $L^{O_D(1)}/(IJ)\ll L^{O_D(1)}S/R^2$. Choosing $B$ sufficiently large establishes the required minor-arc bound for $\Lambda_K$.

## 4. An estimate for zeros in a moving frequency window

The explicit formula below needs control over angular frequency $m$ and height $t$ in a window with side $U$, which may be displaced from zero by as much as $U^2$. Take $U=S^{\eta'}$ for a fixed $\eta<\eta'<1/4$.

Fix a finite character $\chi$ of $(\mathcal O/q\mathcal O)^\times$ for $q\le L^B$, and let $\chi_*$ be its inducing primitive character of ideal conductor $\mathfrak f$. For integers $m$ satisfying $\chi(u)e^{im\arg u}=1$ for the six units $u$, use the primitive Hecke character
$$
 \psi_m((w))=\chi_*(w)e^{im\arg w}
$$
on ideals coprime to $\mathfrak f$, zero on the remaining ideals. The finite conductor is independent of the compatible $m$ since the unit condition is unchanged on passage to $\chi_*$. Put $L_m(s)=L(s,\psi_m)$. The symbols $m$ in this section are angular indices.

### Analytic inputs

We use the following facts for the fixed imaginary quadratic field.

* The classical Hecke functional equation for the primitive character has completed factor proportional to $A_{\mathfrak f}^s\Gamma(s+|m|/2)$, with $A_{\mathfrak f}=\sqrt{3N\mathfrak f}/(2\pi)$. There is a simple pole at 1 only for the trivial character. See [Hecke theory in the imaginary quadratic case, Theorem 0.1.3.4](https://math.mit.edu/~hao_peng/Hecke_L_Imaginary_Quadratic.pdf#page=5). We use its usual analytic continuation, finite-order property and smooth explicit formula.
* We use the zero-free region of [Coleman, Theorem 2](https://doi.org/10.1112/S0025579300013000) and the Siegel bound for a real finite character as stated in [Khale, O'Kuhn, Panidapu, Sun and Zhang, Theorem 2.5 and Lemma 3.1](https://arxiv.org/pdf/2008.09677#page=10). In the present range $N\mathfrak f\le L^{2B}$, $|m|+|t|\ll S^2$, all nontrivial zeros $\sigma+it$ satisfy
$$
 1-\sigma\gg_B L^{-3/4}. \tag{4}
$$
Indeed the Coleman denominator for large archimedean parameter is bounded by a constant times the larger of $\log(3N\mathfrak f)$ and $(\log V)^{2/3}(\log\log V)^{1/3}$, with $V$ comparable to $3+|t|+|m|$. The usual logarithmic zero-free region suffices for bounded archimedean parameters. For the possible exceptional real zero use $1-\sigma\gg_\epsilon(N\mathfrak f)^{-\epsilon}$ with $2B\epsilon<3/4$. The compatible angular indices, in an integral basis of archimedean character types modulo the finite character group, change by at most a bounded factor. In fact the allowed angular exponents for the modulus form a subgroup of the integers containing 6, so its positive generator divides 6. For uniformity in the conductor see also Khale et al., §3.4. The constant in (4) need not be effective.

For clarity, the standard unit-interval zero count used below is $O(\log(3N\mathfrak f(3+|m|+|t|)^2))$. One obtains it by Jensen's formula in a fixed disk about $2+it$ after multiplying out the possible pole. The Euler product bounds the modulus below at the center, and the functional equation, Stirling's formula and the three-lines principle give polynomial growth on a larger fixed disk. This also yields the usual logarithmic derivative bound away from zeros by the local partial fraction expansion. These facts justify the contour shifts with rapidly decreasing transforms below.

### Density bound

For any rectangle $\mathcal D$ with $m,t$ intervals of lengths $O(U)$ and center of size $O(U^2)$, write $N_{\mathcal D}(\sigma)$ for the total number of nontrivial zeros $\beta+it$ with $\beta\ge\sigma$, $(m,t)\in\mathcal D$, counting multiplicity and using the fixed $\chi$ above. We show, with constants uniform for our moduli,
$$
 N_{\mathcal D}(\sigma)\ll_B L^{O_B(1)}U^{8(1-\sigma)}
 \qquad(1/2\le\sigma\le 1). \tag{5}
$$

First, for coefficients supported on integral ideals with norms $n\asymp P$, we have the large sieve inequality
$$
 \sum_{m}\int_{(m,t)\in\mathcal D}
 \left|\sum_{\mathfrak a} a_{\mathfrak a}\psi_m(\mathfrak a)n^{-it}\right|^2dt
 \ll (U^2+P)\sum |a_{\mathfrak a}|^2 . \tag{6}
$$
Choose one generator per ideal and absorb the finite part in the coefficients. Extend to all integer $m$ using those generators. Majorize each interval by a translated nonnegative Schwartz weight of width $O(U)$ with compactly supported Fourier transform, for instance by scaling the squared modulus of a Schwartz function nonzero near zero with compact Fourier support. Upon expansion, Fourier inversion and Poisson summation bound each pair kernel by $O(U^2)$ and restrict both the angular difference modulo $2\pi$ and the log norm difference to $O(1/U)$. All partners of one generator lie in a disk of radius $O(\sqrt P/U)$, hence there are $O(1+P/U^2)$ of them. The row and column bounds give (6). The same estimate holds with conjugate characters, with either sign of $t$ and after translating the intervals arbitrarily.

We also need the second moment
$$
 \sum_m\int_{(m,t)\in\mathcal D}|L_m(1/2+it)|^2dt
 \ll_B U^2 L^{O_B(1)}. \tag{7}
$$
Here are details to avoid a loss by a fixed power of $U$. Write $s=1/2+it$, $X=U^2$. Integrate $L_m(s+w)X^w\Gamma(w/2)/2$ on $\Re w=2$ with factor $1/(2\pi i)$, then move to $-1$. The original integral is the Dirichlet series at $s$ weighted by $\exp(-(n/X)^2)$. Its $L^2(\mathcal D)$ norm is $O(U L^{O(1)})$ by dyadic use of (6), since $\sum_{n\asymp P}1/n\ll1$ when counted over ideals. The residues give $L_m(s)$ and, only for the trivial character, a term of size $O(X^{1/2} e^{-c|t|})$ with the same acceptable norm.

In the remaining integral apply the functional equation and expand the dual series at $1-s-w$. For $w=-d+iv$ with $1/L\le d\le1$ the factor multiplying that series in the functional equation has magnitude
$$
 \ll (A_{\mathfrak f}(2+|m|+|t+v|))^{2d}
$$
by the gamma quotient, interpreting the bound with an absolute constant for bounded parameters. For the finitely many terms $n\le X$ move the contour to $-1/L$. There are no poles in this shift since the numerator gamma argument has positive real part and $\Gamma(w/2)$ has no pole in the open strip. The factor including $X^w$ there is $\ll_B L^{O(1)}(1+|v|)^2$. The dual polynomial has $L^2$ norm $O(U L^{O(1)})$ by (6) and dyadic summation. The remaining gamma integral costs at most a log power, including the vicinity of $v=0$. On $n\asymp P>X$ keep $d=1$. The norm of the polynomial is $O((U+\sqrt P)/P)$ by (6), while the functional equation and $X^w$ cost $\ll_B U^2 L^{O_B(1)}(1+|v|)^2$. Integrating against the exponentially decreasing gamma factor and summing over $P>X$ proves (7). Shifts $t\mapsto t+v$ in (6) are harmless since it is independent of the window's center.

Now take $3/4\le\sigma<1$. Below $3/4$ the unit-interval count alone gives (5). Put $Y=U^4$ and
$$
 M_m(s)=\sum_{N\mathfrak a\le X}\mu(\mathfrak a)\psi_m(\mathfrak a)(N\mathfrak a)^{-s}.
$$
For a zero $\omega=\beta+i\tau$ being counted, use Mellin inversion on $L_m(\omega+w)M_m(\omega+w)\Gamma(w)Y^w$. The possible pole at $w=0$ is removed by the zero. For the trivial character first set aside $|\tau|\le L^2$, giving only $O(L^3)$ zeros. Its pole term at larger heights is negligible by gamma decay. Move from $\Re w=2$ to $1/2-\beta$. The coefficients $b(\mathfrak a)=\sum_{\mathfrak d\mid\mathfrak a,\,N\mathfrak d\le X}\mu(\mathfrak d)$ vanish for $1<n\le X$, while the unit term is $\exp(-1/Y)$. Consequently one of the following holds.
$$
 \left|\sum_{X<n\le YL^2} b(\mathfrak a)\psi_m(\mathfrak a)n^{-\omega}e^{-n/Y}\right|\gg 1,
 \tag{8}
$$
or
$$
 Y^{\sigma-1/2}\ll
 \int_{|v|\le L^2}|L_m(1/2+i(\tau+v))M_m(1/2+i(\tau+v))|e^{-c|v|}\,dv .
 \tag{9}
$$
The discarded tails are negligible by exponential decay, polynomial growth and the elementary divisor bound. The vertical lines used for (9) stay a fixed distance from gamma poles.

Summing (9) over zeros costs a log power by the unit-interval count and exponential kernel. Enlarge the $t$ interval by $L^2$ on each side. Cauchy–Schwarz, (7) and (6) applied to $M_m$ give at most
$$
 L^{O_B(1)} U^2Y^{1/2-\sigma}=L^{O_B(1)}U^{4(1-\sigma)}
$$
zeros of this type. For (8), split into dyadic intervals $P<n\le2P$. In each use partial summation to remove $n^{-(\beta-\sigma)}$, at cost of a maximum over initial segments and a constant. The maximal version of (6) costs only $O(L^2)$ extra since any initial segment is a union of $O(L)$ binary subintervals and the subintervals on one level are disjoint. Sampling at ordinates $\tau$ also costs only log powers. For each subinterval polynomial $F(t)$ use $|F(\tau)|^2\ll\int_{\tau-1}^{\tau+1}(|F|^2+|F'|^2)dt$, then the unit-interval count and (6) with coefficients multiplied by at most $\log(2P)$ for the derivative. Finally $\sum_{n\asymp P}|b(\mathfrak a)|^2\ll P L^{O(1)}$ by bounding the square of the ideal divisor function by the fourfold divisor function and summing by convolution. Thus (8) accounts for at most
$$
 L^{O_B(1)}\max_{X\le P\le YL^2}(U^2+P)P^{1-2\sigma}
 \ll L^{O_B(1)} U^{8(1-\sigma)}
$$
zeros. This proves (5) independently of any preexisting density theorem for moving windows.


## 5. Major arcs for the true prime weight

Suppose (3) holds. Write
$$
 \kappa(b/q)=\frac{1}{|(\mathcal O/q\mathcal O)^\times|}\sum_{z\in(\mathcal O/q\mathcal O)^\times}e(b\cdot z/q)
$$
with value 1 at $q=1$. Put $f(w)=g_R(w)e(\beta\cdot w)$. For every fixed $E$ the true prime sum equals
$$
 \rho^{-1}\kappa(b/q)\int_{\mathbb R^2}f(w)\,dw+O_{B,E}(R^2L^{-E}).\tag{10}
$$
Constants may also depend on $\eta,\eta',g$ and the fixed comparison bounds on $|w_0|/S$.

On nonunits modulo $q$ the von Mangoldt weight has total $O_B(L^3)$ in the region, since only powers of prime ideals above divisors of $q$ can contribute, each with six generators. Expand the rational exponential on the units in finite multiplicative characters $\chi$. There are at most $q^2$ coefficients, all bounded by one. The principal coefficient is $\kappa(b/q)$. Extending each character back to its primitive finite part changes its weighted sum by the same negligible type of error.

In polar coordinates $w=\sqrt x\,e^{i\theta}$ in the physical plane define
$$
 F_m(s)=\frac1{2\pi}\int_0^{2\pi}\int_0^\infty
 f(\sqrt x\, e^{i\theta}) e^{-im\theta}x^{s-1}\,dx\,d\theta.
$$
Fourier and Mellin inversion followed by summation over the six associates eliminate precisely the incompatible $m$. For each $\chi$ its weighted sum becomes
$$
 6\sum_{m\ {\rm compatible}}\frac1{2\pi i}
 \int_{\Re s=2}-\frac{L_m'}{L_m}(s)F_m(s)\,ds.\tag{11}
$$
The series converges absolutely before shifting by smoothness. The pole at $s=1$ contributes only for $m=0$ and trivial finite part. Its contribution is $6F_0(1)=\rho^{-1}\int f(w)\,dw$ since the physical cell area is $\sqrt3/2$.

Write $D_0=S/R=S^\eta$. There exist real $m_0,t_0$ of magnitude $\ll L^B D_0^2$ such that for $-1/4\le\sigma\le2$ and every fixed $J$,
$$
 |F_m(\sigma+it)|\ll_{B,J} R^2 S^{2\sigma-2}
 \left(1+\frac{|m-m_0|+|t-t_0|}{D_0 L^B}\right)^{-J}.\tag{12}
$$
In $(\log x,\theta)$ coordinates the support has side $O(D_0^{-1})$, using a local angular lift. Subtract the constant and linear Taylor terms of $2\pi\beta\cdot w$ at $w_0$. The coefficients in the angular and log coordinates give $m_0$ and $-t_0$ respectively. The remainder has gradient $O(L^B D_0)$ since all positive derivatives of the original phase are $O(L^B D_0^2)$. Its derivatives of order $j\ge2$ are $O_j(L^B D_0^2)$. These bounds and the smooth cutoff yield (12) by integration by parts. This is why the spectral window's displacement can exceed its width.

Shift (11) to $\Re s=-1/4$. Choose horizontal truncations away from zeros using the unit-interval count for each fixed $m$, then pass to the limit by (12). On the new vertical line the functional equation and absolute convergence on the reflected line bound the logarithmic derivative by $O(\log(3N\mathfrak f(3+|m|+|t|)^2))$. The line integral and possible trivial zero at zero contribute $O(R^2 S^{-2}U^2L^{O_B(1)})$. For nontrivial zeros outside $|m-m_0|,|t-t_0|\le U$ the cost is $O(R^2 S^{-2})$ by (12) and the unit-interval count, choosing $J$ sufficiently large depending on $\eta'-\eta$. Indeed $D_0L^B/U$ saves a fixed power. Inside the rectangle the zeros with real part below $1/2$ cost $O(R^2 S^{-1} U^2 L^{O_B(1)})$. For the others split the real parts into intervals of length $1/L$. By (4), (5) and (12), after dividing by $R^2$ their contribution is at most a log power times
$$
 \sup_{1/2\le\sigma\le1-c_B L^{-3/4}}
 S^{-2(1-\sigma)}U^{8(1-\sigma)}
 \le\exp\big(-c_B(2-8\eta')L^{1/4}\big).
$$
This beats any inverse log power even after summing over all finite characters and proves (10).

## 6. Model at all frequencies

Put $J=\lceil(\log L)^2\rceil$. Expand the indicator in $W$ by inclusion and exclusion through order $J-1$ in failing primes. The absolute error is bounded by the sum of $J$-fold intersection indicators times the prefactor, which is $O_B((\log L)^2)$ by Mertens' bound. There are at most $(J+1)Q^J=S^{o(1)}$ terms through order $J$, with coordinate periods $\le Q^J=S^{o(1)}$. For a function bounded by one of coordinate period $d$ on a square of side comparable to $R$ the complete mean incurs an absolute sum error $O(dR+d^2)$ by tiling. The sum of complete means at order $J$ is at most
$$
 \frac{(\sum_{p\le Q}(1-t_p^{-1}))^J}{J!}
 \le\frac{(O(\log\log Q))^J}{J!},
$$
smaller than any inverse power of $L$. Applying this to a square containing the support proves a negligible absolute error in the smoothed sum at every frequency.

On (3) tile for each retained term with the rational exponential included, of period $\le qQ^J$. Since $\|\nabla f\|_\infty\ll R^{-1}+L^B S/R^2$, replacing $f$ on each tile by its integral average costs $O(R^2S^{-c})$ in total for some $c>0$. This uses $\eta<1/4$ and the subpower number and size of periods. Undo truncation on complete residues with the preceding error estimate. The complete mean of the model times the rational exponential is $\rho^{-1}\kappa(b/q)$. Indeed $q\le Q$ ensures all primes dividing $q$ are tested, and complete residues conditioned on survival are uniform on units modulo $q$. The total survival density cancels the product in the prefactor. Thus (10) holds for the model as well.

Off (3) expand retained terms in additive Fourier series of their respective periods. There are $S^{o(1)}$ frequencies counting repetitions, with individual coefficients $\le L^{O(1)}$. A character of frequency $\alpha-\nu$ summed with $g_R$ gives $\ll_{J'} R^2(1+R\|\alpha-\nu\|_{\mathbb T^2})^{-J'}$ for any fixed $J'$ by repeated summation by parts. Only rational vectors $\nu$ within $R^{-1/2}$ of $\alpha$ need be considered. There is at most one distinct such vector because all denominators are $\le Q^J$. If $\|\alpha-\nu\|>L^B S/R^2$, the same decay suffices since $S/R=S^\eta$.

Otherwise the least denominator $q$ of $\nu$ exceeds $Q$ and is squarefree, with prime factors at most $Q$. The combined coefficient is the complete mean against $e(\nu\cdot w)$ up to the negligible truncation error on complete residues. By the Chinese remainder theorem it is $\rho^{-1}\kappa(\nu)$, in the sense of the definition in Section 5. At each $p\mid q$ the character is nontrivial. Summing over all residues and subtracting the nonunits bounds the normalized unit sum by $O(1/p)$, using $O(p)$ nonunits and $\gg p^2$ units. Thus $\kappa(\nu)\ll q^{-1/2}$ by absorbing finitely many small primes in the constant. Taking $B>2D+4$ as well as satisfying Section 3 gives (2).


## 7. Returning to the two-point count

Partition the possible steps $H$ into $O(S^2/R^2)$ squares of side $R$ in the coordinate plane. For one square use $w_0$ equal to $\delta$ times its center. Choose a smooth bump $g_R$ equal to 1 at all potential $w_\pm$ in this square with $Z\in B_R$, of fixed enlarged compact support after rescaling. Write $F=g_R\Lambda_K$ and $G=g_RW$. With Fourier transforms on the additive lattice,
$$
 \|\widehat F-\widehat G\|_\infty\ll R^2 L^{-D},
 \qquad \|\widehat F\|_2+\|\widehat G\|_2\ll RL.
$$
The second inequality is Parseval and the pointwise bounds. The finitely supported function $\varphi(u)=\mathbf1_{\{u\in2B_R\}}$ on $\mathcal O$, using $2B_R=\{2Z:Z\in B_R\}$, has $\|\widehat\varphi\|_1\ll L^2$. The transform factors into interval sums in the two character coordinates corresponding to $2$ and $2\delta$. The resulting integer torus map has nonzero determinant and preserves normalized Haar measure.

For a target $T$ consider
$$
 E(T)=\sum_{x+y=T}\varphi(x-y)\big(F(x)F(y)-G(x)G(y)\big).
$$
Insert the Fourier integral for $\varphi$. For each frequency one has a difference of convolutions of oppositely modulated factors. Telescope and use Parseval with the preceding supremum and square-mean bounds. Integration gives $\|E\|_{\ell^2(T)}\ll R^3 L^{3-D}$. At $T=2\delta H$ the condition $x-y=2Z$ gives exactly $x=w_+,y=w_-$. By Cauchy–Schwarz over the $O(R^2)$ steps in the square, the sum of absolute errors there is $\ll R^4 L^{3-D}$. Summing over all squares and dividing by $n_R$ and by the $\asymp S^2/L$ prime scales from the fixed-modulus prime number theorem gives mean absolute error $\ll L^{4-D}$. This is arbitrarily small in inverse powers of $L$.

For each eligible $H$, the average over $Z\in B_R$ of $W(\delta H+Z)W(\delta H-Z)$ is
$$
 \rho^{-2}\prod_{p\le Q} t_p^2 v_p+O_{E,B}(L^{-E})
 =C_2+O_{E,B}(L^{-E}+Q^{-1}).
$$
Indeed $h>Q$ makes multiplication by $H$ invertible modulo $p\mathcal R$, reducing both tests to those for $v_p$. Apply the same truncation and tiling as in Section 6 with failed fractions $1-v_p=O(1/p)$. Choosing $D>2A+4$ and $E,B$ sufficiently large and using Markov's inequality yields the asserted precision for the weighted average outside the stated exceptional set.

Finally all norms are $3h+O(SR)>h>7$ eventually. Prime ideal powers whose norms are not rational primes have at most $O(S\log S)$ generators of size $O(S)$, by counting rational prime powers of exponent at least two, the at most two prime ideals over each rational prime, and six units. The maps from $Z$ are injective, so discarded terms cost $O(S L^3/n_R)$ in the average. Equality of the two norms is the line $\Re(\overline{\delta H}Z)=0$ and costs $O(R L^2/n_R)$. On the remaining contributing points the log weights have product $(\log(3h))^2(1+O(R/(SL)))$. These errors are all smaller than every inverse power of $L$, giving (1) subject to the analytic inputs.

## 8. Boundary of the argument

The $3/8$ in the exponent of $h$ arises twice in this proof. In Section 3 both short lengths must grow by a power with the chosen cutoffs. In Section 5 we require $8\eta'<2$ to sum the estimated zero contribution. An improvement of only one step need not change (1). The main structural limitation is Section 7. Allowing extra factors depending jointly on $w_+$ and $w_-$ destroys the simple convolution estimate. For example, the next row uses $5Z+r\delta H=((5+r)w_++(r-5)w_-)/2$, so the additional prime tests depend on both endpoints even after fixing a square of centers. The estimate (2) does not give Fourier control of arbitrary products of these additional tests. No inference about the six- or ten-prime count at a power or logarithmic radius is made from (1).
