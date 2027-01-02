# Polynomial phases on the triangular lattice

These two arithmetic lemmas address dilation by complex integers and the extra phase that can survive a multiplicative rectangle.

## 1. Conventions

Use $\mathcal O=\mathbb Z[(1+i\sqrt3)/2]$ with integral basis coordinates. Multiplication has integral structure constants and multiplication by $u$ is a real similarity with scale $|u|$ in the physical complex plane. The two norms are comparable. Denote distance to the nearest integer by $\|\cdot\|$ and set $e(x)=\exp(2\pi i x)$.

Fix a degree bound $d\ge1$. Let $L=\log S$, $J=\log L$, $U=S^\eta$ for fixed $\eta>0$, $R=S/U$, $|c|\asymp S$, $c\in\mathcal O$. The letter $B$ denotes a bound $\exp(J^C)$ for some fixed $C$ which can increase finitely often. Products, fixed powers and powers $J^{O(1)}$ stay in this class. Each is smaller than $S^\epsilon$ eventually for any fixed $\epsilon>0$.

A real polynomial on an integer box of side lengths $H_j$ is smooth modulo one with bound $B$ if, after a common integer multiplication between 1 and $B$, each nonconstant monomial coefficient in variables centered at the integer corner has distance at most $B\prod H_j^{-\alpha_j}$ to an integer. The binomial coefficient convention gives this version after clearing bounded factorials. Equivalently the scaled polynomial is an integer-coefficient polynomial plus a real polynomial with the displayed absolute coefficient bounds except for its unrestricted constant. This property survives enlargements by a factor $B$, integer translations by $O(BH_j)$ and integral affine substitutions whose linear parts respect the indicated scales up to $B$ and whose translated corner is within $O(BH_j)$ of the old corner on axis $j$. The resulting bounds are again of this class.

## 2. A small-values principle

Fix $0<\delta\le1$. Suppose $P$ is of bounded degree on integer points in $[-CM,CM]^t$ with fixed $C,t$, and $\|P(v)\|\le\epsilon$ at $\ge\delta M^t$ points. For $M\ge C_1\delta^{-C_1}$ and $\epsilon\le C_1^{-1}\delta^{C_1}$, some positive integer $b\le C_1\delta^{-C_1}$ satisfies
$$
 \|b [v^\alpha]P\|\le C_1\delta^{-C_1}\epsilon M^{-|\alpha|}
 \quad\text{for all coefficients}.
$$
Here $C_1$ depends on the fixed data and $[v^\alpha]$ extracts a coefficient.

First consider a linear form with a constant. On a line parallel to any coordinate axis containing $\gg\delta M$ good points, two have distance $q\ll1/\delta$. For the coefficient $\gamma$ in that direction write $q\gamma=m+\beta$ with $m$ integral and $|\beta|\le2\epsilon$. If $\beta\ne0$, the count on the line after multiplying by $q$ is at most
$$
 O((1+M|\beta|)(1+q\epsilon/|\beta|)).
$$
Indeed each possible integer leaves an interval of length $O(q\epsilon/|\beta|)$. The terms $1,M|\beta|,Mq\epsilon$ are negligible under the given conditions. Thus $|\beta|\ll\delta^{-O(1)}\epsilon/M$. Combine the denominators and evaluate at any good point for the constant.

For a multilinear form in $j$ vector variables, many fibers in the first variable are dense. Apply the linear assertion and pigeonhole a common denominator. This gives small values for every coefficient form in the remaining variables on a common dense set, with an extra $M^{-1}$. Iterate. Density and precision losses are at worst fixed powers of $1/\delta$.

For a polynomial of degree $j$, count additive $j$-cubes in the good set. Embed it in a product of cyclic groups of side $>10CM$ comparable to $M$. Iterated Cauchy–Schwarz gives at least its density to power $2^j$ times the total number of cubes. Each such cube lifts to integers by the square-face identities. There are $O(M^t)$ origins per tuple of increments. Thus at $\gg\delta^{O(1)}M^{jt}$ tuples the $j$-fold difference, multilinear and independent of the origin, is within $2^j\epsilon$ of an integer. Its entries recover each top coefficient times a fixed factorial. Apply the multilinear assertion. Multiply through, remove the integer top terms and then the errors whose suprema are $O(\delta^{-O(1)}\epsilon)$. Continue by descending degree. Enlarging $C_1$ initially handles every threshold.

## 3. Recovering a polynomial from dilations

Suppose $M\ge1$, $H=R/M\ge S^\epsilon$ for fixed $\epsilon>0$. For $\gg M^2/B$ nonzero $u$ with $|u|\asymp M$, suppose $P(uv)$ is smooth modulo one on a $v$ box of side between $H/B$ and $BH$, centered within $BH$ of $c/u$. Then $P$ is smooth modulo one on the $R$ box about $c$, with bounds of the same class.

For degree $j$ the top coefficients in $v$ are homogeneous degree-$j$ polynomials in $u$. Pigeonhole the multiplier, giving distances at most $BH^{-j}$. Apply §2 to each. In particular the coefficients obtained by taking $u=1$ are within $BR^{-j}$ of integers after common integer multiplication by at most $B$. Evaluation at 1 just extracts the pure first-coordinate term by homogeneity. If $M$ is too small for §2 then $M\le B$ with enlarged exponent. Use any good $u$ and invert multiplication by $u$, clearing $N(u)^j$. Now subtract the integer top in the variables $w-c$, together with the real top error in these same centered variables. On the dilated boxes the latter has normalized derivatives bounded by $B$, since $|uv-c|\ll BR$. The integer polynomial after substitution still has integer coefficients. Descend in degree. The same proof permits the $v$ boxes to have common coordinate spacing up to $B$ if their physical sides are as above, clearing powers of the spacing at each step.

