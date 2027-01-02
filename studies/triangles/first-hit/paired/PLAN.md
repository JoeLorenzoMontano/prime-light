# A paired test at larger prime scales

This plan, generator, hashes and numerical forecasts precede the new enumeration. They are a project record, with no independent registration. The prior [rate check](../density/README.md) at bands 14 and 15 saw 1.19% fewer starts than forecast. This test asks whether the shortfall persists at substantially larger scales and whether the usual placement behaves differently from its immediate neighbor.

## Draw and geometry

Use [the generator](inputs.py), seed 20270101671. Sample eligible prime norms without replacement as in the prior study, 4,096 in $4^{21}<h\le4^{22}$ and 384 in $4^{25}<h\le4^{26}$. The two bands are disjoint from the earlier ten-prime forecast samples. Use $r=196000$ and $434000$, respectively.

For each $h$ enumerate all genuine ten-prime starts in the full box $0<a\le 2r$, $|b|\le2r$. Count those with $|b|\le r$ in the origin box $0<a\le r$ and the adjacent box $r<a\le 2r$ separately. No point belongs to both. The full box additionally contains two horizontal strips. As a separate check use the scale-specific radius $\lfloor b_{10}(\log h)^5\rfloor$ at the origin, the leading median with the existing constant truncated at 500,000. Use natural logarithms. Report zeros and every band.

## Two primary diagnostics

1. Compare total successful starts in the **full** boxes with the sum $\Lambda$ of [integrated intensities](../model.md) at 64 nodes per axis, and with $0.97\Lambda$. For each reference mean $\mu$ report $(M-\mu)/\sqrt\mu$. Also show 32-node sensitivity. Do not refit the intensity.
2. Compare the two **half-width** boxes by coverage. Condition on the scales where exactly one box has a hit. With $p_i=1-\exp(-\lambda_i)$ for the separately integrated origin and adjacent boxes, the reference probability of an origin-only win on such a scale is

$$
 q=\frac{p_o(1-p_a)}{p_o(1-p_a)+p_a(1-p_o)}.
$$

Compare the observed number of origin-only wins to $\sum q$ over discordant scales in units of $\sqrt{\sum q(1-q)}$. This conditional comparison uses independent Poisson counts at the forecast means. Clustering or rate error could also change the statistic.

Flag absolute deviations above two reference standard deviations. These are model diagnostics with no joint significance guarantee. Use [the forecasts](forecast.csv) even if they miss. The leading median, the two individual coverages, unconditioned comparisons, within-scale pairs, band breakdowns and cross-box overlaps are secondary. Verify every positive by separate integer and primality checks and cross-check a deterministic subset of full boxes with the independent direct residue implementation (the first 16 ascending scales in each band).

The adjacent box is deliberately close to the origin. Neither box is a draw from the much larger region in the [translated result](../notes/shifted.md). Agreement at these sizes cannot prove that a limiting distribution exists.
