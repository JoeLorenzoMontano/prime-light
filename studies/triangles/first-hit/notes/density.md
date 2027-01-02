# Counting zeros with a fixed finite character

This part supplies the bound for the averaged prime estimate. The exponent agrees with the worst exponent in the two-dimensional specialization of [Khale, O'Kuhn, Panidapu, Sun and Zhang, Lemma 3.3](https://arxiv.org/pdf/2008.09677#page=18). We allow a polynomial loss in the modulus. We give details to handle a finite character nontrivial on units and angular indices in a translated progression.

## 1. Family and target

Work in $\mathcal O=\mathbb Z[(1+\sqrt{-3})/2]$. Set $L=\log S$, $T=S^\tau$ for fixed $0<\tau<1$ and $2\le Q\le\exp(L^{1/10})$. For a fixed primitive character $\chi$ of ideal conductor $\mathfrak f$ with $N\mathfrak f\le Q^2$, use integers $m$ satisfying $\chi(u)\exp(im\arg u)=1$ on all six units. Write
$$
 \psi_m((w))=\chi(w)\exp(im\arg w),\qquad L_m(s)=L(s,\psi_m),
$$
using zero on nonunits modulo $\mathfrak f$. All ideals are principal. Compatibility makes this definition independent of the generator. The primitive finite conductor is unchanged with $m$.

Let $N_\chi(\sigma,T)$ count nontrivial zeros $\beta+i\gamma$ with multiplicity for $|m|,|\gamma|\le T$, $\beta\ge\sigma$. Write $\mathcal B$ for a factor $Q^{O(1)}L^{O(1)}$ whose powers may change. We claim
$$
 N_\chi(\sigma,T)\ll \mathcal B T^{5(1-\sigma)}
 \qquad (1/2\le\sigma\le1). \tag{D1}
$$
Use the Hecke functional equation with completed factor $A^s\Gamma(s+|m|/2)$, $A=\sqrt{3N\mathfrak f}/(2\pi)$, the unit-interval zero count $O(L)$ for each $m$ in this range and polynomial growth on fixed strips. The analytic inputs and unit-interval argument are in the [earlier pair note, §4](../prior/duo.md). See also [the imaginary quadratic functional equation](https://math.mit.edu/~hao_peng/Hecke_L_Imaginary_Quadratic.pdf#page=5).

## 2. Two mean square estimates

For coefficients on ideals $\mathfrak a$ with $n=N\mathfrak a\asymp P$, put $F_m(t)=\sum a_{\mathfrak a}\psi_m(\mathfrak a)n^{-it}$. In any square of side $O(T)$ in $(m,t)$,
$$
 \sum_m\int |F_m(t)|^2dt\ll (T^2+P)\sum |a_{\mathfrak a}|^2. \tag{D2}
$$
Absorb $\chi$ into the coefficients using chosen generators. Extend to all integer $m$ and majorize the intervals by nonnegative smooth weights on scale $T$ with compact Fourier support after rescaling. One can square the modulus of a band-limited Schwartz function nonzero near zero. Fourier inversion and Poisson summation restrict the angular and log-norm differences to $O(1/T)$ modulo the angular period. Each generator has $O(1+P/T^2)$ possible partners by lattice spacing, and the kernel is $O(T^2)$.

For a list of $M$ sample points in a square of side $V$ with $1\le V\le 3T$, all with compatible $m$, suppose at most $O(L)$ points occur for each $m$ in any unit interval of $t$. For $P\le S^{O(1)}$ we have
$$
 \sum_{\rm list}|F_m(t)|^2\ll L^{O(1)}(P+MV)\sum |a_{\mathfrak a}|^2. \tag{D3}
$$
Absorb the finite part as above, dualize and enlarge the sum over ideals to all ideals with a nonnegative smooth majorant $b(n/P)$ supported on a fixed compact subinterval of $(0,\infty)$. The Gram matrix entries are
$$
 \sum_{\mathfrak a} b(n/P)e^{i(m-m')\arg w_{\mathfrak a}} n^{-i(t-t')}.
$$
Here $w_{\mathfrak a}$ is any generator. The difference $m-m'$ is a multiple of six, so the angular character is unramified. Mellin inversion gives the integral of $\widehat b(s)P^s$ times its Hecke function at $s+i(t-t')$. Move to $\Re s=-1/L$. There is a pole only for $m=m'$, with contribution $\ll P(1+|t-t'|)^{-2}$. On the new line the reflected series is $O(L)$ by absolute convergence, and the gamma quotient costs $\ll (2+|m-m'|+|t-t'|+|\Im s|)^{1+2/L}$. Rapid decay gives $O(VL^{O(1)})$ per entry for the integral. The pole terms have row sum $O(PL)$ by the occupancy bound. This proves (D3), also for a common translation of all heights.

Both bounds allow maxima over initial segments of the norm interval with log-power loss for polynomial $P$. Split an initial segment into $O(L)$ binary subintervals, use Cauchy–Schwarz and sum over the disjoint intervals at each level, setting coefficients outside an interval to zero. For (D2) we can also sample instead of integrating with a log-power loss under the same occupancy condition. Bound each square value by a constant times the integral of $|F|^2+|F'|^2$ on its unit neighborhood. Derivatives cost a log power.

## 3. A fourth moment

On $|m|,|t|\le 2T$ we claim
$$
 \sum_m\int |L_m(1/2+it)|^4dt \ll \mathcal B T^2. \tag{D4}
