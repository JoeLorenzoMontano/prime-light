# Do ten successes line up as often as the column counts predict?

**Locked before the new search.** Use the [generator](plan.py) and [digest](locked.txt) for 4,096 distinct prime steps in band 18. Use the ten original readings and a common radius of 120,000, chosen to give more partially filled boxes than the earlier radius of 215,519. Use the existing [cube-root scanner](../isolation/near.inc). Retain the geometrically eligible rows in which every number has no proper prime factor at most 997 or at most its cube root. This screen keeps all genuine hits.

Each scale has a matrix with one row per retained candidate and ten columns. A cell is one when that reading is prime. Count an actual success only if all ten cells of the same row are one.

## One primary endpoint

Count scales containing at least one successful row. Compare with the reference model that **independently and uniformly permutes each column within its own scale**, conditional on the observed column totals. Independent randomizations across scales are part of the reference. This preserves every individual position's total and can change the number of complete rows.

Compute each scale's reference coverage probability using the finite intersection distribution of the ten random subsets. Calculate the distribution of the total by Poisson-binomial convolution. Use twice the smaller inclusive tail probability, capped at one, at the two-sided 0.05 level. Use all generated scales once, including those with no candidates. Do not tune the radius or choose subsets after seeing the results. This tests an aggregate statistic against an artificial matching model. It does not test every dependency or the limiting law.

## Descriptive calculations

Also report total successful rows and ordered pairs, the effect on coverage of replacing the exact reference by a Poisson distribution with its mean, and what changes if a square of a prime congruent to one modulo six is also counted as a success at its position. These are the only possible extra ones from primitive representation parity on the retained rows. Compare the [size-adjusted and leading predictions](../model.md). Check the first four full boxes independently and check positive witnesses. These comparisons are secondary.
