# Two nearly balanced composite readings on the original grid

**Analytic proof draft for review.** The [earlier endpoint estimate](endpoint.md) bounds the chance of losing a candidate by a quantity linear in the change in the cutoff exponent. Here we obtain a **product of two widths** for failures at distinct centers, even in the same candidate. This gives a quadratic error for a correction to the entire first-hit distribution. There is no extra averaging variable. The frequency of reaching the nearly final screen remains unknown.

## 1. The statement

Use the [original search](../README.md#definition-and-conjecture) at any fixed depth, $k=4q+2$, $L=\log S^2$, $R=\lfloor tL^{k/2}\rfloor$, $0<t\le T$ with $T$ fixed. The uniform prime scale $h$ in $(S^2,4S^2]$ is $N(H)$ with $H=c+d\delta$, $c,d>0$, $\delta=\sqrt{-3}$. A reading is the norm $n=N(E)$ of $E=mZ+r\delta H$ at $Z=a+b\delta$. Throughout this box $S^2<n<144S^2$ eventually.

Take all starts with the required distinctness, size and step exclusions whose readings have no prime factor at most $n^{1/3}$, separately for each reading. A composite surviving this test is $n=pp'$ with $p\le p'$ prime. Give it the mark $s=\log p/\log n\in(1/3,1/2]$. A prime has no mark. Group positions by their **center** $X=mZ/r$. If two surviving positions share a center they have identical readings. Indeed $a>0$ fixes the sign of $r$ from the center, and the magnitudes 1 and 3 cannot mix, since $3\nmid a$ is necessary. Count a marked center only once.

Let $P(I,J)$ count ordered pairs of **distinct** marked centers in the entire box with respective marks in intervals $I,J\subset[1/3,1/2]$. They need not come from different starts. We claim, uniformly in the intervals,

$$
 \boxed{\mathbb E P(I,J)\ll_{q,T} t^2
       \big(|I|+S^{-1/100}\big)\big(|J|+S^{-1/100}\big).} \tag{1}
$$

Open or closed ends make no difference to the bound. It allows prime squares. In particular the same upper bound applies after any stricter screen. In the iterated limit of growing shells followed by shrinking widths, having two distinct marks in the last $\epsilon$ costs $O_{q,T}(t^2\epsilon^2)$. We do not discard the small additive terms for arbitrary widths at finite $S$.

## 2. Fix one divisor and change variables

For an upper bound sum over one start or two ordered distinct starts, choosing two positions with different centers. Retain one reading per distinct center including both chosen ones, for a total of $M$. Take $\Delta,W(\Delta)$ as in [the exceptional-prime bound](../prior/RADIUS.md#3-uniform-bounds-on-exceptional-prime-factors) with a sufficiently large constant in $W$. In particular $1\le\Delta\le L^{O_q(1)}$, including differences with the zero center for the prime step.

Write $w_1,w_2$ for the two widths. Treat the case where the first smaller factor $p$ is at most the second smaller factor $p_2$, interchanging the labels for the other case. In the Euclidean ring $\mathcal O=\mathbb Z[(1+\delta)/2]$, a split prime factor of a norm lifts to a divisor of that prime norm. Inert primes can divide a surviving composite only if its norm is a square of that prime. In that case the entire element is the prime times a unit. There are $O(S)$ such elements per position, each fixing $H$. Even summing over all $O_q(R^2+R^4)$ tuples and dividing by $\asymp S^2/L$ scales costs $O_{q,T}(t^2 L^{2k+1}/S)$, within (1). The ramified prime is too small.

For split factors choose a fixed generator $\pi$ of either ideal over $p$ and write

$$
 E_1=\pi u,\qquad E_2=xy,\qquad N(x)=p_2,\qquad
 A=r_1m_2 Z_2-r_2m_1 Z_1\ne0.
$$

Here $Z_1=Z_2$ is allowed. We have
$r_1xy-r_2\pi u=A$. Since $p>S^{2/3}$ exceeds every prime divisor of $N(A)$ for large $S$, this forces

$$
 xy\equiv A/r_1\ne0 \pmod{\pi}. \tag{2}
$$

Each pair $x,y$ determines at most one step by $H=(xy-m_2 Z_2)/(r_2\delta)$. We may ignore the step's integrality, sector and primality except for necessary local tests. Keeping both $x,y$ variable is important. Fixing both small prime ideals instead would leave very little room for sieving near the endpoint.

Split $p_2$ into dyadic blocks $[P,2P)$. Set $X=\sqrt P$, $Y=S/X$ for the two **lengths** in this calculation. Then $|x|\asymp X$, $|y|\asymp Y$, $XY=S$, and $X,Y\gg\sqrt p$, since $p\le p_2\le12S$. In particular both lengths are $\gg S^{1/3}$. We will bound the contribution per fixed $\pi$ and block.

## 3. Distribution in small residue classes

Use smooth nonnegative bumps majorizing a box in each of $x,y$ of respective side lengths $U,V$ with $U\le X,V\le Y$. Use coordinates in the basis $1,\omega=(1+\delta)/2$ and translates and dilates of a fixed compactly supported smooth bump. Put $d_0=\lfloor S^{1/200}\rfloor$ and suppose $U,V\gg S^{1/3-1/100}$. Let $A_x,A_y$ denote the two integrals in these coordinates. For any specified residue classes of $x,y$ modulo an integer $l\le d_0^2$, the weighted count satisfying (2) is

$$
 \frac{p-1}{p^2}\frac{A_x A_y}{l^4}
       +O\left(p^{-5/4}X^2Y^2\right), \tag{3}
$$

uniformly in box locations.

Here is a proof. Write $e_p(t)=\exp(2\pi i t/p)$. For $a\in\mathbb F_p$ let $F(a)$ denote the sum of the first bump over the prescribed class modulo $l$, twisted by $e_p(a x)$ using reduction modulo $\pi$. Define $G(b)$ for the second. By completion in the two field variables, the answer is

$$
 p^{-2}\sum_{a,b\in\mathbb F_p}F(a)G(b)
 \sum_{v\in\mathbb F_p^\times}e_p(-av-b(A/r_1)/v).
$$

The inner sum is $p-1$ at $(0,0)$ and $O(p^{3/4})$ elsewhere. For completeness, one frequency zero gives $-1$. For two nonzero frequencies use the [classical elementary Kloosterman bound](https://sites.math.rutgers.edu/~chanillo/kloosterman-sums-notes.pdf). Indeed, by orthogonality the sum of fourth powers of the absolute values over both frequencies equals $p^2$ times the number of two ordered nonzero pairs having equal sums and equal reciprocal sums. For nonzero sum the two equalities determine the product and allow at most two orderings of the second pair. Sum zero gives $(p-1)^2$ possibilities. The fourth moment is at most $3p^4$. Scaling $v$ gives at least $p-1$ frequency pairs with the same value as any one pair with both entries nonzero.

At zero frequency, Poisson summation gives $F(0)=A_x/l^2+O_N((U/l)^{-N})$ for any fixed $N$, and similarly for $G(0)$. Translations are harmless. The error here fits (3) since $U/l,V/l$ grow by a fixed power. To see the needed bound at the remaining frequencies, write $b_0$ for the image of $\omega$ modulo $\pi$, so $b_0^2-b_0+1=0$ in the field. Poisson summation and rapid decay give

$$
 |F(a)|\ll (U/l)^2\sum_{z\in\mathbb Z^2}
 \big(1+(U/l)|z-(la/p)(1,b_0)|\big)^{-5}.
$$

As $a$ varies, the points in this sum are separated by $\gg 1/\sqrt p$. In fact $p$ times any nonzero difference is an integer vector $(s,t)$ with $s^2-st+t^2$ a positive multiple of $p$. No points repeat since $p\nmid l$. Counting in disks gives $\sum_a|F(a)|\ll (U/l)^2+p\ll X^2$ and likewise $\sum_b|G(b)|\ll Y^2$. Substitution proves (3).

## 4. Sieve the remaining variables

Use the [elementary upper sieve square](../prior/RADIUS.md#4-step-counts-for-a-fixed-tuple) over regular split rational primes $\ell\le d_0$ not dividing $\Delta$, removing a sufficiently large fixed initial segment. In either field coordinate modulo $\ell$, require $x,y\ne0$. Also require unit values for $u$, the step and the $M-2$ other retained readings. All are necessary since $x,y,u$ have large prime norms and the other norms have passed their small-prime tests. In these congruences $u=(r_1xy-A)/(r_2\pi)$ is well defined because $\ell\ne p$. The step and all remaining elements can likewise be read from $xy$.

Besides zero there are exactly $M$ excluded values for $xy$ in this coordinate. They are the images under the second reading of the roots of the first reading, the step and all other retained readings. The cleared differences in $\Delta$ give their distinctness and nonvanishing. Thus the permitted fraction over both coordinates together is

$$
 1-\alpha_\ell=\big[(1-1/\ell)(1-(M+1)/\ell)\big]^2 .
$$

The sieve dimension is $\kappa=M+2$. To detail the bound, write $I_\ell$ for the forbidden indicator and use
$g_\ell=(\alpha_\ell-I_\ell)/(1-\alpha_\ell)$ and $w_\ell=\alpha_\ell/(1-\alpha_\ell)$, extended by products to squarefree integers supported on these primes. Then $|g_\ell|\le1$ and the complete mean of $g_d g_e$ vanishes unless $d=e$, when it equals $w_d$. For $G_0=\sum_{d\le d_0}w_d$ on this support we have

$$
 G_0\gg_q L^{M+2}/W(\Delta).
$$

Indeed restrict to primes at most $d_0^{1/(8\kappa)}$. With independent inclusion probability $\alpha_\ell\le2\kappa/\ell$, the expected log product is at most half $\log d_0$ for large $S$. At least half the expansion of $\prod(1-\alpha_\ell)^{-1}$ remains. The split-prime reciprocal sum as in the linked sieve gives the asserted power, with $W$ covering the missing factors.

Majorize by $(\sum_{d\le d_0}g_d/G_0)^2$, which equals one on every survivor. In each cross term apply (3) over the at most $l^4$ residue pairs modulo $l=[d,e]$. The zero frequencies give only the diagonal terms after summation. There are at most $d_0^2$ cross terms, $l\le d_0^2$, and $G_0\ge1$. The resulting bound per pair of boxes is

$$
 \ll_q \frac{U^2V^2 W(\Delta)}{p L^{M+2}}
        + d_0^{10}p^{-5/4}X^2Y^2 . \tag{4}
$$

## 5. Keep both narrow widths

Write $\sigma=S^{-1/100}$, $h_i=\min(1,L(w_i+\sigma))$ and $h_0=\min(h_1,h_2)$. In the normalized variables $x/X,y/Y$, the allowed region lies in fixed compact annuli. We can cover it by
$O(h_1h_2 h_0^{-4})$ coordinate boxes of side comparable to $h_0$, taking a sufficiently small fixed factor to stay in slightly enlarged compact annuli bounded away from zero.

For the volume justification put $a=\log N(x), b=\log N(y)$ in this paragraph. Each varies by $O(1)$ on the block. We have
$\log N(E_1)=a+b+2\log|r_1/r_2|+O_{q,T}(L^{k/2}/S)$,
since $E_1=(r_1xy-A)/r_2$. The first mark therefore restricts $a+b$ to an interval of length $O(h_1)$, using $\log p\asymp L$ and both marks at least $1/3$. The second mark $a/(a+b)$ restricts $a$ at each given $a+b$ to length $O(h_2)$. Thickening by one box changes $a,b$ by $O(h_0)$ and the ratio by $O(h_0/L)$, which preserves these bounds. Polar coordinates in the two normalized annuli have bounded volume density in the log radii and angles, proving the covering claim by a mesh of disjoint cells.

Use (4) with $U\asymp h_0X,V\asymp h_0Y$. The error divided by $h_0^4 X^2Y^2/p$ is

$$
 \ll S^{10/200-1/6+4/100},
$$

a negative power, so it is absorbed even with the logarithmic saving. The total for this fixed $\pi$ and dyadic block is consequently
$\ll h_1h_2 S^2W(\Delta)/(p L^{M+2})$.

The possible $p_2$ belong to $O(1+Lw_2)$ dyadic blocks, since $S^2<n_2<144S^2$. Likewise the sum of $1/p$ over the possible primes in the first slot is $O((1+Lw_1)/L)$ by the elementary prime-counting upper bound on each block. There are at most two choices of ideal above $p$. Divide by $\asymp S^2/L$ prime scales. The bound per tuple is

$$
 \ll \frac{W(\Delta)}{L^M}
 \prod_{i=1}^2 (w_i+1/L)h_i
 \ll \frac{W(\Delta)}{L^M}(w_1+\sigma)(w_2+\sigma).
$$

This also covers the reversed ordering. The [configuration count and weight average](../prior/RADIUS.md#2-a-bound-for-multiple-successes) give $\sum W(\Delta)\ll R^{2b}$ for $b$ connected components of starts sharing centers, with $M\ge kb$. Only $b=1,2$ occur. Thus the sum after the factor $L^{-M}$ is $O_{q,T}(t^2)$. Together with the inert exception this proves (1).

## 6. Two consequences for the distribution of failures

For any fixed screen at exponent at least $1/3$, count only marks that remain. A pair of distinct centers whose marks differ by at most $v\in[0,1/6]$ belongs to two equal or adjacent cells of a partition of mesh $v+\sigma$. Cover by $O(1/(v+\sigma))$ pairs of intervals of that length. Equation (1) bounds the expected number of such pairs by $O_{q,T}(t^2(v+\sigma))$. In particular distinct centers do not create simultaneous deaths with positive limiting probability. A **shared** center can still delete several rows at once.

The [first-radius application](../endpoint/README.md) corrects the search by inspecting just its first surviving row. The [finite checks](../checks/check_two_marks.py) cover the field calculation, sieve factors and deletion formulas. [Recorded output](../checks/check_two_marks.txt). These checks do not certify the analytic estimates.
