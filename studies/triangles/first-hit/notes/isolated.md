# Taking the root earlier still leaves isolated entries

**Analytic draft for review.** With four genuine positions as the target, the [trace obstruction](trace_limit.md) persists if we take a root before averaging, even if we use the operator norm directly. These statements concern the rough majorants used in an upper bound. The actual prime calculation remains open.

## 1. Main estimates

Use $R=\lfloor t L^5\rfloor$, $x=\exp(L^\alpha)$ for any fixed $0<\alpha<1$, and $z,u,y,d_z,d_x,d_y$ from [the trace calculation](trace_limit.md#1-size-of-the-obstruction). We use $d_y\asymp u/L$, $d_x\asymp L^{-\alpha}$, $d_z\asymp 1/\log z$. The five distinguished slopes are the step $0$ and the four prescribed readings. All distinguished tests here are normalized indicators of passing through $y$, with no primality imposed.

Use the [translated kernel](joint.md#4-the-long-cycle-with-several-translations-per-slope) with three paired offsets and two single offsets. Fix the context and corner $C$. Let $K$ denote the full kernel function, $\mu,\eta$ its two offset measures and $M$ its matrix including the square roots of the two measures. We define a generic mask in §2, writing $M^\circ$ for the matrix with other entries set to zero. Write $\|\cdot\|_p$ for the $\ell^p$ norm of the singular values, including the operator norm when $p=\infty$. For any $1\le p\le\infty$,

$$
 \begin{aligned}
 \Pr(M^\circ\ne0)&\asymp R^4d_y^{28}d_z^{48}=L^{-8+o(1)},\\
 \mathbb E\|M^\circ\|_p&\asymp R^2 d_y^8\asymp L^2u^8,\\
 \mathbb E[\mathbf1_{\rm good}\|M\|_p]&\gg R^2 d_y^8,\\
 \mathbb E\left[\mathbf1_{\rm good}\left|\int K\,d\mu\,d\eta\right|\right]&\gg 1.
 \end{aligned} \tag{1}
$$

Goodness refers to the context condition in [the joint estimate](joint.md#3-separate-exceptional-contexts-before-taking-a-long-cycle). Both lower bounds on the original matrix come from events with exactly one nonzero entry in that matrix. There is no appeal to monotonicity of the operator norm under an entrywise mask. In particular even constant endpoint tests under the dominating measures give a large average once absolute values are taken separately in each context. For even $p$, the averaged Schatten norm in (1) is exactly the average of the trace root.

## 2. One entry and its residue estimates

A single entry has 28 distinguished tests, eight from each endpoint and four from each of the other three slopes. Its 48 remaining readings occur as eight groups of six. All centers have common corner $C$. Dropping that corner, denote the two rescaled last offsets by $X,Y$. The centers have the form

$$
 \lambda_\sigma X+(1-\lambda_\sigma)Y+
 \tau_\sigma(\beta),\qquad
 \tau_\sigma(\beta)=\sum_{i=0}^2 (\sigma-\sigma_i) U_i^{\beta_i},
$$

where $U_0^j=T_0^j/\delta$, $U_i^j=r_i T_i^j$ for $i=1,2$, and $\lambda_\sigma=(\sigma-\sigma_3)/(\sigma_4-\sigma_3)$. Bits with zero coefficient are suppressed. Slopes $\sigma_3,\sigma_4$ have parameters zero and one.

Call a first entry generic when equality between two of its formal center differences (including zero) implies an identity of linear forms in all offsets. There are finitely many such comparisons. Nonidentities cost $O(R^{-2})$ in offset probability by pivoting on one variable. Genericity implies good context and distinct centers. It also prevents accidental identities between within-slope translation differences and cross-slope center differences.

The following estimates average over all offsets and $C$. Require all eight starts to lie in the original box. With the generic mask, the probability of passing the distinguished tests and screening the remaining readings through $a=x$ or $z$ is

$$
 \asymp d_y^{28}d_a^{48}. \tag{2}
$$

For an upper bound one may prescribe either cutoff separately at each remaining label and use the corresponding product of densities. These are the [single-entry calculation](trace_limit.md#3-how-often-an-entry-passes) with a finite list of extra linear exceptions. The exceptions cost $O(R^{-2}L^{o(1)})$ in the normalized low-prime average. All low-prime conditions are imposed exactly through $z$. Cutoffs equal to $z$ need no high tests. For fixed offsets and distinct centers the probability is at most the product of densities times $L^{o(1)}$, using the pointwise low bound and the same block estimate. This upper estimate also holds for any bounded collection of additional labels. For exact coincidences use the strongest requested cutoff. In particular an additional $y$ test on a center already screened through $x$ costs a factor $d_y/d_x$ in this upper bound. These comparisons are direct estimates of joint probabilities, without conditioning on sparse events.

## 3. Why a passing entry usually has no competitor

Fix generic first offsets. Consider another entry with rescaled offsets $X+h,Y+k$ and $(h,k)\ne(0,0)$. All 28 of its distinguished tests must pass for this other entry to be nonzero. Each slope group of centers shifts by $\lambda_\sigma h+(1-\lambda_\sigma)k$.

Two facts about the endpoint groups will be useful. Each is an eight-point set. Under arbitrary translations they share at most two points. Indeed if two matches are subtracted, a difference in one group must equal the corresponding difference in the other as a formal identity by genericity. A bit can vary among the matches only when $|\sigma_3-\sigma_i|=|\sigma_4-\sigma_i|$, possible for at most one $i$. Also, if a translated endpoint group is contained in the 28 old distinguished centers, it must coincide with its own old group. All its differences involve just the context, so the eight targets must have a single common slope by genericity. Only the endpoints have eight points, and the opposite endpoint was just excluded. A translation preserving a finite nonempty set is zero.

Classify the coincidences between new distinguished centers and any old center, and among new distinguished centers themselves, by the rank in $(h,k)$ over $\mathbb Q(\delta)$. There are finitely many systems. Each rank $r$ permits $O(R^{4-2r})$ choices. The coefficients of external equations are $(\lambda,1-\lambda)$, and those of internal equations are nonzero multiples of $(1,-1)$. Within one slope the translations are distinct.

* At rank zero there are 28 new $y$ tests.
* At rank one with an external match, only one new slope can match and no internal matches can occur. This leaves at least 20 fresh tests. With only internal matches, the two endpoint groups supply at least $8+8-2=14$ distinct fresh tests.
* At rank two at least one endpoint point lies outside the 28 old distinguished centers. Otherwise the containment observation forces $h=k=0$. Its test is either fresh or strengthens a previous $x$ or $z$ test to $y$.

By the pointwise bound in §2 and summing over possible competitors, the probability for a generic first entry to pass (2) and have any other nonzero entry is at most

$$
 d_y^{28}d_a^{48} L^{o(1)}
 \left(R^4d_y^{28}+R^2d_y^{14}+d_y/d_x\right)
 =o(d_y^{28}d_a^{48}). \tag{3}
$$

All estimates are for fixed $0<\alpha<1$. In particular the last term tends to zero by a power even with the subpower loss.

## 4. Matrix norms

For large $S$ the centered factor at each of the eight starts is nonzero exactly when that start is in the box and passes the low screen. Thus (2) at $a=z$ bounds the expected number of nonzero generic entries above and below after multiplying by $R^4$. By (3) the contribution from isolated entries has the same leading size, giving the probability in (1).

On the event with $a=x$ and no competitor the matrix has just one nonzero entry, of size comparable to $R^{-2}d_y^{-20}d_x^{-48}$ by the [entry calculation](trace_limit.md#2-a-positive-contribution-even-with-signs-in-the-kernel). Each singular-value norm equals this magnitude. For the integral with constant tests the magnitude is instead comparable to $R^{-4}d_y^{-28}d_x^{-48}$ since both measures enter in full. Multiply these quantities by the probability $\asymp R^4 d_y^{28} d_x^{48}$ from (2)–(3). This proves all lower bounds.

For the masked upper bound use $\|M^\circ\|_p\le\sum_{ij}|M^\circ_{ij}|$ by the triangle inequality applied to single entries. Expand the absolute centered factors using the sum of the normalized $x$ and $z$ screens for each group. By the mixed upper estimate in §2, all 48 screen denominators cancel. The resulting bound is $O(R^4 R^{-2}d_y^{28-20})$.

The same proof gives a more precise comparison. In (3), assign either cutoff to each of the 48 remaining labels and replace $d_a^{48}$ with the product of their densities. The competitor cost still uses the worst case $d_y/d_x$. Apply this estimate term by term to the absolute upper expansion just used. The contribution of generic entries with **any** competitor to the expected sum of their magnitudes is $o(R^2d_y^8)$. Hence for every $p$ above,

$$
 \mathbb E\|M^\circ\|_p=(1+o(1))\mathbb E\sum_{ij}|M^\circ_{ij}|.
$$

## 5. Where the cancellation occurs for the majorants

Let $K^\circ$ apply the same generic mask to the kernel function. With constant endpoint tests the analogous expansion, using full measures, shows

$$
 \mathbb E\left|\int K^\circ\,d\mu\,d\eta\right|
 =(1+o(1))\mathbb E\int |K^\circ|\,d\mu\,d\eta\asymp1,
 \qquad \mathbb E\int K^\circ\,d\mu\,d\eta=o(1).
$$

Indeed the first comparison again uses the isolated terms. For the last identity average also over both single offsets and expand the eight signed differences. Each term has the same box restrictions, low screens and genericity requirement. For each fixed generic tuple the normalized high-prime products equal $1+o(1)$ uniformly by [the residue comparison](joint.md#4-the-long-cycle-with-several-translations-per-slope). Their constants cancel and the common low factors have bounded average by §2. Thus in this example cancellation takes place across contexts and corners. The argument for the signed average uses rough tests throughout and does not transfer to the corresponding actual prime indicators.

[Arithmetic check](../checks/check_isolated.py) · [Output](../checks/check_isolated.txt). The check enumerates formal endpoint differences and rank directions for all 1,260 choices of two context readings and two endpoint readings, up to order within each pair. The residue estimates and probability argument require separate review.
