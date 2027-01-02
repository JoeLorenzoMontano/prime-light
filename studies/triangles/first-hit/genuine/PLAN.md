# A prospective check of the first two genuine hit moments

**Fixed before the search.** Use all 2,048 new prime scales selected without replacement by [forecast.py](forecast.py) with $S=2^{18}$, $S^2<h\le4S^2$ and radius 215,519. The exclusion lists, seed, job digest, model and [predictions](forecast.txt) are fixed here. The sample has no scale in the earlier archived text and CSV tables of this study. Use the ordinary half-square and the ten original readings, including their exclusions. Count every successful grid point once, even at tied radii. No extra samples or optional stopping.

## Primary comparison

Let $X_i$ count genuine hits for scale $i$ and let $\lambda_i$ be the [integrated finite prediction](../model.md) using 64 nodes per axis with the same local constant as in previous tests. Test the joint reference of independent Poisson counts at these fixed rates. Compute

$$
 Z_1=\frac{\sum_i(X_i-\lambda_i)}{\sqrt{\sum_i\lambda_i}},
 \qquad Z_2=\frac{\sum_i(X_i(X_i-1)-2\lambda_i X_i+\lambda_i^2)}
 {\sqrt{2\sum_i\lambda_i^2}}.
$$

Under the reference the two scores have mean zero, variance one and zero covariance. The second score removes the first-order change in the number of pairs caused by a change in overall hit rate. The single statistic is $\max(|Z_1|,|Z_2|)$. Compare against 19,999 reference draws using NumPy PCG64 seed 20270101205820, in sample order, one vector of 2,048 means per draw. Count ties against rejection and add one to numerator and denominator. Flag a discrepancy at $p\le0.05$. Report the raw hit, ordered-pair and occupied-scale totals as well. An ordered pair consists of two distinct successful starts at one scale.

## Additional descriptive checks

Compare the unadjusted leading intensity separately. Tabulate the one-sided count shortfalls through threshold six, using the individual finite rates. At the original cap, try the previous [250-interval transfer](../notes/flow.md#7-replaying-the-ten-reading-search-and-transferring-rates-between-bands) from the 2,048 archived band-19 scales. Use their rates and the new sample's histogram at 0.475. Use zero drop probability on unsupported counts. Record the discrepancy in the empty fraction and total variation. These are descriptive diagnostics. No significance claims are planned for them.

Check all saved positive witnesses with a second primality implementation. Attempt a Lean certificate of their counts as lower bounds. Replay four boxes by an independent enumeration. Any enumeration issue should be disclosed and corrected before interpreting the comparison.

These measurements concern a fixed finite model. They cannot establish the limiting mean lower bound, sharp pair upper bound or first-radius conjecture.
