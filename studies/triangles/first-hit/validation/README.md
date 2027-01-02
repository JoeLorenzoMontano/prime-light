# Ten primes at 1,136 of 2,304 new scales

We asked how far to search to find ten distinct primes about half the time. The size-adjusted forecast succeeded on **49.31%** of the scales. The search also exposed a weakness at small radii for two primes. A [separate follow-up](#small-grids) tests one correction. The proposed [general law](../README.md#definition-and-conjecture) remains open.

[Plan](PLAN.md) · [Forecasts](predictions.csv) · [Observations](counts.txt) · [All comparisons](results.csv) · [Verification](verification.txt) · [Run the interactive chart](../../../../README.md#explore-in-a-browser)

The [plan and numerical forecasts](https://github.com/JoeLorenzoMontano/prime-light/commit/1b90c7940c387050b6d9d6ed2ff30fb698321413) were committed before this search. This is an AI-assisted study with a project record of the design. It has no independent registration or peer review. All cutoffs below use the floor after multiplying the unrounded radius.

![The observed fraction tracks the size-adjusted forecast at all four distances.](coverage.svg)

## Primary test

For each eligible prime scale $h$ in $4^j<h\le 4^{j+1}$, a success means at least one starting point in the specified box produces the ten required primes. The [finite model](../model.md) accounts for the actual sizes of the numbers across the box. We chose one radius per band so the predicted fraction with a hit averaged 50% before rounding.

| Band $j$ | Scales | Radius | Observed | Forecast | Difference in reference SD |
|---:|---:|---:|---:|---:|---:|
| 12 | 768 | 61,220 | 371 | 384.00 | −0.94 |
| 18 | 768 | 107,759 | 370 | 384.00 | −1.01 |
| 23 | 512 | 292,488 | 274 | 256.00 | +1.60 |
| 26 | 256 | 513,342 | 121 | 128.00 | −0.88 |
| **All** | **2,304** | | **1,136** | **1,151.99** | **−0.67** |

The result fell about 16 below the forecast. The reference standard deviation is 23.96, computed as $\sqrt{\sum_h p_h(1-p_h)}$ under independence. The discrepancy stayed within the planned two-deviation threshold. This is a diagnostic for a model of a deterministic search. A pass cannot establish the conjecture. Doubling the numerical integration resolution at the same cutoffs raised the expected total to 1,152.91.

Two simpler models chose their own radii targeting 50%. The leading power of the logarithm reached **472** scales (20.49%). Accounting for size only at the center reached **795** (34.51%). Both substantially underestimated the necessary distance. The [original sample](../README.md#first-sample-of-3008-scales) showed the same ordering. The limiting prediction may still be correct as the sizes grow.

## How often do larger boxes remain empty?

Each entry gives **observed / forecast**. The starts column counts every successful point. The pairs column counts unordered pairs of different successes within the same scale. For a Poisson count of mean $\lambda_h$, the predicted pair count is $\lambda_h^2/2$. We sum separately over scales. The four distances are nested and their discrepancies are correlated.

| Ten-prime distance | Scales with a hit | Successful starts | Pairs of starts |
|---:|---:|---:|---:|
| 0.5× | 440 / 460.95 | 498 / 518.09 | 62 / 62.05 |
| 1× | 1,136 / 1,151.99 | 1,569 / 1,600.76 | 536 / 559.91 |
| 1.5× | 1,675 / 1,701.71 | 3,049 / 3,140.21 | 2,084 / 2,191.77 |
| 2× | 1,997 / 2,019.07 | 4,958 / 5,092.66 | 5,717 / 5,930.06 |

All four ten-prime coverage totals fell below the integrated prediction. The largest coverage discrepancy was 1.42 reference deviations at twice the median. At that distance **307 boxes were still empty**. The finite forecast expected about 285. Substituting twice the median directly into the limiting curve gives just 144 empty boxes ($2{,}304/16$). That comparison illustrates the size of the finite corrections. None of the 307 cases determines whether a hit exists farther out.

The six-prime forecast tracked the data at all four distances, with 1,142 hits against 1,151.42 expected at 1×. For **two primes**, the model predicted too few hits at each distance. It predicted 989.55 at 1× after integer rounding and we observed 1,133, a discrepancy of 6.05 reference deviations. The most pronounced discrepancies were in the two smaller bands. See [all 150 rows](results.csv), including sensitivity calculations, counts and pairs.

## Small grids

A radius of two has just ten possible starting points. To give two primes greater than seven, $a+b$ must be even and $3\nmid a$. Exactly five points survive. Replacing their number by one third of the continuous area would give $8/3$. These differences can matter at small radii.

For the 16 original two-prime boxes, [counting the grid](grid.py) reduced the mean absolute error in the number of scales with a hit from 21.41 to 5.70 using only these two rules. An additional local weighting gave 5.41. These comparisons with the [exploratory predictions](grid.csv) are separate from the original plan.

**Follow-up on 4,096 further scales.** We committed [a second design and its forecasts](https://github.com/JoeLorenzoMontano/prime-light/commit/8d7e969e03a6579e82224be1583e9bf36c2f8477) before measuring two-prime hits in four additional bands. We used 1,024 new scales per band, each evaluated at four fixed radii. The [score](GRID_PLAN.md) averages the absolute errors in 16 counts on that common scale.

| Two-prime model | Mean absolute error per 1,024 | Comparisons below the observed count |
|---|---:|---:|
| Continuous | 40.52 | 16 of 16 |
| Exact parity and divisibility by 3 | **13.02** | 13 of 16 |
| Additional local weighting | 13.12 | 14 of 16 |

The simple count improved 15 of 16 comparisons and reduced mean absolute error by 67.9%. At $j=13$, radius 2, it overshot with 121.04 predicted against 86 observed. The extra weighting did not improve the average error over the simple count in this follow-up. The remaining tendency to predict too few hits merits investigation. [Full results](grid_trial.csv) · [Replay output](grid_verification.txt)

### How the exploratory weighting works

For each point $Z=a+b\sqrt{-3}$ passing both rules, the simple intensity contribution is $3C_2/\log^2(3h)$. For the additional correction take a set of $\ell=1$ or $2$ distinct points. Start with the product of their simple contributions. For each prime from 5 through 500,000 multiply by
$$
\prod_{F\text{ above }p}\frac{1-\nu_F/(|F|-1)}{(1-2/|F|)^\ell}.
$$
Here the product runs over residue fields above $p$, with $|F|$ denoting field size. There are two fields of size $p$ for $p\equiv1\bmod 3$ and one of size $p^2$ otherwise. In each field $\nu_F$ counts distinct nonzero residues of all the signed points. They represent the forbidden unit steps up to a common invertible multiplier. The code uses the generic value $2\ell$ except at primes dividing a point norm or the norm of a sum or difference of two points. It checks the local calculation by direct enumeration for 30 small examples.

Sum the single weights to approximate the mean $\lambda_h$. Use $1-e^{-\lambda_h}$ for coverage. Sum two-point weights directly for the exploratory pair forecast. This heuristic uses central logarithms and omits a separate scale factor at $p=h$. The follow-up scores coverage only. These local calculations do not prove independence.

## Reproduce

In this directory use Python 3.12 with NumPy and SymPy, Bash, GNU utilities, and, for the searches, a C++17 compiler with OpenMP. Leave assertions enabled. Node.js runs the optional chart test. The first command checks hashes, every positive witness, the results table, the generated chart data and the exploratory grid calculation. The next two rebuild the full search and run a separate enumeration. The fourth regenerates the small-grid follow-up in a temporary directory. Last-digit differences in floating-point forecasts may occur across environments.

~~~bash
bash replay.sh quick
OMP_NUM_THREADS=6 bash replay.sh search
OMP_NUM_THREADS=6 bash replay.sh audit
bash replay.sh grid
node chart.test.js
~~~

The [audit](verification.txt) matched the exact set of successful points in every one of the 6,912 checked boxes, including boxes with no successes. The full search recorded 17,640 starts and the scorer checked 100,572 prime readings across all three depths, counting each depth separately.

Each [observation](counts.txt) is a whitespace-separated row containing the band, scale, number of readings, maximum radius, number of successes and all coordinate pairs in lexicographic order. A zero count means the first hit, if any, lies beyond the cap. The corresponding positive step coordinates are in [bands.txt](bands.txt).

[The main program](count.cpp) enumerates through 2×. [The second program](audit.cpp) uses direct residue tables, separate filtering and a different primality screen. Both revisit possible exceptions for small prime values. Their probable-prime screens are used only to reject candidates. [The scorer](score.py) recomputes the readings directly and by recurrence, checks distinctness, and tests every reading with SymPy below $2^{64}$. The separate enumeration covers all two- and six-prime boxes through 2× and ten-prime boxes through **1×**, including empty ones. Beyond 1× for ten primes only the first program checks completeness. These computations have no Lean certificate.