## 4. Recovering the phase from multiplicative corners

Let $M N\asymp S$, $I=M/U$, $K=N/U$, $I,K\ge S^\epsilon$, and $(d+1)\eta<1$. Consider many pairs of boxes $A\times D$ at $|u|\asymp M, |v|\asymp N$, of sides between $I/B$ and $BI$ and between $K/B$ and $BK$, respectively. Suppose $|uv-c|\ll BR$ on them, and their projections onto the $v$ plane together contain at least $N^2/B$ distinct lattice points. Assume that on each $A^2\times D^2$ the polynomial
$$
 P(uv)-P(u'v)-P(uv')+P(u'v')
$$
is smooth modulo one with bound $B$, and with a common multiplier. The statement also permits common coordinate spacings $\le B$. Then on the full box $|w-c|\le C R$ for any fixed $C$,
$$
 e(P(w))=b(w)\exp(i t\log N(w)+i m\arg w)\,a(w), \tag{P}
$$
where $b$ is periodic on the lattice with integer coordinate period $\le B$, $|b|=|a|=1$, $|\nabla a|\le B/R$, $m\in\mathbb Z$ and $|m|+|t|\le B U^{d+1}$. The letter $N$ without an argument is a factor size. The notation $N(w)=|w|^2$ always denotes the field norm.

### 4.1. Removing integer winding

Mixed derivatives in $u,v$ of positive orders $i,j$ annihilate the other three corners. At any lattice pair in a good box they have distance at most $B I^{-i}K^{-j}$ to integers after common multiplication. This follows by differentiating the integer and real parts in §1. For progressions, first clear the bounded powers of the integer spacings so this also holds at all ordinary lattice points of the physical boxes.

Write the scaled polynomial as a sum of homogeneous parts about zero. We claim that, after a further multiplier and subtraction of an integer polynomial, all its nonconstant coefficients of degree $j$ are bounded absolutely by
$$
 B U^{d+1} S^{-j}. \tag{C}
$$
Descend from $j=d$ to 1. Take $j$ derivatives in the first $u$ coordinate, corresponding to the real unit 1, then one in either coordinate of $v$. The degree-$j$ part gives $j!\,\partial_\ell P_j(v)$, independent of $u$. Smaller degrees give zero. The higher degrees already satisfying (C) contribute at most $B U^{d+1}/(M^j N)$ by homogeneity in each variable. The error from the mixed derivative estimate is $\le B U^{j+1}/(M^j N)$. Their sum is polynomially small since $M^j N\gg S$ and $(d+1)\eta<1$. Thus both derivative polynomials in $v$ are this close modulo one on at least $N^2/B$ points. By §2 their coefficients are within $B U^{d+1}/(M^jN^j)$ of integers after multiplication. Clearing the fixed factorials recovers (C), including $j=1$ by the constant case. Later multipliers only change the bounds by a factor of the same class. All integer subtractions preserve the mixed derivative estimates.

Let the resulting polynomial be $P_0=qP-P_{\rm int}$ with $1\le q\le B$. On any good box, every mixed derivative of positive orders $i,j$ now has absolute size $\ll BU^{d+1}/(M^iN^j)=o(1)$. Hence the original distance estimates are **absolute** bounds $B I^{-i}K^{-j}$ there at lattice points. Taylor expansion about one such point extends these bounds to the full real box enlarged by factors $O(B)$ as needed. The degrees are fixed. No estimates on the unmixed derivatives have been inferred from congruences.

### 4.2. Two real logarithmic directions

Fix a lattice $u_0$ in one such box. The range $v=w/u_0$, $|w-c|\le CR$, is within the enlarged box, since the original product is within $O(BR)$ of $c$. Use $p=P_0/q$. For $j=1,i$ (the complex units $1,\sqrt{-1}$ as real directions), put
$$
 E_j p(w)=D p(w)[jw]=D_u p(uv)[j u_0]\big|_{u=u_0,\,v=w/u_0}.
$$
Differentiating in $w$ uses a mixed derivative with factors $O(M)$ and $O(1/M)$. Hence $|\nabla E_j p|\ll B/(IK)\ll BU^2/S$. In particular both logarithmic derivatives vary by $O(BU)$ on the full box, and (C) gives $|E_j p(c)|\ll B U^{d+1}$.

The function $p_1=p-E_1p(c)\log|w|-E_i p(c)\arg w$ has both logarithmic derivatives $O(BU)$. Use a continuous angular branch, possible since $R=o(S)$. Its ordinary gradient is $O(BU/S)=O(B/R)$ since the two radial and angular directions are orthogonal of length $|w|$. Take $t=\pi E_1p(c)$ and round $2\pi E_i p(c)$ to an integer $m$, adding only $O(1/S)$ to the gradient of the remaining phase. The rational factor $b=e(P_{\rm int}/q)$ is periodic modulo $q$. This proves (P).

Both real directions are needed. A phase approximating the local argument of a complex integer also separates across multiplication, in addition to the familiar log-radius phase.
