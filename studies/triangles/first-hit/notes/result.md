# Simultaneous prime patterns in power-sized boxes

**Proposed proof for review.** The main input to check is the local Gowers estimate (U) of Part II. Parts III–VIII give the supporting arguments. Part IX allows almost primes. Parts X–XI study overlaps. None of these arguments proves the proposed first-hit distribution.

## 1. The prediction and the larger range

Put $\delta=i\sqrt3$, $\mathcal R=\mathbb Z[\delta]$, $\mathcal O=\mathbb Z[(1+\delta)/2]$, and $Nw=|w|^2$. For each prime $h\equiv 1\bmod 6$ in $(S^2,4S^2]$ use its unique representation $H=c+d\delta$ with $c,d$ positive integers and $N(H)=h$. Indeed such a prime splits in the principal ring $\mathcal O$. For either prime above it, reduction of the six associates modulo 2 gives exactly two opposite generators in $\mathcal R$, and conjugation supplies the other two signs.

Fix an integer $j\ge0$ and take the $k=4j+2$ positions
$$
 \mathcal P_j=\{(1,\pm1)\}\cup
 \{(5^l,\pm1),(5^l,\pm3):1\le l\le j\}.
$$
For $i=(m_i,r_i)\in\mathcal P_j$ put $E_i=m_i Z+r_i\delta H$. Our $n_R=\lfloor R\rfloor(2\lfloor R\rfloor+1)$ starts are $Z=a+b\delta$ with integers $0<a\le R$, $|b|\le R$. Let $X_R(h)$ count starts for which all $N(E_i)$ are distinct rational primes above 7 different from $h$. Write $R_*(h)$ for the first successful radius, allowing infinity. Use natural logs. Set
$$
 \begin{aligned}
 L&=\log S,\quad D_h=\prod_i \log(3r_i^2 h),\qquad
 T_R(h)=\frac1{n_R}\sum_Z\prod_i\Lambda_K(E_i),\\
 \rho&=\frac{\pi}{3\sqrt3},\qquad t_p=\frac{p^2}{|(\mathcal O/p\mathcal O)^\times|},\qquad
 C_k=\rho^{-k}\prod_p t_p^k v_p .
 \end{aligned}
$$
Here $\Lambda_K$ is the ideal von Mangoldt weight of the principal ideal, zero at zero. The factor $v_p$ is the fraction of $Z\bmod p\mathcal R$ avoiding zero in all the norms modulo $p$ when $H=1$. At 2 and 3 the fractions are $1/2$ and $2/3$. At $p>3$ the start zero passes. The ratios $r_i/m_i$ are distinct. Outside finitely many primes each field component of $\mathcal O/p\mathcal O$ thus has $k$ distinct excluded roots. A split prime gives $v_p=(1-k/p)^2$ and an inert prime gives $1-k/p^2$ there. In particular $t_p^k v_p=1+O_k(p^{-2})$ and $C_k$ is positive.

**Conjecture.** For uniform $h$ in the specified set, any fixed $j$ and fixed $t\ge0$,
$$
 \Pr\big(R_*(h)>t(\log h)^{k/2}\big)\ \longrightarrow\
 e^{-2C_k t^2}. \tag{L}
$$
This predicts a median asymptotic to $b_k(2\log S)^{k/2}$, with $b_k=\sqrt{\log 2/(2C_k)}$. The formula concerns the fraction of scales with a hit. There is no assertion at every scale. The exponent comes from balancing $2R^2$ candidate starts against a predicted density $C_k/(\log h)^k$. The exponential void probability requires an additional distributional argument.

**Larger-radius claim.** Fix $0<\eta_0\le\eta_1<1/4$. For every $A>0$ outside a fraction $O_{A,j,\eta_0,\eta_1}(L^{-A})$ of eligible primes, simultaneously for $S^{1-\eta_1}\le R\le S^{1-\eta_0}$,
$$
 T_R(h)=C_k+O(L^{-A}),\qquad
 \frac{D_h X_R(h)}{n_R}=C_k+O(L^{-A}). \tag{1}
$$
In particular this argument would give $R_*(h)\le h^{3/8+\epsilon}$ for almost all eligible $h$ for every fixed $\epsilon>0$, by taking $1-\eta_1$ just above $3/4$. The assertion is for each fixed list separately. No threshold is effective here. Even the least radius in (1) eventually exceeds every fixed power of $\log h$.

