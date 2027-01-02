# Why the same trace estimate stops at three primes

**Analytic draft.** In the [joint comparison](joint.md), the particular averaged trace used to control errors actually grows for four prescribed prime readings. The same lower bound explains the endpoint exponents for two and three readings. This rules out simply taking longer fixed cycles in that argument. It gives no lower bound on the prime correlation error itself.

## 1. Size of the obstruction

Retain the parametrization of [the joint comparison](joint.md#2-removing-one-or-two-genuine-prime-conditions-by-squaring), now for $d=2,3,4$ actual prime positions in addition to the prime step. Form the same kernel after $s=d-1$ squarings. We analyze the kernel directly, without needing any upper estimate on the error incurred during those squarings. Use $x=\exp(L^\alpha)$, $0<\alpha<1$, $u=(\log\log L)^{1/(100n)}$, $y=\exp(L/u)$ for a fixed even $n\ge4$. Put

$$
 v=2^s,\qquad k=s2^{s-1},\qquad e=(9-s)2^s,\qquad w=v+k+e\alpha.
$$

Each vertex carries $v$ translated tests through $y$. Every edge has $k$ further tests through $y$, and $v$ copies of the centered remaining screen, with $e$ total labels. Let $T$ be that kernel with the two vertex measures, and keep the good contexts of [§3](joint.md#3-separate-exceptional-contexts-before-taking-a-long-cycle). Then

$$
 \boxed{\mathbb E[\mathbf1_{\rm good}\operatorname{tr}((TT^*)^{n/2})]
 \ \ge\ L^{(w-10)(n-1)+10-v-o(1)}.} \tag{1}
$$

| Specified prime readings | $v$ | $k$ | $e$ | Range where (1) diverges |
|---|---:|---:|---:|---|
| 2 | 2 | 1 | 16 | $\alpha\ge7/16$ |
| 3 | 4 | 4 | 28 | $\alpha\ge1/14$ |
| 4 | 8 | 12 | 48 | Every $\alpha>0$ |

The table gives ranges valid for **every** fixed even length $n\ge4$. For a particular small $n$, (1) can already diverge below the listed boundary. Above or at $w=10$ its exponent is at least $10-v>0$ before the vanishing correction. In particular the strict bounds in the two- and three-position result are sharp for making this trace small.

[Lean checks the exponent inequality](../../lean/TraceLimit.lean) for integer-scaled weights, including all three ranges above. Here the input weight after clearing denominators is $w$ times a common denominator. This finite inequality applies also over the reals by direct subtraction as in (1). The analytic lower bound is separate. [Record](../../lean/records/tracelimit.txt).

## 2. A positive contribution even with signs in the kernel

Include the square roots of the two vertex measures in a matrix $M$ with ordinary Euclidean norms, giving the same nonzero singular values as $T$. Pointwise,

$$
 \operatorname{tr}((MM^*)^{n/2})
 \ge\sum_i\left(\sum_j|M_{ij}|^2\right)^{n/2}
 \ge\sum_{i,j}|M_{ij}|^n .
$$

Indeed apply convexity of $t^{n/2}$ to each diagonal entry in the spectral decomposition, then sum. This avoids assuming that a subset of terms in the signed cycle expansion supplies a lower bound.

Consider one entry with both offsets uniform in the original coordinate squares of side $R$. Suppose that all $v$ starts in that entry lie in the box, every one of its $2v+k$ distinguished labels passes through $y$ and all $e$ remaining labels pass through $x$. Each centered factor in the kernel now has absolute value

$$
 d_z^{-(9-s)}\left((d_z/d_x)^{9-s}-1\right)
 \ \ge\ \tfrac12 d_x^{-(9-s)}
$$

eventually. Each vertex measure contributes $R^{-1}d_y^{-v/2}$ after taking its square root. Thus

$$
 |M_{ij}|\gg_n R^{-2}d_y^{-(v+k)}d_x^{-e}.
$$

## 3. How often an entry passes

Over the paired context offsets, the two remaining single offsets and the corner $C$, the event in §2 together with goodness has probability at least a constant times

$$
 d_y^{2v+k}d_x^{e}. \tag{2}
$$

Here are details since mere existence of a large entry would be insufficient. Restrict both copies of $T_0$ to a small rectangle about $(R/2,0)$ of side $R/10$. Restrict all other offsets to squares next to the origin in their permitted boxes of side $\lfloor R/1000\rfloor$. These restrictions cost only fixed factors and ensure all starts lie in the half-box even after adding the $\delta r_jT_j$ terms. Optionally restrict $C$ to a fixed interior sector of the positive annulus to keep all steps away from its boundaries.

All $2v+k+e$ formal labels are distinct as linear forms with common coefficient one on $C$, after dividing the readings by their fixed multipliers. The coefficients of the last two variables distinguish slopes. For one slope, different choices of relevant context bits change a nonzero coefficient on an independent variable. Thus coincidences of their actual centers and failures of goodness cost $O(R^{-2})$ in offset probability. We remove these from the offset average of the **normalized low-prime factors** only, where the pointwise cost is $L^{o(1)}$.

As in [§4 of the joint comparison](joint.md#4-the-long-cycle-with-several-translations-per-slope), the average of the low factors is a product up to $1+o(1)$ by tiling the restricted rectangles. Outside finitely many primes its normalized field factors are $1+O_d(Q^{-2})$ for a field of size $Q$, by pairwise linear independence. Each of the finitely many other factors is strictly positive. Indeed take $C=1$ and all offsets zero modulo the rational prime, except at 3 where both copies of $T_0$ are 1. Then the step is a unit and every reading has unit norm. At 3 this follows from $3\nmid m_j$, and elsewhere from the norm $3r_j^2$ with $r_j\in\{\pm1,\pm3\}$. Hence the normalized low product has a positive lower bound.

For each retained offset tuple, the normalized high product tends to one uniformly by the cleared-difference bound. The block comparison for the unconditioned corner transfers this estimate with relative error tending to zero and a negligible absolute error, exactly as for the upper estimate there. This gives (2).

There are $R^4$ entries. Combining §§2–3 gives a lower bound by a constant times

$$
 R^{4-2n} d_y^{2v+k-n(v+k)} d_x^{e(1-n)} .
$$

Substitute $R\asymp L^5$, $d_y=L^{-1+o(1)}$, $d_x=L^{-\alpha+o(1)}$ to prove (1).

**Implication.** This estimate concerns the trace averaged *before* taking the $n$-th root. It does not preclude a smaller bound for the original signed average, or even for the average of the root. Removing diagonal terms from a trace without a replacement inequality would lose the operator bound. A successful extension needs to address that loss or avoid the repeated entries earlier.

Two follow-up drafts study [taking the root first](isolated.md) and [stopping after two squarings](isolation.md). Both find obstructions for the upper weights. A [different comparison](windows.md) keeps the same rows and averages over separate divisor ranges instead.
