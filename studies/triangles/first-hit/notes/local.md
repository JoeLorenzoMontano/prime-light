# Error at one integer radius

**Analytic proof draft for review.** Assume $0\le\epsilon\le1/6$. The [two-mark argument](two-marks.md) yields a pointwise estimate on the original grid, before any limit or interpolation. Write D²=L^k, σ=S^{-1/100} and R=⌊tD⌋ for 0<t≤T. Write P for probability over the usual prime shell, F for the true first radius and C for the deterministic one-row correction at 1/2−ε. Both radii are set to infinity beyond R. Uniformly for each integer 1≤r≤R,

    P(C≠F and r in {C,F})
      ≪ (r/D²)(r²/D² + L^{-4})(ε+σ)².                         (1)

In particular this bounds |P(C=r)−P(F=r)| separately at every r. The factor r/D² is the natural mass of one square boundary. One also has

    P(F=r) ≤ P(some cube-root survivor on the boundary r) ≪ r/D².  (2)

No matching lower estimate is claimed. The extra factor r²/D² in the main error of (1) reflects two different rows before or at that radius. Away from the L^{-4} shared-center term, summing to any cap tD saves a further factor t² on the previous O(t²(ε+σ)²) estimate.

## 1. The exceptional product with one radius pinned

Consider any fixed j distinct starters, all of radius ≤r, one required to be on the boundary r. Fix their shared-center configuration as in [the shared-center bound](../prior/RADIUS.md#shared-centers), with b connected components. In the component containing the boundary site use that site as the root. Every other component root has radius ≤r. The number of unrestricted root choices is O_j(r^{2b−1}). On the allowed roots, for every fixed power h of the exceptional weight,

    ∑ W(Δ)^h ≪_{q,j,h} r^{2b−1}.                               (3)

Use Hölder to reduce to a fixed power of the product for one nonzero cleared difference U in Δ. If a free full-box root occurs, use the [exceptional factor estimate](../prior/RADIUS.md#3-uniform-bounds-on-exceptional-prime-factors) for that root, fixing all others. Otherwise the pinned root occurs with nonzero coefficient. Split its square boundary into three sides, a=r and b=±r. On each side one integer coordinate varies over an interval of length O(r). The polynomial N(U) in that coordinate is quadratic with nonzero integer leading coefficient, a square or three times a square. Its prime divisors in the leading coefficient are in the fixed exceptions. At a regular prime there are at most two roots. Thus for squarefree d supported on the regular primes the number of coordinates with d|N(U) is at most

    O(2^{ω(d)}(r/d+1)).

Restrict to 0<N(U)≤C r², also when relaxing the other restrictions. Expand the fixed power of the product using local bounds 1+C′/ℓ. The sum over the varying coordinate is

    ≪ ∑_{d≤Cr²} C″^{ω(d)} (r/d²+1/d) ≪ r.

For example C″^{ω(d)}≪_{C″}d^{1/4} by separating the finitely many primes below (C″)^4. The first series converges after removing r and the second is O(√r). Summing the fixed root choices and applying Hölder gives (3). This proof also works with any fixed number of component roots individually pinned at radii r_i if for each difference one chooses the participating root of largest r_i in the quadratic count and uses N(U)≪max r_i².

## 2. Two witnesses at a mistaken answer

Use the proof of two-marks §§2–5 for j=2 or 3 distinct starts. The only changes are that M may reach 3k and the sieve constants depend on this fixed bound. Two specified marked positions with distinct centers and marks in (1/2−ε,1/2] give per tuple the bound

    ≪ W(Δ) L^{-M}(ε+σ)².

The inert-square exception costs O(L/S) per tuple and is absorbed even at ε=0 since M≤3k and σ²=S^{-1/50}. The proof includes the necessary small-prime tests for every one of the M retained centers. Combining with (3) bounds the contribution of a fixed configuration by

    ≪ r^{2b−1} L^{-M}(ε+σ)².                                  (4)

If C≠F and C=r the first row failed and the first remaining row also failed. Their failed centers differ by construction, their rows are distinct and the latter is on boundary r. Both rows are within that boundary. If C≠F and F=r, the same two failed rows precede a third, genuine row on boundary r. The original upper bound does not require their chronological order, so these witnesses are counted by (4).

For j=2 the possible (b, lower bound on M) are (2,2k) and (1,k+4). For j=3 they are (3,3k), (2,2k+4) and (1,k+6), by the shared-center lemma. At depth zero different starts cannot share centers. Inserting these pairs in (4), using r²/D²≤T², proves (1). For (2) apply the usual upper sieve to one pinned start and use (3).

A signed one-reading correction as in endpoint §2 has the related pointwise bias O((r/D²)(ε+σ)²). To see this restrict both the exact and approximate event of first radius r to the prefix through r. This restriction leaves the indicator calculations unchanged. A signed error requires at least two distinct composite centers in that prefix and some surviving row on the boundary. Sum over at most three rows, allowing the two marks to be on one row. The signed magnitude is at most k+1. The one-row case of (4) now leaves only r/D².

## 3. Density of the limiting radius as the exponent changes

Write ρ_β for the uncorrected first radius at cutoff exponent β. For 1/3≤β≤γ≤1/2 one likewise has

    P(ρ_β≠ρ_γ and r in {ρ_β,ρ_γ})
        ≪ (r/D²)(γ−β+S^{-1/3}).                               (5)

A changed answer with one endpoint r has a row that fails during the change and a boundary survivor at β. These may be the same row. Use j=1 or 2 in the one-mark annulus proof. For a fixed tuple with one specified mark its bound before summing the tuples is

    ≪ W(Δ) L^{-M}(γ−β) + O(S^{-2/5} L^{O(1)})

for widths ≤1/L, using η=1/10 there. This follows by retaining the tuple and dividing the boundary term S d_0^4/√p by the step count, then summing the O(P/L) choices of p. The inert contribution for β≥1/3 is smaller. For larger widths split into O(L) pieces, absorbing the extra logarithmic powers in the second error. Thus the displayed tuple bound is ≪ W(Δ)L^{-M}(γ−β+S^{-1/3}). Apply (3) to conclude (5).

Now rescale time by s=2C_k r²/D². For fixed $t$, on any common subsequence with weak limits for the finite-radius laws in question, these laws have bounded densities on 0<s<2C_k t². The mass at infinity is separate. Indeed the time increment from r−1 to r is comparable to r/D² and (2) applies to all these finite-radius events. The corrected row, whenever finite, is a cube-root survivor. Sum the absolute mass bounds on intervals and pass to the limit. The resulting densities satisfy almost everywhere

    |f_corrected(s)−f_true(s)| ≪ s ε²,
    |f_β(s)−f_γ(s)| ≪ |β−γ|.

For the first inequality use (1), for the second use (5), and then take interval averages shrinking to a common Lebesgue point. This gives control of the density itself in every subsequential law. Neither the existence of a unique limiting density nor its predicted exponential shape is asserted.

## 4. Checking more rows

Repeat the [first-row rule](../endpoint/README.md) at most $n\ge1$ times. At each failure remove all rows with its first failed center. If the budget runs out take the head of the remaining list without testing it. Write $C_n$ for the resulting radius. For every fixed integer $j\ge0$, uniformly even when $n$ varies,

$$
 \Pr(C_n\ne F)
 \ll_{q,T,j}
 \frac{(t^4+t^2 L^{-4})(\epsilon+\sigma)^2}{n(n+1)^{j+1}}. \tag{6}
$$

Here $F$ is the true capped answer and $\sigma=S^{-1/100}$. The integer logic governing success is [checked in Lean](../../lean/Endpoint.lean). The arithmetic estimates below are analytic drafts.

Indeed let $A$ count the screened rows and let $P$ count ordered pairs of distinct rows with a chosen failed position on each, requiring the two centers to differ. An error requires $n$ different failed rows and one more false row still present. Each observed failed center removes every remaining occurrence, so the $n$ recorded positions and one failure on the last row yield $P\ge n(n+1)$. Also $A\ge n+1$. Thus

$$
 n(n+1)^{j+1}\mathbf1_{\{C_n\ne F\}}\le P A^j.
$$

Expand $P A^j$ into ordered tuples of between two and $j+2$ distinct starts, allowing the extra $j$ choices to repeat any row. For each multiplicity pattern retain the two original marked centers. Each row passes the cube-root tests. The [two-mark calculation](two-marks.md) applies to the entire tuple, with at most $k(j+2)$ centers. Every additional center has the same local exclusions, and all powers of the logarithm in the error are fixed for fixed $j$. Summing the exceptional weights with $b$ connected components gives $O_{q,j}(R^{2b})$ by [the tuple bound](../prior/RADIUS.md#3-uniform-bounds-on-exceptional-prime-factors). For $b\ge2$ the $L^{-M}$ factor with $M\ge kb$ gives $O_{q,T,j}(t^4)$. For $b=1$ use $M\ge k+4$, giving $O_{q,j}(t^2L^{-4})$. Both retain the two widths. The inert errors are absorbed as in §2. This proves (6).

Taking the cube-root screen, $\epsilon=1/6$, any budget tending to infinity makes the error vanish. For fixed budgets the constants are unknown. In particular the sample result with three inspections at exponent 0.499 gives no universal three-inspection guarantee.