## 2. Replacing the weights locally

Fix $R=S^{1-\eta}$ in the displayed range. Use $Q,W_Q,W^*$ as in Part VIII, with the choice of conductor threshold from Part II. Let $T_R^*$ replace all weights in $T_R$ by $W^*$. For each fixed $D>0$ choose the accuracy in (U) sufficiently large. We show
$$
 \mathbb E_h |T_R(h)-T_R^*(h)|\ll_D L^{-D}. \tag{2}
$$

Partition the $(c,d)$ plane into squares of side $\lceil R\rceil$, retaining those with eligible representatives. For each such square let $H_0$ be its lattice corner. For a fixed position $i$, all $E_i$ from this square lie in a square $B_i$ centered at $r_i\delta H_0$ in the integral basis of $\mathcal O$, with side a sufficiently large fixed multiple of $R$. These centers have size comparable to $S$ and fixed enlargements have bounded overlap for each $i$ since multiplication by $r_i\delta$ is an invertible real similarity.

Put $H'=H-H_0$. Consider the $k+1$ maps on the four integer coordinates of $H',Z$ given by the two coordinates of $H'$ in $\mathcal R$, and by $m_i Z+r_i\delta H'$ in $\mathcal O$. Each pair jointly has nonzero determinant by the slope condition and $m_i\ne0$. Let $\Delta$ be the product of the absolute determinants. Reduce modulo $n=1+\Delta\lceil C R\rceil$ for a sufficiently large fixed $C$. Each pair is invertible over the resulting ring. Use $G=(\mathbb Z/n)^4$ and $Y=(\mathbb Z/n)^2$. Center the functions on the $B_i$ at their respective offsets and extend by zero on $Y$. The group $U^k$ norms are at most the corresponding box norms. Indeed a cube with vertices in the support lifts to an integer cube by its square-face identities since $n$ exceeds four times the coordinate diameters, and the count of all box cubes is at most that of the group cubes.

Use the bounded function of $H'$ which is zero off the selected scales in this square and is the sign of $T_R-T_R^*$ on them. Restrict $Z$ to its two intervals by Fourier expansion, costing $O((\log n)^2)$ in absolute coefficients by the geometric sum bound. For the supported inputs all evaluations are then the intended integer evaluations. Telescope the difference, putting the weight difference last in each term.

For any character of $G$, the absolute average of that character times the $k+1$ pulled-back functions is bounded by the group $U^k$ norm of the last function if the others are one-bounded. For each of the other $k$ maps choose a linear lift from $Y$ to $G$ annihilated by that map and sent to the identity by the last map. Average in the lifted shift, apply Cauchy–Schwarz in the original variable and previous shifts, and expand the square. The shift-invariant factor drops out and the rest take a multiplicative difference. After $k$ rounds the character has disappeared since $k\ge2$. The final average equals the $2^k$th power of the norm since the base and increments in $Y$ are independent and uniform.

Undo the normalizations using $|\Lambda_K|+|W^*|\ll L$. The sum of absolute unnormalized differences in this square is bounded by
$$
 O\left(R^4 L^{k+2}\sum_i\|\Lambda_K-W^*\|_{U^k(B_i)}\right).
$$
Summing by (U), then dividing by $n_R\asymp R^2$ and by the number $\asymp S^2/L$ of eligible scales from the prime number theorem in the fixed progression, gives (2).


## 3. Local factors and a possible exceptional character

For each $p\le Q=\exp(L^{1/10})$, $H$ is invertible modulo $p\mathcal R$ since $N(H)=h>Q$. The substitution $Z=Hz$ gives the same survival fraction $v_p$ as for $H=1$. For the plain model the product of complete local means is $\rho^{-k}\prod_{p\le Q} t_p^k v_p=C_k+O_k(Q^{-1})$.

Here is the transfer to a finite search box, also allowing a bounded multiplier of period $F$ where $F=1$ or the retained conductor norm from Part VIII. Freeze any $(N E_i)^{\beta-1}$ at $(3r_i^2h)^{\beta-1}$. The pointwise cost in the full product is $O_k(L^k R/S)$ by the mean value theorem. Truncate inclusion-exclusion over the failed rational primes through order $r-1$, $r=\lceil L^{1/5}\rceil$. Each term through order $r$ with the multiplier has period at most $F Q^r=S^{o(1)}$. Tiling gives an error $O_k(F Q^r/R)$ per term for the normalized box mean before the prefactor. There are at most $(r+1)Q^r$ terms. The unsigned remainder can be bounded after dropping the multiplier at cost $2^k$. On complete residues the sum of the $r$-fold intersections is at most
$$
 \frac{(\sum_{p\le Q}(1-v_p))^r}{r!}\le
 \frac{(O_k(\log L))^r}{r!}
