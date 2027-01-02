# Does the origin behave differently?

**In 4,480 new prime scales, we saw no clear difference between the origin and its immediate neighbor after accounting for the sizes of the readings.** We also found more successful starts than forecast in the larger box. The earlier shortfall did not repeat. This is evidence about a finite model. It leaves the [limiting first-hit law](../README.md#definition-and-conjecture) open.

[Plan and predictions fixed before searching](https://github.com/JoeLorenzoMontano/prime-light/commit/8bd2b8042c29c9b8f8d09f0d71eacd9d2b5090cd) · [Results](results.csv) · [Verification](verify.txt) · [Proof drafts](#4-what-changed-in-the-proof)

## 1. How close is the leading formula?

For each prime scale $h$ we took the integer part of $b_{10}(\log h)^5$, where $b_{10}=\sqrt{\log 2/(2C_{10})}$. The law predicts that the proportion with a hit by this radius approaches **50%** as the scale grows. The orange curve asks how often to expect a hit **at that same radius** when accounting for the sizes of all ten readings.

![Coverage at the proposed limiting median by prime scale](coverage.svg)

The chart combines all 17,984 scales from the [first sample](../sample/README.md), [replication](../validation/README.md), [two rate studies](../density/README.md) and this search. It is a retrospective comparison. Each band $j$ covers $4^j<h\le4^{j+1}$. The bands have unequal sample sizes. No observations were taken for 11 or 19 in these studies. The line joins the calculated values at sampled bands. The vertical bars are two model reference standard deviations above and below the finite expectation. They assume independent coverage indicators. See [numbers and sample sizes](curve.csv), [calculation](curve.py) and [figure generator](chart.py). Only first hits were stored in the original sample, so the total-start column is blank there.

In the **two new bands**, this leading radius covered **1,451 of 4,480 scales (32.39%)**. The [finite model](../model.md) predicted 1,387.75, a discrepancy of +2.04 reference deviations. Similarly we found 1,745 starts versus 1,661.16 predicted (+2.06). These secondary comparisons crossed two deviations. A subsequent check conditional on each scale's full-box count brought these to +1.56 and +1.52. The finite model still understates early successes in these observations. Neither the early excess nor the distance from 50% establishes what happens in the limit.

## 2. Two primary comparisons

For each scale use two equal boxes. Both have $|b|\le r$. One uses $1\le a\le r$ and the other $r<a\le 2r$. The full box also admits $r<|b|\le 2r$. In each box a hit requires a single start with ten distinct primes above seven, none equal to the scale.

| Band | Scales | $r$ | Origin only | Adjacent only | Both | Neither |
|---:|---:|---:|---:|---:|---:|---:|
| 21 | 4,096 | 196,000 | 1,055 | 981 | 1,083 | 977 |
| 25 | 384 | 434,000 | 95 | 98 | 91 | 100 |
| Total | 4,480 | | 1,150 | 1,079 | 1,174 | 1,077 |

**Placement.** The origin box covered 2,324 scales (51.88%) and the adjacent one covered 2,253 (50.29%). The integrated forecasts were 2,272.15 and 2,214.99. Given which scales had a hit in exactly one box, the forecast gave **1,142.70 origin wins**, against 1,150 observed (+0.31 reference deviations). The conditional calculation uses the separately integrated means and independent Poisson counts in disjoint boxes, as specified in [the plan](PLAN.md). An equal split would ignore that the typical sizes of the readings differ.

**Full-box rate.** The comparison here uses every successful point, including further successes on a scale already covered. The observed total was 1.52% above forecast.

| Band | Starts | Finite forecast | Covered scales | Finite forecast |
|---:|---:|---:|---:|---:|
| 21 | 11,136 | 10,967.09 | 3,817 | 3,804.28 |
| 25 | 1,107 | 1,092.11 | 364 | 360.64 |
| Total | 12,243 | 12,059.20 | 4,181 | 4,164.91 |

The 64-node forecast gave +1.67 reference deviations. The proposed 3% reduction would predict 11,697.42, placing the result **5.04** reference deviations above it. The planned flag threshold was two. We therefore retain the original model for further testing. The 32-node sum of 12,059.18 barely differs. The counts of unordered pairs were 16,881 against 16,407.57 expected (+1.45). We found no fivefold pair in these full boxes.

The reference deviations describe a probabilistic model for deterministic searches. They give no joint significance guarantee. The larger-scale band contributes just 384 of the 4,480 scales.

## 3. Additional successes after the first

The [earlier exploratory calculation](../density/calibration.md) uncovered a possible problem with multiplicity. We recorded a [separate secondary diagnostic](https://github.com/JoeLorenzoMontano/prime-light/commit/7ca835e369b4d4125ec774ebeff149c97fbd26fd) **during** this scan, before inspecting paired outcomes. It compares extra starts on the exact subset of scales that had hits. It uses a Poisson distribution conditioned to be positive at each such scale.

| Sample | Extra starts | Conditional forecast | Difference in reference SD |
|---|---:|---:|---:|
| Earlier 10,496 scales, exploratory | 11,024 | 11,436.63 | −3.51 |
| New 4,480 scales | 8,062 | 7,922.69 | +1.41 |

The earlier deficit reversed. A persistent percentage reduction is poorly supported by this check. This statistic tests a stronger count model than the first-hit prediction. The [full table](results.csv) also gives the variance in each band.

For the exploratory check of the smaller leading box in §1, given $n$ starts in a full box, the independent Poisson reference assigns them independently to the leading box with probability $u=\lambda_{\rm leading}/\lambda_{\rm full}$. Its reference mean count is $nu$ and chance of a hit is $1-(1-u)^n$.

## 4. What changed in the proof?

* [Fixing the start](../notes/origin.md) gives a proposed estimate of the genuine ten-prime frequency across prime scales for most starts in a region closer to the origin than the previous direct argument reached. The local factor calculation extends to the origin itself. The corresponding prime estimate there remains open.
* [Radial intervals](../notes/radial.md) give a lower bound by counting survivors and subtracting additional divisors. On the earlier restricted sample, the stricter test recovered 2,544 of 2,550 starts using changes at integer radii.
* [Equal start norms](../notes/norm.md) allow a much smaller initial divisor cutoff in a draft isolation argument. At a cutoff of $\lfloor L^3\rfloor$ with $L=2j\log 2$, only **one of 12,243** new hits had any other candidate of the same start norm that survived in its full box. All 4,181 covered scales had at least one isolated hit. The earlier 19,925 starts had four with competitors. This [retrospective diagnostic](norm.txt) uses known hits. It says how often another candidate could interfere, without predicting how many genuine hits exist.

## 5. Reproduction

The [generator](inputs.py) recomputes the exact inputs from the seed and checks the input hashes in [the forecast table](forecast.csv). The five points files contain one row per scale in ascending order within each band. The row starts with the scale, then all pairs of coordinates. A scale alone denotes zero successes. The [scoring script](score.py) evaluates the norms in two ways, tests size, distinctness, exclusion of the scale and verifies primality below $2^{64}$ with SymPy. All **122,430** readings passed. The [second enumeration](../validation/audit.cpp) using direct residues agreed on all [32 planned full boxes](direct.txt), including every coordinate. Only [the guards for bands and batch size](audit.patch) changed. The remaining boxes had a single full enumeration. Checking each reported witness does not rule out omitted starts there.

Use Python 3.12 with NumPy and SymPy, Bash, GNU patch and a C++17 compiler supporting OpenMP. The search and audit can take several minutes. Outputs are compared in temporary directories.

~~~bash
bash replay.sh quick
bash replay.sh forecast
bash replay.sh search
bash replay.sh audit
bash replay.sh earlier
~~~

The last command reproduces the earlier calibration. The radial comparison runs within the [previous roughness replay](../density/replay.sh). The [local factor checker](../checks/check_origin.py) uses exact arithmetic. No new Lean theorem is claimed. This is AI-assisted research with internal study records and no independent peer review.
