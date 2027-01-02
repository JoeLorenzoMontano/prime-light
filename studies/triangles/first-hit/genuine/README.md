# Genuine ten-prime hits and their tendency to cluster

**We found 4,715 hits across 2,048 new prime scales.** The finite forecast gave 4,573. Most of the extra pairs came from this higher count. The joint test of frequency and clustering gave $p=0.07465$, above the predeclared 0.05 threshold. That is a fairly large deviation in frequency and little residual deviation in pairs. It does not establish that the forecasts are correct.

The [plan, sample generator and numerical predictions](https://github.com/JoeLorenzoMontano/prime-light/commit/782bc0446552b3ece226f600de6cb0a89a1f8e8e) were committed before enumeration. These are the original ten readings, on the original grid, with radius 215,519 throughout. Scales are primes $h\equiv1\bmod6$ in $(2^{36},2^{38}]$ excluding the previously specified samples. A hit is one coordinate giving ten distinct primes above seven, all different from $h$. A pair means two different hit coordinates on the same scale, in order.

| Quantity | Search | Size-adjusted model | Leading formula |
|---|---:|---:|---:|
| Hits | 4,715 | 4,573.16 | 15,093.70 |
| Ordered pairs | 10,922 | 10,257.46 | 113,925.61 |
| Scales with a hit | 1,839 | 1,826.04 | 2,045.91 |
| Empty fraction | 10.21% | 10.84% | 0.10% |

The leading formula overstates the observed hit count by a factor of 3.20 here. The [finite forecast](../model.md) accounts for the sizes of the individual readings. Its quadrature at 32 and 96 nodes per axis gave 4,573.61 and 4,573.19 expected hits. The large difference from the leading formula is a reason to distinguish finite tests from a proof about growing scales.

## What does Lean guarantee?

The [certificate](../../lean/GenuineReport.lean) checks all 2,048 scale norms for primality, range and uniqueness. It verifies the 4,715 distinct starts within their respective scales, including all 47,150 prime readings. The [general proof](../../lean/Genuine.lean) shows that **any complete search** of these scales must have at least 4,715 hits, 10,922 ordered pairs and 1,839 covered scales. These are lower bounds. The statistical analysis uses the counts returned by the full scanner as exact.

[Build output](../../lean/records/genuine.txt) records Lean 4.19.0 and the axioms. Verification of concrete data uses native evaluation. The [second implementation](extract.py) checks each positive witness with SymPy and an independently expanded formula. An independent walk over the first four boxes matched all [1,647 cube-root survivors and six genuine hits](subset.txt). For the remaining boxes completeness relies on the main scanner.

## Mean versus dependence

Write $X_i$ for the count and $\lambda_i$ for the integrated prediction. Under the independent Poisson reference the centered scores $X_i-\lambda_i$ and $(X_i-\lambda_i)^2-X_i$ have zero covariance and variances $\lambda_i$ and $2\lambda_i^2$. This follows by substituting $\mathbb E(X_i)_r=\lambda_i^r$ through order four. The identity

$$
 X_i(X_i-1)-\lambda_i^2
 =2\lambda_i(X_i-\lambda_i)+[(X_i-\lambda_i)^2-X_i]
$$

splits the excess of 664.54 ordered pairs into 659.16 from the linear term and 5.37 from the remaining term. This algebraic split does not prove pairwise independence. In particular a change in the mean can still contribute quadratically to the remainder.

The [single planned statistic](PLAN.md) was the larger absolute standardized score. The mean score was 2.09749, the pair score 0.03751. Of 19,999 simulated reference datasets, 1,492 met or exceeded that statistic. The result includes the planned plus-one correction. [Test output](results.txt).

## Two additional planned checks

* Through threshold four the sums of hits above each threshold were at least as large as the predicted rates summed over scales meeting the threshold. At thresholds five and six the shortfalls were 0.01487 and 0.00777 hits per scale. These are descriptive comparisons with varying finite rates. The [limiting criterion](../notes/empty.md) uses a fixed target and all fixed thresholds.
* Measured transition rates from the earlier [band 19](../notes/flow.md#7-replaying-the-ten-reading-search-and-transferring-rates-between-bands) gave 10.476% empty, versus 10.205% observed, a difference of 0.271 percentage points. Total variation over counts was 0.02755. This used the actual initial histogram of the new sample at exponent 0.475. The 250 later transition probabilities came from the other sample, including the last interval.

## Exploratory calculations after the search

The [one- and two-row argument](../notes/hazards.md) compares rates of losing a candidate with and without a second survivor. In the last 250 intervals the accumulated rates per row were 0.94574 and 0.94826. This reuses observed failures and measures the accuracy of the formula that propagates them. [Results](hazards.txt).

A separate [sampling calculation](lower.md) gives conservative lower confidence bounds for this finite population under a uniform-sampling assumption. It does not use a Poisson model. Neither calculation was included in the original test plan.

## Reproduction

From this directory run the following commands. The quick path uses the archived starting counts, witnesses and late flags. The full path reruns the grid search, verifies the extracted files and repeats the separate four-box walk. The last two commands check the Lean statements.

~~~bash
bash replay.sh --quick
bash replay.sh
JOBS=6 bash ../../lean/check_genuine.sh
(cd ../../lean && lean -DwarningAsError=true Probe.lean)
~~~

Use Bash, Python 3.12, NumPy 2.3.5, SymPy 1.14, GNU C++17 with OpenMP, and Lean and leanc 4.19.0 on Linux. The replay compares rounded outputs exactly. Other numerical libraries may differ slightly. The full path accepts an optional GENUINE_TRACE path for rechecking an existing scanner trace.

* [witnesses.txt](witnesses.txt) has one line per scale, giving $c,d$ followed by all $(a,b)$ hit pairs ordered by radius and coordinates.
* [initial.txt](initial.txt) has $h$ and its number of survivors at exponent 0.475.
* [marks.txt](marks.txt) has $h$ followed by one word per false survivor. Each word lists the intervals in which its composite positions fail, with multiplicity. Index $i$ denotes the upper cutoff $0.475+i/10000$.
* [forecast.py](forecast.py), [extract.py](extract.py), [analyze.py](analyze.py) and [hazards.py](hazards.py) implement the four calculations. The Lean script splits the witness file into 16 groups and independently checks every row before proving the combined result.
