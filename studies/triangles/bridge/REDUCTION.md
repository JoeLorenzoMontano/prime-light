# The fixed-map estimate from one Gowers norm bound

We derive equation (3) of *Prime patterns at almost every prime scale* directly from the full-box case of [W. Kai, Corollary 9.2, p. 37](https://arxiv.org/pdf/2306.16983v5#page=37). This estimate is the sole analytic input taken from the [v5 preprint](https://arxiv.org/abs/2306.16983v5). The argument below supplies the passage to several forms and the evaluation of the finite sieve. It uses neither Appendix D nor Proposition 5.2 of that paper. The Gowers norm estimate itself remains an external input.

## 1. Statement and notation

Let $\delta=\sqrt{-3}$, $K=\mathbb Q(\delta)$, $\mathcal O=\mathbb Z[(1+\delta)/2]$ and $N(z)=z\bar z$. Write

$$
\rho=\operatorname*{Res}_{s=1}\zeta_K(s),\qquad
t_p=\frac{p^2}{|(\mathcal O/p\mathcal O)^\times|}.
$$

Here $p$ always denotes a rational prime. The weight $\Lambda_K(z)$ equals $\log|\mathcal O/\mathfrak p|$ when $(z)=\mathfrak p^a$ for a nonzero prime ideal $\mathfrak p$ and $a\ge1$. It vanishes otherwise, including at zero.

Fix $t\ge2$ integral linear maps $\psi_i\colon\mathbb Z^n\to\mathcal O$. Assume $\psi_i(\ker\psi_j)$ has finite index in $\mathcal O$ for each ordered pair $i\ne j$. Put

$$
g_p=\Pr_{x\in(\mathbb Z/p\mathbb Z)^n}
 \left[p\mid\prod_{i=1}^t N(\psi_i(x))\right],\qquad
\beta_p=t_p^t(1-g_p).
$$

All finite averages and probabilities are uniform. For each fixed $D>1$, uniformly over convex $\Omega\subset[-X,X]^n$, we claim

$$
\sum_{x\in\Omega\cap\mathbb Z^n}\prod_{i=1}^t\Lambda_K(\psi_i(x))
=\frac{\operatorname{vol}(\Omega)}{\rho^t}\prod_p\beta_p
+O_{\psi,D}\!\left(X^n(\log X)^{-D}\right).
\tag{A}
$$

Volume uses the input coordinates. The subscript $\psi$ includes the fixed maps, $n,t$ and the field. No lower bound on volume or inradius is needed.

## 2. The one analytic estimate

Use a fixed norm-length compatible integral basis of $\mathcal O$ as in [Kai, §3, pp. 11–12](https://arxiv.org/pdf/2306.16983v5#page=11). Concretely, with $\eta=(1+\delta)/2$, we have

$$
|u+v\eta|^2=u^2+uv+v^2\asymp\max(|u|,|v|)^2.
$$

Thus $(1,\eta)$ satisfies the required comparison for the unit ideal with a field-dependent constant. In this basis $a+b\delta$ has coordinates $(a-b,2b)$. This index-two image is already accounted for by the maps.

Choose a fixed $C\ge1$ large enough that all the images of $[-X,X]^n\cap\mathbb Z^n$ lie in the coordinate cube $B_M=[-M,M]^2\cap\mathbb Z^2$, with $M=\lceil CX\rceil$. Set

$$
Q=\exp((\log M)^{1/10}),\qquad P(Q)=\prod_{p<Q}p,\qquad
w_Q(z)=\rho^{-1}\left(\prod_{p<Q}t_p\right)
\mathbf 1_{\gcd(N(z),P(Q))=1}.
$$

This choice satisfies $\exp((\log M)^{1/100})<Q<\exp((\log M)^{1/3})$ for large $M$, the range in [Kai, §1.2.2, p. 5](https://arxiv.org/pdf/2306.16983v5#page=5). The two weights are those in [Kai, §5 and Definition 5.1, p. 16](https://arxiv.org/pdf/2306.16983v5#page=16) with fractional ideal $\mathcal O$. Indeed multiplication by $z$ has determinant $N(z)$ in an integral basis. Its reduction modulo $p$ is invertible exactly when $z$ is a unit modulo $p\mathcal O$. The Chinese remainder theorem gives

$$
\frac{P(Q)^2}{|(\mathcal O/P(Q)\mathcal O)^\times|}=\prod_{p<Q}t_p .
$$

For a finite nonempty subset $B$ of an abelian group, use [Kai, Definition 2.1, pp. 6–7](https://arxiv.org/pdf/2306.16983v5#page=6). For $r\ge2$ put

$$
\|f\|_{U^r(B)}^{2^r}
=\mathbb E_{y,h_1,\ldots,h_r}
\prod_{\omega\in\{0,1\}^r}
\mathcal C^{|\omega|} f(y+\omega\cdot h),
$$

where $\mathcal C$ is complex conjugation, $|\omega|=\sum_j\omega_j$, and the average runs over all tuples in the ambient group whose vertices $y+\omega\cdot h$ all belong to $B$. When $B$ is the entire finite group this average is unrestricted.

Apply [Corollary 9.2](https://arxiv.org/pdf/2306.16983v5#page=37) with ideal $\mathcal O$, degree two, $s=t-1$, box parameter $M$ and the whole cube. For every fixed $E>1$ it gives

$$
\|\Lambda_K-w_Q\|_{U^t(B_M)}\ll_{t,K,E}(\log M)^{-E}.
\tag{B}
$$

We record elementary size bounds. The ring $\mathcal O/p\mathcal O$ is the quotient of $\mathbb F_p[Y]$ by $Y^2-Y+1$. According to its factorization the proportion of units is $(1-1/p)^2$, $1-1/p^2$ or $1-1/p$. Hence $1\le t_p\le(1-1/p)^{-2}$. With $\sigma=1+1/\log Q$,

$$
\sum_{p<Q}\frac1p
\le e\sum_{p<Q}p^{-\sigma}
\le e\log\zeta(\sigma)\le e\log(1+\log Q).
$$

The middle inequality follows by expanding the finite Euler product and the last by integral comparison. Since $-\log(1-1/p)=1/p+O(p^{-2})$, the product of $t_p$ for $p<Q$ is $O((1+\log Q)^{2e})=O(\log X)$. Also $N(z)\ll M^2$ on the cube. Consequently $w_Q$, $\Lambda_K$ and their difference are all bounded there in absolute value by $L=C_1\log X$ for a fixed sufficiently large $C_1$.

## 3. A finite group estimate

For each pair $i\ne j$ the joint map $(\psi_i,\psi_j)$ has rank four over $\mathbb Q$. Indeed $\psi_j$ has rank two, and $\psi_i$ has rank two on its kernel. For each unordered pair choose one nonzero $4\times4$ minor of the joint matrix. Let $\Delta$ be the product of their absolute values. Take

$$
q=4M\Delta+1,\qquad G=(\mathbb Z/q\mathbb Z)^n,\qquad
Y=(\mathbb Z/q\mathbb Z)^2 .
$$

Then $q>4M$ and $q\asymp_\psi X$. Each chosen minor is a unit modulo $q$, so the reduced joint maps $G\to Y^2$ have linear right inverses by inversion of the selected submatrices. Write $\phi_i$ for the reduced maps.

Extend functions $f$ on $B_M$ by zero to $Y$, writing $\widetilde f$ for this extension. We have

$$
\|\widetilde f\|_{U^t(Y)}\le\|f\|_{U^t(B_M)} .
\tag{C}
$$

In fact a group cube with all vertices in the embedded box lifts uniquely to an integer cube. Each square face gives a parallelogram identity modulo $q$ whose coordinate discrepancy has absolute value at most $4M<q$. These identities hold over the integers and make each edge difference independent of the other coordinates of the cube. Thus the group average in the definition is the box average multiplied by the proportion of group cubes lying in the box.

For $|f_i|\le1$ on $Y$ and any character $\chi$ of $G$, we claim

$$
\left|\mathbb E_{x\in G}\chi(x)\prod_{i=1}^t f_i(\phi_i x)\right|
\le \|f_t\|_{U^t(Y)}.
\tag{D}
$$

Any designated index can be placed last. For $j<t$ use a right inverse to choose a linear $b_j\colon Y\to G$ with $\phi_t b_j=\mathrm{id}_Y$ and $\phi_j b_j=0$. Set $b_t=b_1$ for one final differencing step.

Here are the details. Write $\partial_u F(x)=F(x)\overline{F(x+u)}$. If $|A|\le1$ and $A$ is invariant under translations by $b_j(Y)$ then

$$
\begin{aligned}
\left|\mathbb E_x A(x)F(x)\right|^2
&=\left|\mathbb E_x A(x)\mathbb E_{v\in Y}F(x+b_jv)\right|^2\\
&\le\mathbb E_x\left|\mathbb E_{v\in Y}F(x+b_jv)\right|^2
=\mathbb E_{x\in G,\, h_j\in Y}\partial_{b_jh_j}F(x).
\end{aligned}
$$

The last equality translates $x$ by the first shift and uses the difference of the two shifts. The same inequality holds with previous shifts averaged alongside $x$ in Cauchy–Schwarz.

Apply this operation for $j=1,\ldots,t-1$. At step $j$ take $A$ to be the current product of translates and conjugates of $f_j\circ\phi_j$. Its invariance follows from $\phi_j b_j=0$. All remaining factors acquire a difference. At step $t$ take $A=1$. Two differences already make $\chi$ identically one. The original absolute average raised to $2^t$ is now bounded by

$$
\mathbb E_{x\in G,\,h\in Y^t}
\prod_{\omega\in\{0,1\}^t}
\mathcal C^{|\omega|} f_t(\phi_t x+\omega\cdot h).
$$

Surjectivity makes $\phi_t x$ uniform on $Y$, proving (D). The last step ensures that this also treats $t=2$.

## 4. Replacing the weights on a convex set

For an integer interval $I$ embedded in $\mathbb Z/q\mathbb Z$ with length at most $q$, its normalized Fourier coefficients satisfy

$$
|\widehat{\mathbf1_I}(a)|\le\min(1,1/(2|a|))
\quad(0<|a|\le q/2).
$$

This follows from summing a geometric progression and using $|\sin(\pi a/q)|\ge2|a|/q$. The coefficient at zero is at most one. By multiplication, a coordinate box in $G$ therefore has Fourier coefficients with sum of absolute values $O_n((\log q)^n)$. Fourier inversion here uses $\widehat f(\chi)=\mathbb E_x f(x)\overline{\chi(x)}$ and follows from orthogonality of the finite geometric sums.

For a coordinate box $W\subset[-X,X]^n$, telescope the difference of the products with weights $\Lambda_K$ and $w_Q$. Each of the $t$ terms contains one factor $\Lambda_K-w_Q$. Divide each factor by $L$ and extend by zero from $B_M$ to $Y$. Expand the indicator of $W\cap\mathbb Z^n$ in characters on $G$. For inputs in this box the images have their original representatives in $B_M$. Each character average costs at most $O_{t,K,E}((\log M)^{-E}/L)$ by (B)–(D). For the difference $R(W)$ of the two unnormalized sums this gives

$$
|R(W)|\ll_{\psi,E} q^n L^{t-1}(\log q)^n(\log M)^{-E}
\ll_{\psi,E} X^n(\log X)^{t+n-E}.
\tag{E}
$$

For clarity, an integer grid of side $1\le b\le X$ has $O_n((X/b)^{n-1})$ cells meeting the boundary of a convex subset of $[-X,X]^n$. To see this, choose one boundary point and an outward supporting normal of the closure in each such cell. Group cells by a largest absolute coordinate of that normal and its sign. Within one group, project along that coordinate. Over a fixed projected cell, any two chosen points differ by at most $(n-1)b$ in the omitted coordinate. This follows from the two supporting inequalities, dividing each by its largest absolute coefficient. Thus only $O_n(1)$ cells in that group occur over each projected cell. This argument includes lower-dimensional convex sets.

Use half-open grid cells and choose $b=\lfloor X/(\log X)^J\rfloor$ with a fixed $J>D+t+1$. The boundary cells account for $O_n(X^{n-1}b)$ lattice points and cost $O_\psi(X^{n-1}b L^t)$ in the difference of sums. The interior has $O_n((\log X)^{Jn})$ cells. Apply (E) to each with $E>D+t+n+Jn+1$. This proves that replacing the weights throughout $\Omega$ costs $O_{\psi,D}(X^n(\log X)^{-D})$.

## 5. Evaluating the model

For $p\nmid\Delta$ each pair $(\psi_i,\psi_j)$ is uniformly distributed modulo $p$ because its chosen minor is invertible. Let $a_p=1-t_p^{-1}=O(1/p)$. A single norm vanishes modulo $p$ with probability $a_p$, and a specified pair vanishes with probability $a_p^2$. The first two union bounds give

$$
t a_p-\binom t2a_p^2\le g_p\le t a_p,\qquad
\beta_p=(1-a_p)^{-t}(1-g_p)=1+O_t(p^{-2}).
$$

The finitely many other primes retain their exact local probabilities. It follows that $\lambda=\sum_{p<Q}g_p\ll_\psi\log\log X$ and that the product of the $\beta_p$ converges with tail error $O_\psi(1/Q)$, including the possibility of a zero factor.

Let $S_Q$ count points of $\Omega\cap\mathbb Z^n$ for which none of the bad events indexed by $p<Q$ occurs. For a subset $I$ of these primes and $m=\prod_{p\in I}p\le X$, the count on which every event in $I$ occurs is

$$
\operatorname{vol}(\Omega)\prod_{p\in I}g_p+O_n(X^{n-1}m).
$$

Each full grid cell of side $m$ contains every residue vector modulo $m$ once. The Chinese remainder theorem gives the displayed density, and the grid bound controls boundary cells in both volume and lattice points.

Take $r=\lceil C_2\log\log X\rceil$ with $C_2$ a sufficiently large constant depending only on $\psi,D$. Apply inclusion–exclusion through the neighboring orders $r-1$ and $r$. These partial sums bracket the count since at a point with $a>0$ bad events the sum through order $j$ is $(-1)^j\binom{a-1}{j}$, while for $a=0$ it is one. In both sums all moduli satisfy

$$
m\le Q^r=\exp(O_{\psi,D}((\log X)^{1/10}\log\log X))=X^{o(1)}.
$$

Distinct subsets have distinct products. Thus the combined error from replacing the counts by densities is at most $O_n(X^{n-1}Q^{2r})$, hence at most $X^{n-1+o(1)}$. The same two truncations for independent events of probabilities $g_p$ bracket $\prod_{p<Q}(1-g_p)$ with gap at most

$$
\sum_{|I|=r}\prod_{p\in I}g_p
\le\lambda^r/r!\le(e\lambda/r)^r
\ll_{\psi,D}(\log X)^{-D-t-1}.
$$

For example, if $\lambda\le C_3\log\log X$, choose $C_2\ge2eC_3$ and $C_2\log2>D+t+1$. Multiplying the resulting estimate for $S_Q$ by $\rho^{-t}(\prod_{p<Q}t_p)^t\ll_\psi(\log X)^t$ gives

$$
\sum_{x\in\Omega\cap\mathbb Z^n}\prod_i w_Q(\psi_i(x))
=\frac{\operatorname{vol}(\Omega)}{\rho^t}\prod_{p<Q}\beta_p
+O_{\psi,D}(X^n(\log X)^{-D}).
$$

The tail costs $O_\psi(X^n/Q)$, which fits the same error. The replacement in Section 4 proves (A).

## 6. Application to the three moments

With $R=\mathbb Z[\delta]$, take $H$ once and $m_i Z_\ell+r_i\delta H$ for each position and each of $j=1,2$ independent midpoints. Thus $t=1+jk$ and $n=2+2j$. On the kernel of position $i$ in copy $\ell$ take $(Z_\ell,H)=(-r_i\delta v,m_i v)$ with $v\in R$. This gives $m_i v$ in the step and $(m_i r_{i'}-m_{i'}r_i)\delta v$ at another position $i'$ of that copy. Across copies, or on the kernel of the step, set $H=0$ and vary only the target midpoint. Every displayed image contains a rank-two lattice. For the square of the zeroth moment the two independent step projections have the same property.

Products of filled ellipses and rectangles are convex. Subtracting the inner ellipse gives the shell, with inclusion–exclusion in both variables for the two independent steps. Use $X\asymp\max(S,T)$ for the first and second moments and $X\asymp S$ for the two step projections. The uniformity in (A) covers the smaller midpoint box and the restricted angular boxes as well. The subsequent local factorization and variance argument in the main note now apply unchanged.
