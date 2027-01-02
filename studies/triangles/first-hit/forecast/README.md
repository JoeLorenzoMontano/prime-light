# Can we predict survival without fitting the rates?

**One prediction was almost exact because two errors offset each other.** On 3,072 new prime scales, the formula predicted 1,898.90 with a complete ten-prime row. We found 1,899. It also predicted 2,972 complete rows in total. We found 3,064. The full eight-stage comparison was close to its decision threshold. The general first-radius law is open.

[Plan committed before the scan](https://github.com/JoeLorenzoMontano/prime-light/commit/17a48d629a214d00511951583ed58aa383b3df9a) · [Results](results.txt) · [Why the errors cancel](decomp.md) · [Lean record](lean.txt)

![Coverage for the initial forecast, uniform placement at the observed hit count, and the search](coverage.svg)

## What we predicted

At each prime scale $2^{40}<h\le2^{42}$ we searched the [ten-position grid](../README.md#definition-and-conjecture) through radius 190,000. A row is one grid point. We retained rows passing the original exclusions and preliminary screening through 997 and the cube root. A composite reading still present has just two prime factors counted with multiplicity. All ten positions remained unresolved. The 3,072 lists contained **575,515** rows. No measured survival fractions from this or any other sample entered the forecast.

For a reading $v$ raise the divisor cutoff from $v^b$ to $v^d$. The [single-reading calculation](../notes/late_rates.md) for a freely sampled lattice element gives the comparison rate
$$
 F(d)/F(b),\qquad F(b)=1+\log((1-b)/b), \quad 1/3\le b\le d\le1/2.
$$
The model applies that rate independently to the ten positions. Starting at the cube root, its probability of a complete row is $p=(1+\log 2)^{-10}\approx0.00516479$. With $A_h$ initial rows it predicts coverage $1-(1-p)^{A_h}$. These independence assumptions are unproved for a common grid and prime step. The model uses the initial list sizes. An additional 997 cutoff can matter for unusually small readings. [42 initial rows](small.txt) had a reading below $997^3$. We used the formula unchanged as planned.

| End of stage | Exponent | Actual rows left | Expected rows left | Actual pass rate this stage | Predicted rate |
|---:|---:|---:|---:|---:|---:|
| 1 | 17/48 | 329,024 | 328,405 | 57.17% | 57.06% |
| 2 | 18/48 | 184,933 | 184,184 | 56.21% | 56.08% |
| 3 | 19/48 | 101,472 | 101,093 | 54.87% | 54.89% |
| 4 | 20/48 | 54,697 | 54,039 | 53.90% | 53.45% |
| 5 | 21/48 | 28,408 | 27,975 | 51.94% | 51.77% |
| 6 | 22/48 | 14,251 | 13,932 | 50.17% | 49.80% |
| 7 | 23/48 | 6,772 | 6,621 | 47.52% | 47.52% |
| 8 | 24/48 | 3,064 | 2,972 | 45.25% | 44.89% |

## Primary test

The [protocol](PLAN.md) specifies a single Pearson statistic across nine mutually exclusive outcomes, the first failure in one of the eight intervals or a complete row. Conditional on the total initial count, it compares these frequencies with an independent multinomial reference. The statistic was **15.4748**. Of 199,999 simulations, 10,156 were at least as large. The specified plus-one probability was **0.050785**, just above 0.05. The test did not reject at its planned level. This gives little basis for a firm conclusion about the model. In particular, the near match in aggregate coverage was a secondary comparison.

The simulation itself has sampling error. The original estimate has a simulation standard error of about 0.00049. A [separate numerical check](diagnostics.txt) after observing the result gave 0.050656 with standard error 0.000110 in four million new draws under the same model. It does not change the planned test or add new prime data.

## What the coverage result hides

| Input to the forecast | Complete rows | Scales with a hit | Coverage |
|---|---:|---:|---:|
| Starting list size at each scale | 2,972.42 | 1,898.90 | 61.813% |
| Scale and geometry only | 3,008.47 | 1,912.38 | 62.252% |
| Leading asymptotic formula alone | 6,295.05 | 2,661.38 | 86.633% |
| Actual search | 3,064 | 1,899 | 61.816% |

The two [formula-only forecasts](../model.md) were computed before searching. The size-adjusted version uses the actual norm formulas in a numerical integral with 64 nodes per axis. Neither uses the surviving lists. The leading formula is far off at this size.

For the list-based forecast the observed minus expected coverage was +0.0034 percentage points, with paired standard error 0.874 points across scales. **That precision does not carry over to individual scales.** The following calculations are exploratory.

* If the 3,064 actual hits occupied uniformly selected spots among the starting rows, we would expect **1,933.19** covered scales. The higher hit count raised that expectation by 34.29. The actual hits shared scales more often, lowering coverage by 34.19 relative to this reference. The conditional standard deviation is 17.32 scales. [Derivation and earlier comparisons](decomp.md#2-fixing-the-total-number-of-hits)
* An [exact decomposition by stage](../notes/calibration.md) measures forecast minus observed coverage. The separate position rates contributed −0.924 percentage points, the alignment within rows −0.184 points, and the alignment between rows +1.104 points. These terms depend on the chosen interpolation. The **last stage** contributed +0.940 points to the between-row term. [All stages](attribution.txt)

These checks identify the distribution of multiple hits across scales as a specific question for a new test. A fresh comparison can fix the observed hit total, use placement as its primary statistic and ask whether the shortfall in covered scales recurs.

## What changed in the proof

1. The [early-rate argument](../notes/first_rates.md) predicts the individual position rates on the current surviving rows. It allows arbitrarily fine successive tests and supplies a deterministic replacement for the early part of the [count reconstruction](../notes/fine.md#6-a-product-for-the-original-search-starting-without-prime-labels). Its vanishing errors require the upper exponent to tend to zero.
2. The [waiting calculation](../notes/loss_clock.md) gives a Poisson prediction at the resolution of one early loss and explains which past observations are allowed. This is a waiting time to lose a screened row, a different event from finding the first ten primes.
3. The [free-reading argument](../notes/late_rates.md) gives a candidate rate curve through the square root with arithmetic progression and geometric constraints. The step can be required to satisfy small congruences. Requiring it to be prime, while preserving the other readings, is outside that result.
4. The [coverage calculation](../notes/calibration.md#3-what-remains-for-the-ten-prime-law) separates mean error from a signed dependence term. Both arithmetic estimates are open. The new notes are drafts for independent review.

[RateProduct.lean](../../lean/RateProduct.lean) verifies the finite error identity, its contraction bound and a bound for empty probabilities in an independent model with rational rates. A separate native witness check verifies 3,072 distinct prime scales and lower bounds of 3,064 hits, 3,198 ordered pairs and 1,899 covered scales. Lean does not certify exhaustiveness, the statistical model, the analytic drafts or the conjecture.

## Reproduction

Run from this directory with Python 3.12, SymPy 1.14, NumPy 2.3.5, C++17 with OpenMP, Lean 4.19.0 and leanc. Floating-point text comparisons use the same numerical environment.

~~~bash
bash replay.sh --quick
JOBS=6 OMP_NUM_THREADS=8 bash replay.sh
JOBS=5 bash lean.sh
~~~

The quick run checks the digest, predictions, calculations, chart and witnesses. The full replay rebuilds the scan, or uses an existing raw trace when FORECAST_TRACE is set. It checks the [5,755,150 labels](labels.txt) independently and compares a [separate enumeration](subset.txt) on four boxes. The interval assignments use integer powers. Worker completion order can vary in the Lean log.

[Stages](stages.txt) gives $h$ and nine successive survivor counts starting at the cube root. [Flags](flags.txt) gives the interval index and ten position totals on the current rows, including every failure if several occur together. [Witnesses](witnesses.txt) records $c,d$ followed by complete coordinate pairs. [Diagnostic code](diagnose.py) also checks the finite placement moment formulas by enumeration.
