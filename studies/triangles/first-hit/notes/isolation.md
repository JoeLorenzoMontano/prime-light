# Isolation after just two squarings

**Analytic draft.** For four prescribed prime positions at the proposed radius, there is an obstruction **before** the [long trace](trace_limit.md). After two squarings, even an absolute first moment along the next summation direction stays large for the usual rough majorants. The third weighted square grows. The obstruction survives if a single endpoint function can be chosen separately for each pair of increments. The true prime function must be the same for all increments. This distinction matters.

## 1. What is being bounded?

Use the [joint comparison](joint.md#2-removing-one-or-two-genuine-prime-conditions-by-squaring) with four specified positions, slopes $\sigma_1,\ldots,\sigma_4$ and step slope $\sigma_0=0$. Put $R=\lfloor tL^5\rfloor$ for fixed $t>0$, $z=\log L/\sqrt{\log\log L}$, $x=\exp(L^\alpha)$, $0<\alpha<1$, and $Y=\exp(L/u)$ with $u=(\log\log L)^\eta$ for any fixed $\eta>0$. Write $d_w$ for the unit density through $w$, so $d_Y=L^{-1+o(1)}$, $d_x\asymp L^{-\alpha}$. Use the same offset boxes and enlarged annulus for $C$ as in the joint comparison. All expectations below are over independent offsets and corner in that setup, before restricting to prime steps.

Double $T_0,T_1$ only. There are four starts indexed by $i,j\in\{0,1\}$, with $T_0^i,T_1^j$ and common $T_2,T_3,T_4$. Put
$$
 U=H^{00},\qquad V=Z^{00}/\delta,\qquad
 P=(T_0^1-T_0^0)/\delta,\qquad Q=r_1(T_1^1-T_1^0).
$$
The center at slope $\sigma$ is
$$
 a_{\sigma,ij}=U+\sigma V+i\sigma P+j(\sigma-\sigma_1)Q.
$$
As usual the actual labels are the step or $r\delta$ times the center, with fixed denominators harmless away from the small primes.

For $j=0,\ldots,4$ let $N_j$ be the product over the structurally different copies of its label of $\nu(D)=\mathbf1_{D\text{ screened through }Y}/d_Y$. Use two copies for each of $0,1$ and four copies for the remaining three slopes. The factors $N_0,N_1$ are the two eliminated weights. For each of the four starts let
$$
 B_{ij}=\mathbf1_{Z^{ij}\in B_R}
 \left(\frac{\mathbf1_{\text{six remaining labels screened through }x}}{d_x^6}
 -\frac{\mathbf1_{\text{six remaining labels screened through }z}}{d_z^6}\right).
$$
Define $W=N_0N_1N_3N_4\prod_{ij}B_{ij}$. Thus $N_2$ ignores $T_2$. The following lower bounds concern the test with remaining endpoints replaced by their rough majorants. Write $\mathbb E_2$ for averaging over $T_2$ only.

$$
 \boxed{\mathbb E N_2|\mathbb E_2 W|\gg 1,\qquad
 \mathbb E N_2|\mathbb E_2 W|^2\gg
 R^{-2}d_Y^{-12}d_x^{-24}=L^{2+24\alpha-o(1)}.}\tag{1}
$$

In fact choose a single function $0\le f_{P,Q}\le\nu$ for the four copies of position 2, allowed to depend only on the increments $P,Q$. With $F_2=\prod_{ij} f_{P,Q}(r_2\delta a_{\sigma_2,ij})$, one can achieve

$$
 \mathbb E F_2 W\gg 1.\tag{2}
$$

These statements do not use an assumption about prime tuples. They show the limitation of estimating the twice-squared expression separately for each increment pair using only support and size.

## 2. Fibers with one available start

A **source** has all four starts in the box, all 16 distinguished labels screened through $Y$ and the 24 remaining labels screened through $x$. Its probability is at least a constant times
$$
 D=d_Y^{16}d_x^{24}.\tag{3}
$$
We may insist on generic offsets in the following precise sense. The 40 centers are distinct. For each pair of distinguished centers of different slopes, their difference must differ from each of the differences within the four position-3 centers. Also, the four-point set
$$
 T_3^*=\{0,\sigma_3P, (\sigma_3-\sigma_1)Q,
                   \sigma_3P+(\sigma_3-\sigma_1)Q\}
$$
is not a translate of the corresponding four-point set for position 2 or 4.

All discarded offset equalities cost $O(R^{-2})$ in total before weighting. Indeed $V,P,Q$ have independent formal coefficients on the underlying offsets, so a nonzero linear relation over $\mathbb Q(\delta)$ fixes at least one lattice variable. Differences across slopes have a nonzero coefficient of $V$. As formal sets in the $P,Q$ coordinates, two four-point sets could be translates only if $|\sigma|$ and $|\sigma-\sigma_1|$ agreed for their two slopes. These distances determine the slope because $\sigma_1\ne0$. For every candidate bijection some nontrivial relation is therefore required.

To obtain (3), apply the [single-entry residue calculation](trace_limit.md#3-how-often-an-entry-passes) with only two doubled offsets. Restrict $T_0^i$ to a rectangle of side $R/10$ about $(R/2,0)$ and the others to squares of side $\lfloor R/1000\rfloor$ next to the origin. The four starts are in the box. The low-prime normalized average is bounded below by a positive constant by the same tiling and local choices. The exceptional equalities just discussed are removed from that **low-prime** average, whose integrand is at most $L^{o(1)}$. Distinct centers give the uniform high product $1+o(1)$. The unconditioned lattice block estimate transfers the product with relative error tending to zero and negligible absolute error.

For fixed increments $P,Q$ pin $A=U+\sigma_2 V$, so the entire collection of position-2 labels is fixed. Every other realization with that projection has $V'=V+h$ and $U'=U-\sigma_2 h$. Thus it changes every center by $(\sigma-\sigma_2)h$. There are $O(R^2)$ possible $h$ in the fixed-denominator lattice, also when $C$ and the absolute context are allowed to vary.

For a given generic source, call a nonzero displacement a competitor if the 12 moving distinguished labels would all pass the $Y$ screen. We may ignore the other 24 tests on the competitor. Check only realizable displacements, or as an upper bound impose the necessary residue tests outside a finite set of denominator primes. We claim the probability of a generic source with any competitor is $o(D)$.

* For a fixed generic offset tuple, all but a bounded number of nonzero $h$ produce 12 distinct moving centers avoiding the 40 source centers. Indeed equality to a source center fixes $h$, as does coincidence across moving slopes. Within each moving slope distinctness already holds. For these displacements the joint upper bound from the same residue calculation is $L^{o(1)} D d_Y^{12}$ per displacement. This uses the pointwise low-prime bound only. The estimate is uniform since all cleared differences have norm at most $L^{O(1)}$.
* For each exceptional nonzero displacement, at least one of the four moving position-3 centers lies outside the original **16 distinguished centers**. Otherwise all four must land at one slope by genericity of the differences. Only a slope with four copies could accommodate them, and only position 3 has the right translated shape. A finite nonempty set in a characteristic-zero vector space admits no nonzero translation preserving it. This contradicts $(\sigma_3-\sigma_2)h\ne0$. The new center could already be one of the 24 source screens, in which case it still adds the condition from $x$ to $Y$. Its joint upper bound with the source is therefore at most $L^{o(1)}D d_Y/d_x$.

The total cost divided by $D$ is at most
$$
 L^{o(1)}(R^2 d_Y^{12}+d_Y/d_x)
 =L^{-2+o(1)}+L^{-(1-\alpha)+o(1)}=o(1).
$$
The residue argument is legitimate even when the exceptional displacements depend on the offsets, since their equations involve only center differences and hence are independent of $C$. Errors from the lattice comparison absorb all the polynomial factors in $L$ here.

## 3. Consequences of isolation

On the remaining sources, fixing everything except $T_2$ leaves just one nonzero term in $W$. Indeed changing $T_2$ changes $V$ by a nonzero multiple of that change while preserving $A$. At that term $N_2=d_Y^{-4}$ and $W\asymp d_Y^{-12}d_x^{-24}$ is positive, since $d_x/d_z\to0$. In the first moment, the sum of absolute conditional means retains the full contribution of these sources. For the second moment the square over that fiber costs a factor $R^{-2}$ relative to averaging $W^2$. Multiplication by (3) proves (1).

For (2), fix $P,Q$ and collect projections $A$ of all the isolated sources. At any such projection every contributing realization has the same $U,V$, since a different $V$ would give a competitor. Consequently every nonzero $W$ there is positive and has the same labels. Let $T$ be the set of four translations at position 2, so its centers are $A+T$. Color the finite set of source projections so that projections differing by a nonzero member of $(T-T)+(T-T)$ have different colors. At most 25 colors suffice by the greedy algorithm since the difference sum has at most $5^2$ members including zero. Keep the color class $\mathcal A$ with largest source weight. Define $f_{P,Q}$ to be $\nu$ on $r_2\delta(\mathcal A+T)$ and zero elsewhere. If there is no isolated source take it zero.

If the four factors survive this mask, the set of centers $A'+T$ lies in $\mathcal A+T$. Two of its members cannot arise from different selected projections by the coloring rule. Hence all come from one $A\in\mathcal A$, giving $A'+T=A+T$ and $A'=A$. The mask thus retains at least a twenty-fifth of the isolated source weight without any negative contributions. Averaging over increments proves (2).

The loss occurs even at the level of one conditional absolute value. Cutting large trace contributions later leaves this obstruction intact. An argument exploiting a single fixed function across varying $P,Q$, or an estimate using more than support and size of the prime labels, is still possible.

## 4. At low cutoffs the conditional absolute value loses all cancellation

For $0<\alpha<1/4$ there is a sharper diagnosis. There are numbers $M_L\asymp1$ such that
$$
 \mathbb E N_2 W=o(1),\qquad
 \mathbb E N_2|\mathbb E_2 W|=\mathbb E N_2|W|+o(1)=16 M_L+o(1).\tag{4}
$$
This concerns the rough majorant experiment, in which the signed average is computable. The loss therefore occurs even when the signed cancellation one wants actually holds.

First expand the four differences. In each term a selection of the four starts has all six remaining tests extended to $x$, the others only through $z$, with the corresponding normalizations. All 16 distinguished labels retain the $Y$ cutoff. The low factors through $z$ are common to all terms. Call their independent-residue expectation averaged over generic offsets with the four box indicators $M_L$. The argument of §2 bounds it above and below by positive constants. For a generic offset tuple the normalized high product is $1+o(1)$ uniformly. Thus all 16 unsigned expansion terms on generic offsets have expectation $M_L+o(1)$.

To remove the generic restriction, note that nongeneric offsets with no coincident centers cost $O(R^{-2}L^{o(1)})$. For exact coincidences the 40 formal coefficient vectors on $(V,P,Q)$ have the form
$$
 (\sigma,i\sigma,j(\sigma-\sigma_1)).
$$
Identify centers by projection modulo the span of the actual coincidence equations. At rank $r$, the offsets have probability $O(R^{-2r})$ by pivoting. There are only finitely many systems. Retain one strongest test per center. The remaining normalized residue product costs $L^{o(1)}$, and repetitions cost at most one power of $L$ per distinguished test and $\alpha$ per other test.

At rank one, at least nine distinguished centers and twelve additional centers survive. If the direction removed has nonzero first coordinate, write $V=tP+sQ$ in the quotient and fix $i$ with $t+i\ne0$. Then the first of the two surviving coefficients, $(t+i)\sigma$, distinguishes all slopes, and the second distinguishes both $j$ values unless $\sigma=\sigma_1$. This gives nine distinguished and twelve further images. If the direction has zero first coordinate, slopes remain distinct. Every slope except $0,\sigma_1$ has a rectangle of translations spanning both other coordinates, with at least two images remaining. At least one of $0,\sigma_1$ keeps both translations since their difference vectors are independent. The same counts follow. Thus the rank-one loss is at most $7+12\alpha<10$. At rank two at least two distinguished images remain since their formal points affinely span dimension three. The loss is at most $14+24\alpha<20$. At rank three even $16+24\alpha<30$. These bounds accommodate any selection of shortened tests by monotonicity of the duplication cost. This proves that nongeneric offsets are negligible.

The signed terms now cancel to $o(1)$. For one difference write its two nonnegative terms as $D_x-D_z$. With $a=(d_x/d_z)^6=o(1)$ we have $|D_x-D_z|=(1-2a)D_x+D_z$ by nesting. The absolute product therefore averages to $(2-2a)^4M_L+o(1)=16M_L+o(1)$.

Finally the isolation argument in §2 works for **each** of the 16 unsigned terms, replacing the 24 full screens in (3) by the selected mix of $x$ and $z$ screens. Generic competing displacements still cost $R^2d_Y^{12}L^{o(1)}$ relatively and exceptional displacements at most $d_Y L^{o(1)}/d_x$. Thus the whole absolute contribution from terms with any competitor is $o(1)$. On each other contributing fiber only one value of $T_2$ can make $W$ nonzero. There the absolute value commutes with the inner average. This proves (4).

**With actual prime inputs at the remaining two endpoints.** For the same $0<\alpha<1/4$, replace $N_3,N_4$ in $W$ by the corresponding four-copy products of any functions bounded in absolute value by a fixed constant times $u\nu$. Denote this replacement by $W_f$. Then uniformly

$$
 \mathbb E N_2 |\mathbb E_2 W_f| = \mathbb E N_2 |W_f|+o(1).
$$

Indeed the triangle inequality can lose only on fibers with at least two nonzero entries. Each contributing entry there is either nongeneric or admits a competitor. The power savings just proved for the absolute contributions of these entries absorb the factor $O(u^8)=L^{o(1)}$ from the two endpoint products. This includes the actual normalized prime functions at 3 and 4. The size of the resulting absolute moment for those functions is unknown. The statement shows that bounding the inner average in absolute value at this stage can exploit essentially no cancellation.

[Lean](../../lean/Isolation.lean) checks the single-nonzero-term identity for scaled integer sums and the exponent arithmetic, with [this record](../../lean/records/isolation.txt). The [finite geometry check](../checks/check_isolation.py) considers every choice of the first slope and remaining three slopes, and every possible rank-one direction generated by two centers. The [output](../checks/check_isolation.txt) includes 288,288 such combinations. These checks do not prove the residue estimates or the asymptotic claims.
