# Following all earlier divisor tests at the same time

**Analytic draft for review.** This argument keeps the genuine prime step and the conjectured search radius. It estimates the change from one cumulative screen to another uniformly, including when different positions advance at different rates. It applies to three genuine readings in the ten-position problem and four genuine readings in the 22-position problem. The number of rows available at the starting screen remains unknown.

## 1. A bound for a whole range of cutoffs

Use the [general family](result.md#1-the-prediction-and-the-larger-range) with fixed $k=4q+2$, taking $L=\log S^2$ here. Put $R=\lfloor tL^{k/2}\rfloor$ for fixed $t>0$, $n_R=R(2R+1)$, and sample the genuine prime step and positive representative as in [the joint comparison](joint.md#1-statement). Require $d\ge1$ prescribed readings to be genuine primes, with $d<k$. The other positions form a set $I$. At position $i\in I$ require no prime divisor through $w_i$. Write $C(\mathbf w)$ for the count with the original geometric exclusions. Let

$$
 s=d-1,\qquad v=2^s,\qquad
 W=v\left(1+\frac s2+\sum_{i\in I}\alpha_i\right).
$$

Fix $0<\beta<\min_i\alpha_i$, $\max_i\alpha_i<1$ with **$W<k$**. Put $x=\exp(L^\beta)$ and vary all $w_i$ independently over $[x,\exp(L^{\alpha_i})]$. Using [unit fractions](cycles.md#1-statement-for-genuine-prime-steps) $d_w$ and the local survival product $V$, put

$$
 M(\mathbf w)=n_R V(x)\theta_x^d\prod_{i\in I}(d_{w_i}/d_x),\qquad
 D(\mathbf w)=C(\mathbf w)/M(\mathbf w).
$$

The claim for some fixed $c>0$ is

$$
 \boxed{\mathbb E_h\sup_{\mathbf w}|D(\mathbf w)-D(\mathbf x)|\ll L^{-c}.} \tag{1}
$$

Here $\mathbf x$ uses $x$ at every position in $I$. In particular, for any path of increasing cutoffs with $N$ rounds, writing $C_j,M_j$ for successive values, we have

$$
 \mathbb E_h\sum_{j=1}^N
 \frac{|C_j-(M_j/M_{j-1})C_{j-1}|}{M_j}
 \ll N L^{-c}. \tag{2}
$$

The path can even depend on the step. Every earlier test is imposed in these counts. For $N\le L^{c/2}$ the summed error tends to zero. The comparisons use the theoretical scale $M_j$. They say nothing about a conditional fraction when the actual denominator is much smaller than $M_{j-1}$. If $D(\mathbf x)\ge a>0$ and the supremum in (1) is below $a/2$, dividing each summand by $D(\mathbf w_{j-1})$ gives relative errors in the retention factors at a cost of at most $2/a$.

| Positions $k$ | Required primes $d$ besides the step | Condition on $\sum_{i\in I}\alpha_i$ | Common exponent allowed |
|---:|---:|---:|---:|
| 10 | 1 | $<9$ | $<1$ |
| 10 | 2 | $<7/2$ | $<7/16$ |
| 10 | 3 | $<1/2$ | $<1/14$ |
| 22 | 4 | $<1/4$ | $<1/72$ |

For three prime positions out of ten, one remaining position may reach any fixed exponent below $1/2$ if the other six exponents are sufficiently small. In the fourth line the radius is of order $L^{11}$. The estimate does not reach four primes at radius $L^5$.

## 2. A comparison with a power saving

We first prove the bound of (1) with the supremum **outside** the expectation, with some exponent $c_0>0$. Use the [offset representation](joint.md#2-removing-one-or-two-genuine-prime-conditions-by-squaring) with $s+1=d$ reading offsets and the step offset. The formulas there make sense also for $s=0$. In that case take $r_0=1/\delta$ in the cycle rescaling, so the two variables are $\sigma_1 T_0/\delta$ and $-\sigma_1 r_1 T_1$. Each pair $(H,Z)$ has $R^{2d}$ representations within the offset boxes and enlarged annulus. Use the same prime functions $F_0,\ldots,F_{s+1}$, allowing an arbitrary sign of $H$ in $F_0$. Replace the kernel factor $B$ there by

$$
 \mathbf1_{Z\in B_R}
 \left(\prod_{i\in I}\frac{\mathbf1_{E_i\text{ screened through }w_i}}{d_{w_i}}
       -\prod_{i\in I}\frac{\mathbf1_{E_i\text{ screened through }x}}{d_x}\right).
$$

By multiplicity, the count $\asymp S^2/L$ of eligible steps, and $M(\mathbf w)\asymp n_R L^{-d}\prod_i d_{w_i}$, it suffices to show $\left|\mathbb E B\prod_{j=0}^{s+1}F_j\right|\ll L^{-c_0}$. The proportionality factor between the two signed comparisons is independent of $\mathbf w$ by definition of $M$. Norm equalities cost $O(S)$ possible steps per start and are negligible after any fixed powers of $L$.

Put $Y=\exp(L/(\log L)^2)$ and use $\nu_j=\mathbf1_{\text{screen through }Y}/d_Y$ at each distinguished label, so $|F_j|\ll(\log L)^2\nu_j$. Apply the $s$ weighted squarings of the joint comparison successively. At stage $j$, $0\le j<s$, factor out all $2^j$ copies at slope $j$, independent of $T_j$. Use their product of $\nu$ factors as measure in Cauchy–Schwarz, doubling $T_j$ and retaining that measure once. The mass costs $L^{o(1)}$ by §3 below. This leaves the following expectation bounding the $v$-th power of the target up to a factor $L^{o(1)}$.

* At each of the $v$ bit choices of the doubled offsets include $B,F_s,F_{s+1}$.
* At each doubled slope include its $v/2$ copies of $\nu$, ignoring its own irrelevant bit.

With $s=0$ there is no squaring and the second list is empty. We need a power saving for this final expectation.

## 3. Residues around the common corner

For fixed offsets, average over the common lattice corner in the enlarged annulus. Each test is a condition on an integral affine element of the corner with a fixed nonzero leading coefficient. Its center is its translation after dividing by that coefficient. At all but finitely many rational primes, each center excludes one value in each residue field. Use the following estimates also on a cycle of any fixed length.

* For any product of a bounded number of normalized screenings through cutoffs from $x$ to $Y$, the absolute error on replacing the corner by independent uniform residues at the rational primes is $O_A(L^{-A})$ for every fixed $A$. Indeed take the union of failures at each rational prime and use the [low part of the inclusion-exclusion estimate](windows.md#4-uniform-comparison-with-independent-residues) through $Y$. Its mean sum is $O(\log L)$, truncation order $O_A(\log L)$ suffices and the squarefree modulus is at most $Y^{O_A(\log L)}=S^{o(1)}$. Tiling in the enlarged annulus works unchanged. Increase the requested saving before multiplying by the normalizations.
* Distinct centers cost at most $L^{o(1)}$ after normalization. Outside the finite exceptions and the primes dividing cleared center differences, the local ratios to independent unit fractions are $1+O(p^{-2})$. At exceptional primes the ratios are at most $1+O(1/p)$ apart from a fixed factor. The product of nonzero cleared difference norms is $L^{O(1)}$. Primes up to $\log L$ therefore cost at most a power of $\log L$ even by the harmonic sum over integers, and above $\log L$ the sum of exceptional reciprocals is bounded. For repeated centers retain a strongest test, paying at most $O(L)$ per discarded distinguished test and $O(L^{\alpha_i})$ per discarded ordinary test. When counting losses we may designate any one representative at a repeated center. Keeping the strongest cutoff can only reduce the lost exponent. At the fixed exceptional primes retain a constant upper bound.
* For distinct centers and any nonempty product of differences $B$, the signed expectation with the other screens is $O_A(L^{-A})$. In the expansion the restrictions through $x$ are identical. Above $x$ there are no exceptional primes eventually. Every normalized high product equals $1+O(1/x)$, independently of which terms occur. The constant terms cancel and the low product is at most $L^{o(1)}$. This cancellation is why we start at $x$.

The pulled-out masses in §2 involve at most $v$ copies. Any coincidence fixes one offset given the others, so costs probability $O(L^{-k})$, absorbing the pointwise bound $O(L^v)$ since $v\le W<k$. With distinct centers use the second estimate above.

## 4. Coincidences before the cycle

Call the doubled offsets the context. A bad context has two identical translations at one slope for distinct relevant bit choices. Every such equality is a nonzero linear relation over $\mathbb Q(\sqrt{-3})$ between the paired offset differences. A fixed rank-$a$ system costs $O(L^{-ka})$ by pivoting. The total pointwise exponent of the product in §2 is at most

$$
 A=2v+sv/2+v\sum_i\alpha_i=W+v<2k .
$$

Rank at least two is thus harmless. At rank one an additional coincidence between different slopes costs $O(L^{-k})$ conditionally, because the coefficients of the two last offsets distinguish the slopes. This is harmless for the same reason.

At rank one without different-slope coincidences, a translation at one slope has multiplicity at most two. In fact the relevant vertex bits form a binary cube. Differences of colliding bit vectors, after coordinatewise multiplication by the nonzero slope coefficients, must lie in the one-dimensional relation space. With irrelevant bits removed this multiplication is injective. A line contains at most two vertices of a binary cube, by projecting onto a varying coordinate. Thus on each slope at most half its tests are lost. The second estimate in §3 bounds the contribution of these contexts by $L^{-k+A/2+o(1)}$, again a power saving. This argument is needed when $d\ge4$.

## 5. The cycle and the uniform bound

On good contexts use the [two-endpoint operator](joint.md#4-the-long-cycle-with-several-translations-per-slope), with $v$ distinguished weights per vertex, $sv/2$ on each edge, and $v$ ordinary factors of each type per edge. The product of the two endpoint masses has expectation $L^{o(1)}$ on good contexts. Indeed same-slope coincidences are excluded. Other coincidences cost $O(L^{-k})$ and after averaging the corner lose at most $v$ tests as each of the two lists has $v$ distinct centers. Cauchy–Schwarz therefore bounds the remaining expectation up to $L^{o(1)}$ by the $n$-th root of the expected good-context trace of $(TT^*)^{n/2}$, with $T$ the weighted kernel and $n\ge4$ fixed even.

Expand the cycle with the same context. For distinct centers use the signed estimate of §3. For coincidences the [cut argument](cycles.md#4-repeated-centers-and-long-cycles) gives loss at most $Wa$ at rank $a\ge1$ when $n>8a$, and at most $Wa+W-v$ otherwise. To see this, quotient the space of vertex coefficients by the span of the linear parts of the coincidence relations. Traversing a path, each new affinely independent vertex adds new vertex labels and incoming edge labels. The slopes have distinct affine coefficients, and at equal slope the translations are distinct. Each dependent vertex with its incoming labels costs at most $W$. If $n>8a$, a basis of the relations involves at most $4a$ vertices, so one can cut an edge missing that support and its labels are unique. Otherwise charge the cut separately.

Write $\delta_1=k-W>0$. Choose even $n\ge\max(4,16(W-v)/\delta_1)$, so $(k-W)n>8(W-v)$. The probability cost $O(L^{-ka})$ for each possible system beats every such loss by a fixed power, so the cycle gives the required power saving after taking both roots. In fact the net exponent saving is at least $a\delta_1/2$ before the subpower costs on a rank-$a$ cycle. The context savings before subpower costs are at least $\delta_1$ because $k-A/2\ge\delta_1$. We may take $c_0=\delta_1/(4nv)$.

Finally, $\mathbb E_h D(\mathbf x)\le L^{o(1)}$ by the single-row bound of §3 applied to the original step variable, majorizing the step and the $d$ prime indicators by the $Y$ screen and paying the logarithmic factors. In each coordinate choose a grid of the monotone ratios $d_{w_i}/d_x$ with successive multiplicative gap $1+O(L^{-\eta})$. Each jump is $O(1/x)$ in relative size, and the entire ratio has logarithmic range $O(\log L)$, so $O(L^\eta\log L)$ points suffice including endpoints. At grid points sum the fixed-endpoint bound. Off the grid bracket both count and denominator by the two opposite corners. The expected supremum is at most

$$
 O\left((L^\eta\log L)^{|I|} L^{-c_0}+L^{-\eta+o(1)}\right).
$$

Taking $0<\eta<c_0/(|I|+1)$ proves (1). The triangle inequality gives (2). Nothing here takes the screens to a fixed power of $S$ or estimates the initial genuine prime counts from below.
