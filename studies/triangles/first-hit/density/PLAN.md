# Rate and clustering in a new ten-prime holdout

This project record fixes inputs and predictions before a new search. It has no independent registration. The [previous replication](../validation/README.md) had fewer successful starts and more empty boxes than expected at twice the median. An exploratory calculation on that data suggests that accounting for the number of starts could explain most of the excess. Test the two parts separately.

## Inputs and predictions

Draw 2,048 eligible prime scales in five bands $4^j<h\le4^{j+1}$, with $j=13,17,20,24,27$ and sizes 640, 640, 512, 192 and 64. These bands do not intersect the previous two ten-prime samples. Use the positive-coordinate rejection sampler, seed 20270101531, and the [original finite model](../model.md) with no fitted parameter. See [generator](design_holdout.py), [scales](scales.txt), [predictions](forecast.csv) and [hashes](frozen.sha256). Use 32 nodes per axis with a 64-node sensitivity comparison at the same integer cutoffs. A leading median is selected using the leading model. All forecast columns, including at that radius, use the finite model.

## Two primary diagnostics at twice the integrated median

* Count all genuine ten-prime starts in each box. Sum over scales and compare to $\sum_h\lambda_h$ in units of $\sqrt{\sum_h\lambda_h}$.
* Within each band condition on its observed total $M$ of such starts. Set $q_i=\lambda_i/\sum_h\lambda_h$ in that band. Compare the total number of empty boxes to the sum of $p_i=(1-q_i)^M$. Use variance $\sum_i p_i(1-p_i)+\sum_{i\ne j}[(1-q_i-q_j)^M-p_i p_j]$ per band and add the variances. This comparison checks allocation conditional on the count. It cannot validate the rate.

These reference deviations assume independent Poisson counts. Flag either absolute deviation above two for investigation, with no claim of a joint significance level. Report both regardless of outcome. The deterministic counts are facts about this sample. A good fit cannot prove an asymptotic law.

## Additional measurements

At all five cutoffs report coverage, starts, unordered pairs, and the results of conditioning. The other four cutoffs are the leading median, half, once and one and a half times the integrated median. Round down after scaling. Keep zeros as zeros. Verify each genuine hit with a separate primality check. Re-enumerate the integrated median boxes by a different method.

For a separate exploration use the 17 and 20 bands at twice the integrated median. Retain starts with ten distinct readings exceeding $10^9$, all unequal to $h$. At each of $\alpha=1/3,2/5$, require every reading $n$ to have no prime divisor $\le n^\alpha$. Tabulate the number $D$ of semiprimes per surviving start. Compare the number of genuine starts in this subset with the sum of $\prod_{r\in A}(1-D/r)$, using $A=\{1,3,4,5,6,7,8\}$ for the first cutoff and $\{1,3,4,5,6\}$ for the second. The latter sums are deterministic lower bounds, possibly negative. The billion cutoff makes the small-prime sieve sufficient and does not affect the main experiment. No estimate from the exploratory measurements will be used to revise the primary predictions.
