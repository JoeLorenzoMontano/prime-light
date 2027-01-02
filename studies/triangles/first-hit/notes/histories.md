# Choosing the earlier divisor tests after seeing the data

**Analytic draft for review.** The [successive comparison](successive.md) admits an additional quantifier. We can choose the earlier windows after seeing the entire prime scale and the rows, provided a fixed positive fraction of the windows are still unused. The next test must still be averaged over many possibilities.

## 1. A simultaneous bound

Use the [window notation](windows.md#1-statement). Let $I_j$ mean passage through window $j$ at all $r$ remaining positions, $I_A=\prod_{j\in A}I_j$, $p_A=\prod_{j\in A}p_j$ and $g_j=I_j/p_j-1$. The empty product is one. Write $C_A$ for the actual count with earlier tests $A$ passed, including the genuine prime requirements and original exclusions. For $j\notin A$ put

$$
 X_{A,j}=\frac{C_{A\cup\{j\}}}{M p_A p_j}-\frac{C_A}{M p_A}.
$$

Fix $0<\beta<1$. Then
$$
 \boxed{\mathbb E_h\max_{|A|\le\beta m}\sum_{j\notin A}X_{A,j}^2\ll_\beta 1.} \tag{1}
$$

The implied constant also depends on the original fixed parameters. Within each history $A$ both counts in the difference may use the same arbitrary signed row weights bounded by one, fixed across all fresh choices $j$. Different histories may use different weights. In fact the bound is uniform over those weights inside the expectation.

Suppose a history $A$ with $|A|\le\beta m$ is chosen using any information, including the full data at $h$. Draw a fresh $j$ with each conditional probability at most $B/(m-|A|)$, given the data and history. Then $\mathbb E X_{A,j}^2\ll_\beta B/m$. This bounds the average conditional squared error over the experiment. It gives no uniform bound at each particular observed history and does not justify deliberately taking its worst next test.

## 2. Centered moments

Choose a fixed positive integer $k$ with $kr(1-\beta)>1$. Use the [nonnegative weights](windows.md#3-upper-weights-on-the-original-grid) with the high cutoff reduced to $P=S^{1/(1000(1+20k))}$, still eventually above $Y$. Keep $\mu(Z)=Q_Z/M$, $T=\sum_Z\mu(Z)$ and define
$$
 T_A=\int (I_A/p_A)\,d\mu,\qquad
 F_{A,ij}=\int (I_A/p_A)(g_i g_j-b_{ij})\,d\mu,\qquad
 b_{ij}=\mathbf1_{i=j}(1/p_i-1)
$$
for $i,j\notin A$. We claim uniformly
$$
 \mathbb E_h |T_A-T|^{2k}+\mathbb E_h|F_{A,ij}|^{2k}
 \ll_k (M p_A)^{-k}. \tag{2}
$$

We detail both estimates because the factor $p_A$ in the denominator controls the number of histories we can allow.

Apply the [prime-step upper bound](windows.md#3-upper-weights-on-the-original-grid) to the whole even power. Expand over $2k$ ordered starts, allowing repetitions, keeping the step weight. Use [the comparison with independent residues](windows.md#4-uniform-comparison-with-independent-residues) with at most $1+20k$ labels. In that proof use $1+20k$ in place of $21$ in the local root and moment bounds. High divisors now cost at most $P^{8(1+20k)}=S^{0.008}$. The low modulus is still $S^{o(1)}$. All exponents in the summable high block tail are fixed once $k$ is fixed. Each centered factor expands into a bounded number of products of screens with absolute coefficients $O_k(1/p_A)$. The bound $p_A^{-1}\le p_{\{1,\ldots,m\}}^{-1}=L^{O(1)}$ leaves the errors smaller than every fixed inverse power of $L$ after summing and normalizing.

Above $x$ and through $Y$, replace the divisibility bits at distinct centers in each field of size $q$ by independent Bernoulli bits of mean $1/q$. Use the same bit for repeated centers and include the step center. Indeed, distinct centers give distinct roots there, as their cleared difference norms are $L^{O_k(1)}$. For a fixed number of distinct roots the difference in probabilities of no hits, any specified single hit, and the aggregate cost of multiple hits are each $O_k(q^{-2})$. The total cost over these fields is $O_k(1/x)$ before multiplication by the polynomially bounded normalization factors. The upper polynomials at primes above $Y$ are independent of the replacement and have bounded joint mean. This again leaves errors smaller than every fixed inverse power of $L$.

Join two of the $2k$ occurrences when they share any reading center, including identical starts. If a vertex is isolated, its extra bits are independent of all the other rows and of every base weight in the replacement model. The factor $I_A/p_A-1$ has mean zero. The alternative factor $(I_A/p_A)(g_i g_j-b_{ij})$ also has mean zero since $i,j$ are fresh. Thus tuples with an isolated vertex vanish.

There remain at most $k$ connected components. For $a$ components keep one root row per component. Write each centered row factor with denominator $p_A$. Its numerator in absolute value is at most a constant times $I_A+p_A$. Bound all nonroot numerators by a constant. The root numerators cost $O_k(p_A^a)$ in expectation after keeping only root survival conditions and the step. This uses disjoint root centers, and the independence of extra bits at those centers from the retained base conditions. To drop the nonroot high weights first use the high block bound from the residue comparison, which controls their joint mean together with the retained weights by a constant times joint avoidance. Pointwise deletion of high weights would be invalid.

Each nonroot is a rational multiple of its root from a fixed finite list by the [shared-center argument](../prior/RADIUS.md#shared-centers). Repetitions just add ratio one. The independent probability of the retained base conditions is at most
$$
 O_k\left(\frac{W(\Delta)}L
       \left[\frac1{L^d(\log x)^r}\right]^a\right)
$$
by the [separated-center calculation](windows.md#5-controlling-the-matrix-on-actual-prime-steps) with $a$ roots. Here $\Delta$ uses just the retained centers and the step. The [exceptional factor](../prior/RADIUS.md#3-uniform-bounds-on-exceptional-prime-factors) sums to $O_k(n_R^a)$ over the roots. Restoring the factor $L$ from the step bound and the denominators, the contribution is therefore
$$
 \ll_k \frac{(M p_A)^a}{(M p_A)^{2k}}\le (M p_A)^{-k}
$$
up to a constant, since $M p_A\ge1$ eventually. This proves (2).

## 3. Uniformity over histories

Uniformly for the allowed histories,
$$
 M p_A\ge 2^{(r(1-\beta)+o(1))m}
$$
by the one-window probabilities and $\log_2 M=(r+o(1))m$. Let $U$ be the maximum of $|T_A-T|$ and $|F_{A,ij}|$ over all allowed indices. Equation (2) gives
$$
 \mathbb E_h U^{2k}
 \ll_k (1+m^2)2^m\,2^{(-kr(1-\beta)+o(1))m}.
$$
Thus $\mathbb E_h(mU)^2=o(1)$. Also $\mathbb E_hT^2\ll_k1$ by the original two-start bound with the reduced high cutoff.

On the measure $(I_A/p_A)\mu$ the Gram matrix of the unused $g_j$ has entries $T_A b_{ij}+F_{A,ij}$. Its maximum absolute row sum is bounded by $O(T_A)+mU$. The selector that imposes actual primality and any allowed weights has squared norm at most $T_A$. The finite Gram inequality therefore bounds the sum in (1) by $O((T+mU)^2)$ simultaneously for every $A$ and every such selector. Averaging proves the claim.

## 4. A run with data-dependent choices

Begin with any history and take $b$ further rounds, always starting a round with at most $\beta m$ windows already used. At each round impose the stated conditional probability cap. For fixed row weights throughout the run let $Y_s=C_{A_s}/(M p_{A_s})$ at the resulting history $A_s$. Pathwise Cauchy–Schwarz gives
$$
 \mathbb E\max_{0\le s\le b}|Y_s-Y_0|^2
 \le b\sum_{s=0}^{b-1}\mathbb E|Y_{s+1}-Y_s|^2
 \ll_\beta B b^2/m.
$$
Thus $b=o(\sqrt m)$ new rounds with bounded $B$ preserve the normalized count up to vanishing mean square error, even after an adaptively chosen long history. That starting value can itself be unknown. For a fixed positive fraction of $m$ rounds the individual errors are controlled on average, but the cumulative bound need not vanish. In particular the natural increasing order, where the next choice has conditional probability one, remains outside the small-error conclusion.

## 5. Histories that track the natural order

There is another way to restrict which histories may be chosen. For each $u=1,\ldots,m$ take a family $\mathcal H_u$ of allowed histories with $u$ unused windows. Specify the families before seeing $h$ and suppose
$$
 |\mathcal H_u|\le m^D 2^{Du}
$$
for a fixed $D>0$. Then (1) still holds with the maximum over the union of these families. The implied constant may depend on $D$. This allows histories reaching the last window, although a vanishing next-test error from diffuse sampling still needs $u$ to diverge.

Indeed (2) holds for every $A$. By telescoping the local products and using $Y^{1/2}<w_m\le Y$,
$$
 M p_{\{1,\ldots,m\}}\asymp
 \left(\frac L{\log w_m}\right)^r\asymp m^{2r}.
$$
Since $p_j\le 2^{-r/2}$ eventually, $M p_A\gg m^{2r}2^{ru/2}$. Choose $k$ so $kr/2>D$. For each history let $U_A$ be the maximum of the centered errors in (2) over its fresh indices. Then
$$
 \mathbb E_h\max_{u,A\in\mathcal H_u}(uU_A)^{2k}
 \ll_{k,D}m^{D-2rk}
 \sum_{u\ge1}(1+u^2)u^{2k}2^{(D-kr/2)u}=o(1).
$$
The Gram row sum has at most $u$ entries, so the proof of (1) applies with $\max_{u,A\in\mathcal H_u}uU_A$ in place of $mU$.

For example, impose all but the final $\min(m,2u)$ windows in natural order and allow any $u$ unused windows in that final group. There are at most $2^{2u}$ choices. A path realizing similar families can process the first half of all windows in arbitrary order, then the first half of the remaining windows, and so on. During a block of size $\lfloor v/2\rfloor$ beginning with $v$ remaining, all unused indices lie in the final $v\le2u$ windows. If a block is randomly ordered, its last few choices can be concentrated. The error bound at a draw with $l$ possibilities chosen uniformly is $O(1/l)$ in mean square. No bound here singles out the next natural window as accurate.
