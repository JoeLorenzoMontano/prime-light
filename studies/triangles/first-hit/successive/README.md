# What survives when the tests run in order?

**Forecast on 2,048 new prime scales.** The previous sample predicted that 59.21% would contain a complete ten-prime row. The search found 57.91%. A [new argument](../notes/fine.md) addresses the separate question of how much we can reconstruct using rates observed on the surviving rows themselves. The proposed first-radius distribution is still open.

[Plan committed before searching](https://github.com/JoeLorenzoMontano/prime-light/commit/95816a38778ce55c55b19e1c07748add57af5b2c) · [Results](results.txt) · [New Lean inequality](../../lean/Successive.lean) · [Lean output](lean.txt)

## 1. The forecast

A row is one grid point with [ten readings](../README.md#definition-and-conjecture). A scale is a prime $h$ that sets the grid formulas. Coverage means at least one row inside radius 150,000 has ten distinct primes and satisfies the exclusions. Use the [previous 4,096 scales](../halves/README.md) for training and [2,048 different scales](design.py) from the same band for evaluation. Both searches start with rows screened through 997 and the cube root, permitting equality to a small prime. Of 354,300 such rows on the new scales, 43,321 have four specified prime readings, at $(1,-1),(1,1),(5,-3),(5,-1)$.

For each of the six other readings $v$, a composite has a least prime divisor $p$ with $1/3<\log p/\log v\le1/2$. Split this interval into eight equal parts and test them in order. Each round drops the rows where at least one of the six fails. On the **training sample** pool the current rows and measure six separate pass fractions, one per position. Multiply all 48 fractions. This gave a completion probability $q=0.04257456$ per starting row.

For a **new scale** with $n$ rows having the required four primes, predict $1-(1-q)^n$ for coverage. The only input from that scale is $n$. This model assumes a common rate across rows and independent completion. It takes work to obtain $n$ and we have no formula for its distribution.

| Quantity | Prediction | Observed |
|---|---:|---:|
| Scales with a hit | 1,212.66 | 1,186 |
| Fraction with a hit | 59.21% | 57.91% |
| Total complete rows | 1,844.37 | 1,790 |

The primary difference was **−1.30 percentage points**, with estimated standard error **1.07 points**. We computed the sample standard deviation of the 2,048 paired differences between the coverage indicator and forecast, divided by $\sqrt{2048}$. This treats the training forecast as fixed. One test at one radius in one size band cannot establish the limiting law.

## 2. How much do the measured rates explain?

The remaining comparisons use outcomes from each new scale itself. At each stage count how many of the current $n$ rows fail in each column. Call those counts $f_j$. Independently permuting the columns within those rows would leave an expected
$$
 U=n\prod_j(1-f_j/n)
$$
complete passes in that interval. Compare this with the actual number $n'$ left. Keep the **real** rows for the next stage. Empty lists contribute zero. The new Lean proof bounds $n'-U$ on both sides using pairs of failures.

We also multiplied the observed pass fractions on each scale through all stages, starting at the scale's four-prime count. This second calculation and the threshold comparisons are exploratory extensions to the [plan](PLAN.md). We classify a reconstructed count of at least $1/2$ as covered.

| Intervals | Sum of absolute one-stage errors | Sum of absolute final count errors | Wrong coverage decisions |
|---:|---:|---:|---:|
| 1 | 1,309.77 | 1,309.77 | 645 |
| 2 | 3,182.32 | 1,076.33 | 475 |
| 4 | 4,446.98 | 815.56 | 330 |
| 8 | 4,613.41 | 561.24 | 200 |
| 16 | 3,668.91 | 371.31 | 115 |
| 32 | 2,260.84 | 234.41 | 65 |
| 64 | 1,242.09 | 134.53 | 31 |

The first error sums over scales **and** intervals. It initially increased as more intervals were added. The final error decreased throughout this table. With 64 intervals the sum of reconstructed counts was 1,792.40 versus 1,790 actual. The small difference in totals hides 4 false empty decisions and 27 false hits. Once only one position fails anywhere in a stage the product update is exact. Finer intervals make such stages more common.

## 3. What if none of the ten primes is given?

An [exploratory replay](ten.txt) starts from all 354,300 screened rows and applies the same calculation with ten columns. It uses the actual initial counts. At 64 intervals, using all stages produced a total of 1,812.26 and 45 incorrect coverage decisions.

Omitting the last interval left 1,990 actual survivors, including 200 rows that would drop out. The product through the first 63 intervals made **120** incorrect coverage decisions. Simply using the presence of any row still alive at that point made **76** errors. This is a check against a simple baseline. There is no demonstrated prediction advantage for the product here. Its mathematical role is to isolate the information carried by successive individual position rates.

## 4. What the arguments cover

* [Fine intervals in increasing order](../notes/fine.md) bound the sum of absolute errors, normalized as the list shrinks. With a fixed positive starting exponent the estimate also controls the unscaled product error. [Section 6](../notes/fine.md#6-a-product-for-the-original-search-starting-without-prime-labels) derives a reconstruction in probability for the original ten positions using a deterministic starting multiplier and measured rates stopping short of the square root. It relies on earlier analytic estimates. The distribution of the rates remains open.
* [Wide intervals](../notes/successive.md) allow earlier tests to be imposed on the rows, with predictions from theoretical local probabilities. The comparison averages over possible next tests. [A stronger version](../notes/histories.md) allows data-dependent choices of earlier tests. [A counterexample](../notes/successive.md#4-a-single-fixed-selector-can-bias-every-stage-in-increasing-order) explains why these estimates alone cannot control every next test in increasing order.
* [Uniform early cutoffs](../notes/paths.md) use the arithmetic of the positions to follow a full range of increasing cutoffs with up to three genuine prime readings out of ten. The argument also reaches four out of 22 at that family's larger search radius. It stops well before the final primality test.

All of these analytic arguments are drafts for independent review. [Successive.lean](../../lean/Successive.lean) verifies the finite inequalities in §2 of the fine-interval argument. Separately, the witness build uses native evaluation to verify 2,048 distinct eligible scales and lower bounds of 1,790 complete rows, 1,564 ordered pairs and 1,186 covered scales. Lean leaves the upper counts, forecast, analytic estimates and limiting law unchecked.

## 5. Replay and records

Run here with Python 3.12, SymPy 1.14, C++17 with OpenMP and Lean 4.19.0 with leanc.

~~~bash
bash replay.sh --quick
JOBS=6 OMP_NUM_THREADS=8 bash replay.sh
JOBS=4 bash lean.sh
~~~

The quick run checks the [list digest](locked.txt), printed scores and positive witnesses. The full run reconstructs both raw traces. To use saved traces set HALVES_TRACE for training and SUCCESSIVE_TRACE for evaluation. Integer powers certify interval boundaries. [All 3,543,000 retained readings](labels.txt) on the new scales were checked independently with a different norm expansion and SymPy. A [second enumeration](subset.txt) matched all 728 retained starts and 4 complete rows in the first four boxes. The order of Lean worker completion messages may vary.

* [Training](train.txt) records stage, entering and leaving counts, six flag totals and same-row flagged pairs.
* [Evaluation](counts.txt) records scale, screened rows, four-prime rows, survivors halfway through and complete rows. [Witnesses](witnesses.txt) gives $c,d$ followed by all successful coordinate pairs.
* [Stage errors](mesh.txt) count active stages with at least one loss. Signed errors use actual minus shuffled. The last column sums the larger of the two bounds at every stage.
* [Products](endpoint.txt) sum estimates, absolute errors and maximum path errors across scales. [Ten-column results](ten.txt) also show errors when using actual survival at the stopping point as the sole classification rule.