$$
by independence at distinct primes. Even after multiplication by $O_k(L^k)$ the total error is smaller than every negative power of $L$.

If a correction is retained, $F\le\exp(J^K)<Q$ eventually. Thus passage includes the unit conditions at every conductor prime. Expand the frozen correction product. Each nonempty set of positions $A'$ introduces the character of the product $\prod_{i\in A'}E_i$. Consider its complete mean conditional on passage at all small primes. The absolute value is at most one at each component. At an odd conductor prime ideal $\mathfrak p$ of norm $P$, a primitive real local factor is quadratic on the residue field, since the principal units modulo higher powers have odd order. Its conductor exponent is one. The factor at 2 has bounded conductor since all units congruent to 1 modulo $8\mathcal O$ locally are squares by Hensel's lemma.

Outside a fixed finite list of rational primes the coordinates of $Z$ range uniformly modulo $\mathfrak p$ and independently in the two components in the split case. This uses $[\mathcal O:\mathcal R]=2$ and Chinese remaindering. The product is a nonzero scalar times a product of distinct linear factors over the field because $H$ is a unit and the slopes are distinct there. The [Weil character bound, Theorem 5](https://page.mi.fu-berlin.de/szabo/PDF/SubgraphsPNG.pdf#page=35) bounds its quadratic-character sum by $(|A'|-1)\sqrt P$. Removing the other prohibited values costs at most $k$ terms. Dividing by $P-k$ gives $O_k(P^{-1/2})$, at most $P^{-1/4}$ for sufficiently large $P$. The bounded conductor contribution of the excluded finite set can be absorbed in the constant. Thus the conditional mean is $O_k(F^{-1/4})$ in absolute value. By the Siegel bound in Part VIII §2 this is smaller than every fixed negative power of $L$. We conclude uniformly in the eligible steps that $T_R^*=C_k+O_D(L^{-D})$.

## 4. Counting actual primes

Equation (2) and Markov's inequality now give the first estimate of (1) at any given radius. The estimates are uniform for $\eta$ in the stated compact interval. In Part V choose $\theta,\zeta,\nu$ with the required gaps at $\eta_1$, and use $\eta_0>0$ for all power savings using $1/U$. The spectral ceiling in Part VIII can then be chosen independent of $\eta$. Use a geometric grid of ratio $1+L^{-A-2}$ with both endpoints included and $O_A(L^{A+3})$ members. Taking $D>3A+6$ in (2) gives the stated exceptional fraction by a union bound. Between grid points the numerator $n_R T_R$ is nondecreasing and adjacent $n_R$ have ratio $1+O(L^{-A-2})$.

For a fixed $H$ each map $Z\mapsto E_i$ is injective. Nonprime rational norms with positive weight have the form $p^a\ll_k S^2$ with $a\ge2$. There are $O_k(S\log S)$ possibilities counting generators, since any such prime ideal power has at most six generators and there are at most two underlying prime ideals over $p$. Also, for different positions the norm polynomials in $a,b$ have nonzero difference, by their quadratic or linear terms. Slicing gives $O_k(R)$ equalities. Every $|E_i|>|H|$ eventually. Removing all exceptions costs $O_k((S\log S+R)L^k/n_R)$ in the average, smaller than every negative log power. The remaining weights are
$$
 \prod_i\log N(E_i)=D_h(1+O_k(R/(S L))).
$$
This gives the second estimate of (1).

## 5. Where the proof stops

The method requires side lengths large enough for factor boxes and spectral estimates. It cannot set $R=t(\log h)^5$ for ten primes. At that radius a first step would be to show $\liminf \mathbb E_h X_R(h)>0$. The earlier second-moment bound in RADIUS §2 would then imply a positive fraction of successes by Cauchy–Schwarz. The full law (L) would follow, for example, from asymptotics $(2C_k t^2)^a$ for the falling factorial moments of all fixed orders $a$ at the corresponding radii. The distinction matters because large mean counts in distant boxes need not determine where the first hit occurs.
