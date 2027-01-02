# How much does screening change a prime column?

**Analytic draft for review.** Fix a genuine prime step and ask how many starts have a prime reading at a specified position while all nine other readings pass a divisor screen. We compare two very different screens in mean absolute error over the prime steps. The argument preserves variation between steps. It does not determine how large the original prime column is.

## 1. Statement for genuine prime steps

Take the [ten readings](../README.md#definition-and-conjecture), $q=2$, $L=\log S^2$, $R=\lfloor t L^5\rfloor$ and $t>0$ fixed. Let $h$ be a uniform eligible prime in $(S^2,4S^2]$ with positive representative $H$. Write $\delta=\sqrt{-3}$, $\mathcal R=\mathbb Z[\delta]$, $E_j=m_j Z+r_j\delta H$, $\sigma_j=m_j/r_j$ and $n_R=R(2R+1)$. We call $E$ screened through $w$ if no rational prime at most $w$ divides $N(E)$.

Let $C_{i,w}(h)$ count geometrically admissible starts with $N(E_i)$ prime and every other reading screened through $w$. Use the [local factors](../prior/RADIUS.md#1-counts-and-normalizations)

$$
 L_w=\rho^{-1}\prod_{p\le w} t_p,\qquad d_w=c_*/L_w,\qquad
 V(w)=\prod_{p\le w} v_p,\qquad \theta_w=L_w/L,\qquad
 M_w=n_R V(w)\theta_w .
$$

Here $c_*=2/(3\rho)$, $d_w$ is the product of unit fractions in the order through $w\ge3$ and $L_w\asymp\log w$. The factor at 2 in the order accounts for the numerator $2/3$ in $c_*$. Choose any fixed $0<\epsilon<1$ and set

$$
 z=\frac{\log L}{\sqrt{\log\log L}},\qquad x=\exp(L^{1-\epsilon}).
$$

For each of the ten positions the comparison is

$$
 \boxed{\mathbb E_h\left|\,\frac{C_{i,x}}{M_x}-\frac{C_{i,z}}{M_z}\,\right|=o(1).} \tag{1}
$$

The $z$ screen is short enough to impose by one modulus much smaller than the start box. The $x$ screen includes primes far larger than that box. See [the application to coverage](columns.md).

## 2. Two prime endpoints

We first prove

$$
 \mathbb E_h|C_{i,x}-(d_x/d_z)^9 C_{i,z}|=o(n_R d_x^9/L). \tag{2}
$$

Insert an arbitrary real weight $\xi(H)$ of magnitude at most one before averaging the signed difference. Uniformity permits choosing the sign separately for each step. Take $A=H$ and $B=E_i$. Choose a lattice point $C$ uniformly in $S-4R<|C|\le2S+4R$, then offsets $U,W$ independently in the coordinate boxes $[0,R)^2$ and $[-bR,bR]^2$, respectively. Put

$$
 A=C+U,\qquad B=r_i\delta C+W,\qquad Z=(W-r_i\delta U)/m_i.
$$

Take $b=3|r_i|+m_i+1$. Each target $(H,Z)$ has exactly $R^2$ representations, one for each $U$. On our support $N(B)\asymp S^2$. Use weights

$$
 f(A)=\xi(A)(L/c_*)\mathbf1_{N(A)\text{ prime}},\qquad
 g(B)=(L/c_*)\mathbf1_{N(B)\text{ prime}},
$$

setting $f=0$ outside the original positive step shell. Norm equalities within a row or with $h$ can be ignored at this stage. For each nonzero $Z$, each equality gives a nonzero polynomial of degree at most two in the two coordinates of $H$, hence $O(S)$ points by slicing. The polynomials are nonzero since the slopes are distinct and $3r_j^2\ne1$. All readings exceed seven for large $S$. The error after any fixed power of $L$ in normalization is negligible.

Let $K$ impose $Z\in B_R$ including integrality, and screening through $z$ on the remaining nine readings, divided by $d_z^9$. Write $P$ for the product of their indicators of avoiding divisors in $(z,x]$, times $(d_z/d_x)^9$. From the multiplicity and $\asymp S^2/L$ possible prime steps, (2) follows from

$$
 \mathbb E f(A)g(B) K(P-1)=o(1). \tag{3}
$$

All high tests make sense via invertible denominators even off the integrality condition. Their centers as functions of the offsets follow from

$$
 E_j/(r_j\delta)=C+(1-\sigma_j/\sigma_i)U+(\sigma_j/\sigma_i)W/(r_i\delta).
$$

Thus each pair of endpoints carries nine marks on its affine line with fixed, mutually different parameters other than zero and one. Endpoint centers are $U,W/(r_i\delta)$.

## 3. Averaging around a cycle

Choose a fixed even $n\ge4$ as in §4. Put $u=(\log\log L)^{1/(100n)}$, $y=\exp(L/u)$, so $z<x<y$ eventually. Weight each offset measure by $\nu(D)=\mathbf1_{D\text{ screened through }y}/d_y$ at its endpoint $D=A,B$. The ratios $f/\nu,g/\nu$ are $O(u)$, taken as zero on zero weights. Denote the two masses by $m_A(C),m_B(C)$. Both have bounded second moments over $C$. For unequal offsets this follows by the two-center calculation below without marks. Equal offsets cost $O(L/R^2)$ by the one-center estimate.

With these finite measures let $T_C$ have kernel $K(P-1)$ from right to left. The $n$-th power of its operator norm is bounded by $\operatorname{tr}((T_CT_C^*)^{n/2})$, the sum of $n$-th powers of the singular values. Cauchy–Schwarz on the endpoint vectors followed by Hölder in $C$ bounds the absolute value in (3) by

$$
 O_n(u^2)\left(\mathbb E_C\operatorname{tr}((T_CT_C^*)^{n/2})\right)^{1/n}.
$$

Indeed $\sqrt{m_A m_B}$ has bounded second moment. The trace expands into an alternating cycle of $n$ independent offset variables given $C$, one factor $\nu$ at each vertex and $K(P-1)$ on each edge. Expand just the $n$ differences.

**Residue comparison.** Fix the offsets. Impose the low conditions exactly modulo $Q=36\cdot25\prod_{5\le p\le z}p=L^{o(1)}$, with primes in the product. Extra powers at 5 allow division by $m_i$. The box and integrality indicators depend only on offsets. For the high primes use the [block comparison](../prior/BOUNDED_FACTORS.md#3-a-uniform-comparison-for-tuples) on unconditioned $C$ as in [the four-corner argument](pair.md#4-extending-the-screen-by-four-corners). At each ideal use only the active labels, at most $10n$ excluded residues. With block order $\lfloor u/16\rfloor$ the support in ideal norm is at most $y^{4\lfloor u/16\rfloor+4}\le S^{1/2+8/u}$. For each ideal the number of resulting classes, including low classes, is $S^{o(1)}$. Tiling the annulus by a residue lattice costs $O(1/S)$ in probability per class. For ideals prime to $Q$ the lattice is a translate of the corresponding ideal intersected with the order and scaled by $Q$, of bounded shape since the maximal order is principal and the order has index two. This gives relative error $O_n(\exp(-c_n u\log u))$ in the product model plus negligible absolute error even after powers of $L$. Inert primes above the square root of each cutoff omitted by norm truncation cost $O_n(x^{-1/2}+y/S)$ before normalization by the single-class bound. This too absorbs every fixed power of $L$.

The low factor, common to the expansion, includes the vertex unit indicators divided by $d_z$ apiece. Its pointwise size is $(\log z)^{O_n(1)}$. Its average is bounded. To see this, drop the offset box and integrality restrictions for an upper bound, bounding the finitely many problematic prime factors by constants and retaining only the regular prime tests. Given $C$, offsets are independent and uniform modulo $Q$ up to relative $1+o(1)$ by tiling. Conditional on units at a regular residue field of size $q'$, each edge excludes nine distinct nonzero ratios of endpoint values. Ratios for any two different edges are independent, also when they share one endpoint. Thus the survival fraction is $1-9n/q'+O_n((q')^{-2})$. Normalization cancels the linear term. The product is bounded.

If all centers are distinct, the high part of each term is $1+O_n((\log\log L)^{-1/2})$ uniformly. Away from primes dividing the product $\Delta$ of cleared nonzero center difference norms, the normalized factors are $1+O_n(p^{-2})$. Elsewhere they are $1+O_n(1/p)$. Since $\Delta\le L^{O_n(1)}$,

$$
 \sum_{p>z,\ p\mid\Delta}\frac1p\ll_n \frac{\log L}{z\log z}\ll_n(\log\log L)^{-1/2}.
$$

The constant terms cancel in the expansion. The bounded average of the common low factor gives an error $O_n((\log\log L)^{-1/2}+\exp(-c_n u\log u))$ before the $n$-th root.

## 4. Repeated centers and long cycles

Represent the formal vertices by the standard basis in dimension $n$, over $\mathbb Q(\delta)$. They lie in the affine hyperplane of coordinate sum one. Take the full set of marks even when expanding a term that omits some of them. Each coincidence between two formal points gives a linear relation on at most four vertices. At rank $r>0$ the probability of that system is $O_n(R^{-2r})$. Indeed the independent offsets have maximum point probability $O(R^{-2})$ each, and the $r$ pivot values are fixed by the others, even for the differently scaled right offsets. There are only finitely many possible systems for fixed $n$.

After identifying identical centers, keep just the strongest test on each. The remaining distinct centers satisfy the preceding estimate. Each discarded vertex costs $O(L)$ and each discarded mark $O(L^{1-\epsilon})$ in the normalization. The cost cannot increase by omitting any tests. To bound it we can retain any one image representative in calculating lost exponents, since keeping the strongest minimizes the cost.

Let $w=1+9(1-\epsilon)$. Quotient the formal affine configuration by the span of the relations. Its dimension is $n-1-r$, and images coincide precisely when the associated centers coincide. Cut one edge and traverse the resulting path. There are $n-r$ vertices, including the first, that increase the affine span of those already visited. Each such new vertex after the first gives its own image and all nine marks of the incoming edge. These are distinct and outside the previous span since no mark is an endpoint. At each of the other $r$ vertices simply discard the vertex and all incoming marks for an upper bound. This costs at most $wr$ powers. The cut edge costs at most $w-1$ more.

If $n>8r$, choose the cut more carefully. A basis for the relations touches at most $4r$ coordinates, hence at most $8r$ edges have a touched endpoint. Cut an untouched edge. Both endpoint coordinates survive unchanged in the quotient. Every one of its marks has two nonzero entries there, unique to that mark. No extra loss is needed.

If $n\le8r$, choose the even length in advance so that $(10-w)n>8(w-1)$. Then $wr+w-1<10r$. In either case the offset probability $O_n(L^{-10r})$ wins by a fixed power, absorbing the low factor and the powers of $u$. This completes the trace estimate, since $u^{2n}(\log\log L)^{-1/2}\to0$. Thus (3) and (2) follow.

[Lean checks](../../lean/CycleLoss.lean) the last exponent inequality, the existence of a sufficient even length and the clean-cut implication, given the support and loss bounds. For real exponents one may first round the cost down and the weight up to rationals preserving the strict gap, choose a sufficiently large length for these bounds, and clear denominators. The geometric estimates and analytic argument are separate.

For normalization, $V(w)L_w^{10}\to C_{10}>0$. Also $\mathbb E C_{i,z}\ll n_R d_z^9/L$. For the latter use the [tuple upper sieve](../prior/RADIUS.md#4-step-counts-for-a-fixed-tuple) in unconditioned $H$, testing $H,E_i$ through $S^{1/10}$ and the other positions through $z$. Away from exceptional primes there are eleven roots in each split field up to $z$ and two thereafter. The sieve denominator through $(S^{1/10})^{1/200}$ suffices and the exceptional factors average to a bounded constant as in [the pair estimate](pair.md#5-returning-to-individual-steps). Dividing by the prime-step density gives the bound, also for the positive quadrant by positivity. Since $M_w\asymp n_R d_w^9/L$ and $M_x/M_z\sim(d_x/d_z)^9$, this proves (1).

## 5. A separate application with two prime readings

The [two-position lower bound](pair.md) concerns a different experiment. Both prime endpoints there are readings, and the step is only screened. Its four-corner comparison also works with the longer cycle, with $A=C+U,B=C+W$ and the low kernels from that argument. Each edge has one step mark and eight reading marks. Apply §§3–4 with $w=2+8(1-\epsilon)$ and the same choice of sufficiently large even $n$. All other estimates in the two-position argument still apply with $D\asymp_t L^{8\epsilon}$, which absorbs the shared-center term by choosing a sufficiently small exponent in the exceptional product estimate. This permits any fixed $x=\exp(L^{1-\epsilon})$, $0<\epsilon<1$, in that result.

One can also take $R=\lfloor t L^{5+\eta}\rfloor$ for any fixed $\eta>0$ and screen every remaining label, including the step, through $x=y=\exp(L/U_0)$ with a sufficiently large **fixed** $U_0$. In this case $w=10$, the rank cost is $(10+2\eta)r$ and one chooses $(2\eta)n>72$. For the block sieve the support is at most $S^{1/2+8/U_0}$ and we may take $U_0>4000$. The trace argument gives an error

$$
 O_n\big(U_0^2\exp(-c_n U_0\log U_0/n)\big)+o_S(1).
$$

Choose $U_0$ after $n$ so this is smaller than half the positive margin $94/245$ in the pair calculation. The same block estimate bounds the rough-step density above and below by constant multiples of $d_y$. Equal endpoints are already excluded by both kernels at 3. The remaining exclusions and second moment use §5 of the pair calculation, now with $D\asymp_{t,U_0} L^{2\eta}$. Only logarithmic powers change.

Consequently a positive fraction of these **screened lattice steps** have at least a constant times $D$ starts with two genuine prime readings and at most $\lceil U_0\rceil$ prime factors counted with multiplicity at every other label, step included. Indeed each norm is $O(S^2)$ and all its prime divisors exceed $\exp(L/U_0)$. This conclusion gives no lower bound after restricting the steps to primes.

## 6. Transferring fluctuations

The mean absolute comparison in (1) also holds in every fixed finite $L^p$, $1\le p<\infty$. In particular, the first two column estimates in the [coverage reduction](columns.md#3-what-would-finish-the-ten-position-case) can be checked at **either** cutoff. The proof of this strengthening does not require a rate in (1).

Indeed, for any fixed positive integer $j$ and either $w=z,x$ we have

$$
 \mathbb E_h C_{i,w}^j\ll_{j,t,\epsilon} M_w^j .
$$

Expand the left side into ordered starts with repetitions. Join starts sharing any reading center. In a tuple with $a$ connected components, retain only one representative per component. Once they are fixed, at most a constant number of tuples arise because every edge fixes a ratio in a finite set and the paths have length at most $j$. The retained centers are all distinct and nonzero.

Sieve in unconditioned $H$ as at the end of §4, with $1+10a$ labels active through $w$ and $1+a$ genuine prime labels tested further. For fixed $j$ the cutoff $w$ is eventually below every fixed power of $S$, so the lower bound on the sieve denominator uses all of the $w$ range and a fixed positive power of $S$ for the genuine tests. After dividing by the prime-step density, the probability is at most

$$
 O_j\big(W(\Delta)(d_w^9/L)^a\big).
$$

The [exceptional product](../prior/RADIUS.md#3-uniform-bounds-on-exceptional-prime-factors) sums to $O_j(n_R^a)$ on these representatives. Thus the contribution is $O_j(M_w^a)$, sufficient since $M_w\to\infty$. This proves the moment bound.

Apply Hölder interpolation between (1) and the moment bound of any integer order greater than $p$. In particular the difference of any fixed polynomial in the ten normalized column counts evaluated at the two cutoffs goes to zero in mean absolute value by telescoping and Hölder. Factorial second moments have the same comparison since the correction divided by $M_w^2$ has mean $O(1/M_w)$. No values for the common moments, or alignment of the ten labels within a row, follow from the comparison alone.