$$
Put $s=1/2+it$ and $X_0=T^2$. Integrate $L_m(s+w)^2 X_0^w\Gamma(w/2)/2$ on $\Re w=2$ with measure $dw/(2\pi i)$, and shift to $-1$. The original integral is the series with ideal divisor coefficients $d_2(\mathfrak a)$ weighted by $\exp(-(n/X_0)^2)$. Its joint $L^2$ norm is $O(TL^{O(1)})$ by (D2) on dyadic intervals. Here $\sum_{n\asymp P} d_2(\mathfrak a)^2\ll P\log^3(2P)$ by $d_2^2\le d_4$ and elementary convolution. The residues give $L_m(s)^2$ and, for the trivial character alone, a double-pole contribution bounded by $O(TL^{O(1)}e^{-c|t|})$ for some $c>0$.

Expand the reflected series on $\Re w=-1$. For $w=-d+iv$, $1/L\le d\le1$, the squared functional-equation multiplier has size at most
$$
 O\left((Q(2+|m|+|t+v|))^{4d}\right).
$$
For the finite sum $n\le X_0$ move to $d=1/L$. No pole is crossed since the numerator gamma argument has positive real part. Including $X_0^w$, the factor is $\ll\mathcal B(1+|v|)^4$. The norm of the dual polynomial at each $v$ is $O(TL^{O(1)})$ by (D2), also valid for conjugates. The integral of the remaining gamma factor with this polynomial weight costs at most a log power. For $n\asymp P>X_0$ stay at $d=1$. The factor including $X_0^w$ costs $O(Q^4 T^2(1+|v|)^4)$, while the norm of the polynomial is $\ll(T+\sqrt P)P^{-1}\log^{O(1)}(2P)$. Summing dyadically and integrating gives norm $O(\mathcal B T)$, as required.

## 4. Detecting zeros

Write $\Delta=1-\sigma$. For $\sigma\le3/5$ the unit-interval count suffices. Otherwise set $Y=T^{5/2}$, and $X=T^2$ for $\sigma\le4/5$ or $X=T^{3/2}$ for $\sigma>4/5$. Define the ideal Möbius polynomial
$$
 M_m(s)=\sum_{n\le X}\mu(\mathfrak a)\psi_m(\mathfrak a)n^{-s}.
$$
For a zero $\omega=\beta+i\gamma$ under consideration, shift the Mellin integral of $L_m(\omega+w)M_m(\omega+w)\Gamma(w)Y^w$ from $\Re w=2$ to $1/2-\beta$. The zero removes the pole at zero. For the trivial character set aside the $O(L^3)$ zeros at heights at most $L^2$ in absolute value. At larger heights its pole contribution is negligible. The unit coefficient contributes $e^{-1/Y}$ and other coefficients vanish up to $X$. Exponential decay permits truncation at $n=YL^2$ and $|\Im w|=L^2$, since all other factors grow at most polynomially. Thus each remaining zero satisfies at least one of
$$
 \left|\sum_{X<n\le YL^2} b(\mathfrak a)\psi_m(\mathfrak a)n^{-\omega}e^{-n/Y}\right|\gg1,
 \quad b(\mathfrak a)=\sum_{\mathfrak d\mid\mathfrak a,\,N\mathfrak d\le X}\mu(\mathfrak d), \tag{D5}
$$
$$
 Y^{\sigma-1/2}\ll\int_{|v|\le L^2}
 |(L_m M_m)(1/2+i(\gamma+v))|e^{-c|v|}\,dv. \tag{D6}
$$
The gamma factor on the shifted line stays uniformly away from its poles.

For (D5) select a witnessing dyadic range $P<n\le 2P$, $X\le P\le YL^2$, with lower bound $\gg1/L$. Remove $n^{-(\beta-\sigma)}$ by partial summation and take the maximum over initial segments. The squared coefficient norm is $\ll P^{1-2\sigma}L^{O(1)}$ by the divisor estimate. For $\sigma\le4/5$ the sampled (D2) gives at most
$$
 L^{O(1)}(T^2+P)P^{1-2\sigma}\ll L^{O(1)}T^{5\Delta}
$$
zeros per range. For $\sigma>4/5$ subdivide into squares of side $V=\min(T,P^{2\sigma-1}/L^{C})$ with $C$ sufficiently large. If one square contains $M$ witnesses then (D3) yields
$$
 M\ll L^{O(1)}(P+MV)P^{1-2\sigma}.
$$
Absorb the second term. Covering the full square costs $O((1+T/V)^2)$ and hence the count is at most
$$
 L^{O(1)}(P^{2-2\sigma}+T^2P^{4-6\sigma})\ll L^{O(1)}T^{5\Delta}.
$$
The second term is largest at $P=X$ and has exponent $-1+9\Delta\le5\Delta$. Summation costs only one further log factor.

For the $N$ witnesses to (D6) use Hölder with exponents $4,2,4$ on the list of zeros times the weighted $v$ interval. The fourth moment of $L_m$ costs $\mathcal B T^2$ by (D4) because the exponential kernels sum to $O(L)$ for each angular index. For $\sigma\le4/5$ the second moment of $M_m$ costs $T^2 L^{O(1)}$ by the same observation and (D2). Thus
$$
 N\ll \mathcal B T^2 Y^{(2-4\sigma)/3}
 =\mathcal B T^{(1+10\Delta)/3}\le\mathcal B T^{5\Delta}.
$$
For $\sigma>4/5$ use (D3) on the translated list for each $v$ and dyadically for $M_m$. Its second moment costs $L^{O(1)}(X+NT)$. Consequently
$$
 N^{3/4}Y^{\sigma-1/2}\ll \mathcal B T^{1/2}(X+NT)^{1/2}.
$$
Considering which term dominates gives
$$
 N\ll\mathcal B\left(T^{2/3}X^{2/3}Y^{(2-4\sigma)/3}
                    +T^4Y^{2-4\sigma}\right).
$$
The two powers of $T$ are $10\Delta/3$ and $-1+10\Delta$, both at most $5\Delta$ in this range. This completes (D1).
