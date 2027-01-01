# Moving the probes without losing the prime decision

We ask how well a finite set of **physical offsets along one simulated ring** can mimic an average over directions on a sphere in four coordinates. The sphere comes from multiplying four fields. It does not imply an extra spatial dimension in the laboratory.

## 1. A ring with no arithmetic data in its spectrum

Choose the boundary condition $u(\theta+2\pi)=-u(\theta)$ and the operator $(-\partial_\theta^2-1/4)/2$. The two modes $\exp(\pm i(k+1/2)\theta)$ have common frequency

$$
T_k=\frac{(k+1/2)^2-1/4}{2}=\frac{k(k+1)}2,\qquad k=0,1,\ldots
$$

This follows by differentiation. The boundary condition, equal excitation of all retained modes, complex field access and quadratic dispersion are model assumptions. A conventional optical ring does not automatically provide them. Pairing the two modes with equal amplitudes gives a field at angle $2x$

$$
A(x,z)=\sum_{k=0}^K\cos((2k+1)x)z^{T_k},\qquad z=e^{-it}.
$$

At $x=0$ the coefficient of $z^j$ in $A(0,z)^4$ counts ordered sums of four triangular numbers, including zero. Provided $T_{K+1}>j$, this is $\sigma(2j+1)$, the sum of the positive divisors, by [Legendre's formula, reproduced by Subramaniam and Treviño on page 2](https://campus.lakeforest.edu/trevino/triangular2.pdf#page=2). The product uses complex amplitudes. Four independent intensity readings would lose information needed for this operation.

For odd $n=2j+1\ge3$, a prime has $\sigma(n)=n+1$. Every composite has a proper divisor of size at least $\sqrt n$, so $\sigma(n)\ge n+1+\sqrt n$. Prime squares attain equality. The [Lean proof](lean/README.md) covers these arithmetic statements and a sharper bound for the other composites.

## 2. Why symmetry helps

Fix a shape $a$ with $\sum_i a_i^2=4$. Place the four probes at angles $2\delta a_i$. Their root mean square distance from zero in angular coordinates is $2\delta$. The readout is

$$
C_j(a)=[z^j]\prod_{i=1}^4 A(\delta a_i,z).
$$

For each contributing quartet let $s_i=2k_i+1$. Then $\sum_i s_i^2=8j+4=4n$, so $u=s/(2\sqrt n)$ is a unit vector. The product of the four cosines equals the average cosine of a signed sum. Summing over **ordered** quartets also lets us average over all permutations of the four coordinates without changing $C_j$. Repeated coordinates cause no bias because every point of a group orbit has the same multiplicity. Thus each quartet after this symmetrization contributes

$$
\mathbb E_b\cos(RX),\qquad X=b\cdot u/2,\qquad R=4\delta\sqrt n,
$$

where $b$ is a uniformly signed and permuted copy of $a$ and $|X|\le1$. Mixtures of shapes mean a weighted average of their final readings. The sign and permutation averages arise from the product and the complete sums. There is no requirement to place hundreds of sensors.

If $b$ were uniform on the full radius-2 sphere, the answer would be independent of $u$. Its projection has odd moments zero and even moments $(1/2)_k/(2)_k$ of order $2k$, from the spherical moment formula in [the companion proof](geometry384/README.md). Hence the common reference is

$$
F(R)=\sum_{k\ge0}\frac{(-R^2/4)^k}{k!(k+1)!}.
$$

## 3. Exact layouts

Write $t_i=a_i^2$, $p_j=\sum_i t_i^j$. The leading error terms cancel when the orbit moments match the sphere. The following lists are exact specifications. Each row uses the positive square roots of the four roots of its polynomial.

| Layout | Polynomial | Weight in its readout | Degree matched |
|---|---|---:|---:|
| Together | $(t-1)^4$ | 1 | 3 |
| Balanced | $24t^4-96t^3+96t^2-32t+3$ | 1 | 7 |
| Pair A | $80t^4-320t^3+400t^2-160t+17$ | 8/13 | 11 jointly |
| Pair B | $150t^4-600t^3+360t^2-40t+1$ | 5/13 | 11 jointly |

The [exact checker](design.py) isolates the roots by sign intervals and evaluates power sums by Newton's identities. For degree 7, sign and permutation averaging reduces the tests to the radius, $p_2=8$ and $p_3=20$. No single orbit can be exact at degree 8, since $(p_2-8)^2$ would vanish there while its sphere average is $32/5$.

For degree 11 the additional tests are the means of $p_4,p_2^2,p_5,p_2p_3$, respectively $56,352/5,168,192$. These suffice by symmetry and $p_1=4$. For example, the two values of $p_2$ are $6,56/5$, so averaging them to 8 forces weights $8/13,5/13$. Other choices of layouts exist. The [two-orbit theorem](geometry384/README.md) classifies them, proves degree 12 impossible within this family, and finds a 384-point variant. That alternate geometry is separate from the 768-point pair in our numerical sweeps. Degree optimality concerns integration of arbitrary polynomials, not optimal performance for every individual shell of integer points.

## 4. A uniform decision guarantee

Suppose the layout matches all polynomials through degree $m-1$, with $m=4,8,12$ respectively. Interpolate $g(x)=\cos(Rx)$ at the $m$ roots of the first-kind Chebyshev polynomial $T_m$. Since $T_m(\cos\theta)=\cos(m\theta)$ and its leading coefficient is $2^{m-1}$, the monic product of the node differences is bounded by $2^{1-m}$ on $[-1,1]$. The interpolation remainder is bounded by $R^m 2^{1-m}/m!$, because the $m$th derivative has magnitude at most $R^m$. The layout and sphere averages agree on the interpolant. Each incurs at most one such remainder, so

$$
\left|\frac{C_j}{\sigma(n)}-F(R)\right|\le E_m(R)=\frac{R^m}{2^{m-2}m!}.
$$

When $F>0$, report prime if $C_j/F<n+1+\sqrt n/2$. It suffices that

$$
E_m(R)<F(R)\frac{\sqrt n}{2(n+1)+\sqrt n}.
$$

Indeed, on a composite the smallest allowed signal is at least $(F-E_m)(n+1+\sqrt n)$, and on a prime the largest is $(F+E_m)(n+1)$. The strict inequality separates both from the threshold.

Fix $N=1{,}000{,}001$, $\delta=R_{\max}/(4\sqrt N)$. On $[0,3.7]$, $F$ is decreasing. To see this, put $u=R^2/4$. The series for $-4F'(R)/R$ is bounded below by $1-u/3+u^2/24-u^3/360$ by the alternating tail. This cubic decreases and stays positive through $u=3.7^2/4$. Since the fraction on the right also decreases with $n>1$, it suffices to check the upper endpoint. Replacing $\sqrt N$ by 1000 in the fraction lowers it. Summing $F$ through $k=9$ gives a rational lower bound. [design.py](design.py) checks the resulting strict inequalities in exact arithmetic.

| Layout | $R_{\max}$ | Lower bound on $F$ rounded down | Error bound rounded up |
|---|---:|---:|---:|
| Balanced | 2 | 0.57672480 | 0.000099207 |
| Two layouts | 3.7 | 0.02909945 | 0.000013421 |

These guarantee the prime decision for **every** odd input in range in the mathematical model. Rounding to the exact divisor sum requires a smaller error. The zero rounded-sum errors at 3.7 are an empirical result. The proof assumes exact mode amplitudes, positions and arithmetic. Separate phase or gain budgets cannot simply be combined with these limits.

## 5. Earlier bounds retained for reproducibility

The first sweep also used a midpoint computed from the balanced layout. Its moments of orders 2, 4 and 6 are $1/4,1/8,5/64$ for every unit direction. Alternating Taylor bounds on cosine and $X^8\le X^6$ yield

$$
L=1-R^2/8+R^4/192-R^6/9216,\qquad H=L+R^8/516096.
$$

Then $L\sigma(n)\le C_j\le H\sigma(n)$. The split was halfway between $H(n+1)$ and $L(n+1+\sqrt n)$ at $R_{\max}=2$. We also applied this same threshold to the coincident layout for comparison, without claiming its guarantee there.

For coincident probes a separate enclosure for $R<\pi$ is $L=\cos(R/2)$ and $H=\cos(R/4)^4$. Indeed the product has four arguments whose squared sum is $R^2/4$. The function $\log\cos\sqrt x$ is concave there, since $\tan y/y$ increases on $(0,\pi/2)$. The minimum of the sum occurs at a simplex vertex and the maximum at equal arguments. The endpoint search in [run.py](run.py) compares these sufficient intervals. The main comparison always uses the same $F$-based decision for all layouts.
