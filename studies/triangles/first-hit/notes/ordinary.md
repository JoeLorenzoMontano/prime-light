# What can the original zeros see on a ten-reading row?

**Analytic draft for review.** There are two different questions. The [classical explicit formula](https://www.math.kth.se/math/GRU/2008.2009/SF2724/primenumbers.pdf#page=17) suggests how to recover arithmetic information using more zeros as the input grows. A fixed collection of low tones faces a geometric limitation when we average over mirror pairs. Neither argument estimates the probability of finding a complete row.

Here $\Lambda(n)=\log p$ for a prime power $n=p^e$, $e\ge1$, and zero otherwise.

## 1. A finite formula for individual coefficients

Let $D$ be a large integer, $A\ge 1$ fixed, $M=\lceil A\rceil+3$,
$B=\log D$, $K=\lceil(A+3)B\rceil$ and
$U=2\pi M D+B^2$. For each $2\le d\le D$, put
$H=\pi d\lfloor D/d\rfloor$. Let $Y$ be the sum of $2M$ independent
uniform variables on $[-H,H]$. Write

$$
 G_d(z)=d^z\frac{\sqrt\pi}{B}
          \mathbb E\exp((z+iY)^2/(4B^2)),\qquad
 W_D(d)=G_d(1)-\sum_{|\Im\rho|\le U}G_d(\rho)
              -\sum_{j=1}^K G_d(-2j).
$$

The middle sum uses the nontrivial zeros of the ordinary Riemann zeta
function with multiplicities, without assuming RH. Uniformly in $d$,

$$
 W_D(d)=\Lambda(d)+O_A(D^{-A}).                                     \tag{1}
$$

**Proof.** With $v=\log(x/d)$, $G_d$ is the Mellin transform of
$g_d(x)=e^{-B^2v^2}(\sin(Hv)/(Hv))^{2M}$, continued at $x=d$ by one.
For an integer $m=d+h$ with $0<|h|\le d/2$, $H h/d$ is an integral
multiple of $\pi$. Taylor expansion and the trivial sine bound give

$$
 \left|\frac{\sin(H\log(m/d))}{H\log(m/d)}\right|
 \ll \min\left(\frac{|h|}{d},\frac{d}{D|h|}\right)\ll D^{-1/2}
$$

since $\pi D/2\le H\le\pi D$. Farther away the ratio is $O(D^{-1})$.
The sum of $\log m\,e^{-B^2\log^2(m/d)}$ over positive integers is
$O(D\log D)$, by dyadic blocks above $2d$ and direct counting below.
Thus $\sum_m\Lambda(m)g_d(m)=\Lambda(d)+O_M(D^{1-M}\log D)$.

Integrate $-(\zeta'/\zeta)(z)G_d(z)$ on $\Re z=2$, divided by $2\pi i$.
Absolute convergence gives this smoothed sum. Move to $\Re z=-2K-1$,
crossing the pole at one, all nontrivial zeros and the indicated trivial
zeros. For each fixed $D$ one may go to infinity through heights with
$\zeta'/\zeta=O(\log^2 |t|)$ in $-1\le\Re z\le 2$, using the
[local zero count and logarithmic derivative expansion](https://people.math.harvard.edu/archive/213b_spring_05/borel_caratheodory.pdf#page=3)
to stay at distance $\gg1/\log |t|$ from all zero ordinates.
The functional equation and Stirling's estimate give
$O(\log(2+K+|t|))$ farther left on these horizontal edges and on the
negative odd vertical line. On that vertical line, integrating each
shifted Gaussian before averaging bounds the remaining integral by

$$
 \ll d^{-2K-1}e^{(2K+1)^2/(4B^2)}\log(2+K+MD+B)
 \ll_A D^{-A}.
$$

For $|t|>U$ and $0\le\sigma\le1$,
$|G_d(\sigma+it)|\ll(D/B)\exp(-(|t|-2\pi M D)^2/(4B^2))$.
There are $O(\log(2+|t|))$ zeros per unit interval, so the omitted sum
is $O_M(D\log D\,e^{-B^2/8})$. These three errors give (1).
This bound assumes exact values of the displayed transform and zeros.

## 2. Counting rows from the coefficients

Use the [original search](../README.md#definition-and-conjecture) with fixed depth $q$ and $k=4q+2$, $L=2\log S$, and $R\le C L^{k/2}$ for fixed $C$. Set $D=\lceil144S^2\rceil$. All readings are at most $D$ for sufficiently large $S$ by the triangle inequality, since their square roots are bounded by $2\cdot5^q R+6\sqrt3 S$. For $2\le v\le D$ define

$$
 J_D(v)=
 \begin{cases}
 0 & v=a^b\text{ for integers } a,b\ge 2,\\
 W_D(v)/\log v & \text{otherwise}.
 \end{cases}
$$

This removes the higher prime powers. Equation (1) gives $J_D(v)=\mathbf1_{v\text{ prime}}+O_A(D^{-A})$ uniformly. For each scale, keep the geometric starts with distinct readings greater than seven and different from the scale. Let $X$ count the genuine rows among them. For fixed $j$, sum over ordered tuples of $j$ distinct retained starts. Telescoping the product of $kj$ bounded factors gives

$$
 \sum_{(z_1,\ldots,z_j)}\prod_{\ell=1}^j\prod_{v\text{ in row }z_\ell}J_D(v)
 = (X)_j + O_{A,C,q,j}(L^{kj}D^{-A}).
$$

Indeed there are $O_{C,q}(L^k)$ possible starts. Here $(X)_j=X(X-1)\cdots(X-j+1)$. This estimate passes to the average over the eligible prime scales. The cases $j=1,2$ recover counts of hits and ordered pairs, respectively. It is a representation of the problem. It still requires heights of order $S^2$ in this construction and a joint estimate to give the limiting law.

The [small numerical example](../tones/small.py) takes $D=50$ and $A=1$. It uses the stored positive ordinates through $U$ with real part $1/2$, adds their conjugates and includes both the pole and trivial zeros. It integrates directly on the log axis. The [observed discrepancy](../tones/small.txt) is a floating-point comparison with exact arithmetic labels, without certified quadrature or zero error bounds. The proof above uses all actual zeros up to the indicated height, including their real parts.

## 3. What a mirror pair cancels

Write $\delta=\sqrt{-3}$, $H=c+d\delta$, $h=|H|^2$ and $Z=a+b\delta$. For one pair with $m,r>0$ put

$$
 n_\pm=|mZ\pm r\delta H|^2,\qquad n_0=3r^2h,\qquad z=\frac{mZ}{r\delta H}.
$$

The mean of the two values is exactly $n_0+m^2|Z|^2$. All the terms linear in the displacement cancel. [Lean checks this identity and the sum of the ten readings](../../lean/Mirror.lean). The rest of this section is a real-variable argument.

Suppose $|z|\le1/2$. The two log displacements satisfy

$$
 u_\pm=\log(n_\pm/n_0)=2\log|1\pm z|,\qquad
 |u_\pm|\le4|z|,\qquad
 |u_++u_-|=2|\log|1-z^2||\le (8/3)|z|^2.
$$

These inequalities use $|\log|1+w||\le-\log(1-|w|)\le |w|/(1-|w|)$. For a real mixture $f(x)=\sum_\gamma a_\gamma\cos(\gamma x+\phi_\gamma)$ with $\sum|a_\gamma|\le1$ and $|\gamma|\le G$, the first two derivatives are bounded by $G$ and $G^2$. Taylor expansion at $\log n_0$ gives

$$
 \left|\frac{f(\log n_+)+f(\log n_-)}2-f(\log n_0)\right|
 \le (4G/3+8G^2)|z|^2.
$$

For ten readings, three pairs have $r=1$ and two have $r=3$. Thus the score averaged over a row differs from

$$
 \frac{6 f(\log(3h))+4 f(\log(27h))}{10}
$$

by $O((G+G^2)R^2/S^2)$ uniformly when $R/S$ is sufficiently small, since $|Z|\le2R$. At the conjectured radius, if $G=o(S/R)$, the difference between scores of **any two rows at the same scale** tends to zero. A rule requiring a fixed positive score separation therefore cannot distinguish them eventually.

This leaves open the possibility of useful ranks from small differences. The [finite test](../tones/README.md) uses $R/S=215519/262144$, too large to assume the small-displacement condition uniformly. The asymptotic bound cannot explain its observed win rate by itself.
