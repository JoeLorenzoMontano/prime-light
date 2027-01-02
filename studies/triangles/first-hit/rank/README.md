# When does the first real hit appear in the screened list?

The [first-radius conjecture](../README.md#definition-and-conjecture) concerns the first point giving ten distinct primes. Here we sort all points passing a weaker divisor test by increasing radius, breaking ties by $a$ and then $b$. We ask how far down the list we go before finding the first genuine hit.

## Fixed follow-up

The [plan committed before running the search](https://github.com/JoeLorenzoMontano/prime-light/commit/a149b2747439a823b4d21c49bae8d12fcc616580) locked a one-sided comparison at rank **231** on 2,048 new eligible scales in $4^{19}<h\le4^{20}$, excluding the 1,024 used to select the rank. The search radius was 252,000. We retained points whose readings passed the cube-root test described below.

The [primary result](follow-results.txt) was **$D=+0.030861$**, down from +0.067191 in the exploratory sample. Of 99,999 fixed-seed simulations, 4,646 were at least as large. The one-sided plus-one tail was **0.04647**, just below the planned 5% threshold. An [independent recurrence](conditional_tail.md) bounds the model tail between [0.046481557 and 0.046481578](tail_enclosure.txt). This is modest evidence against the specified finite conversion model. It does not identify which part of that model caused the discrepancy.

| Quantity | Observed | Independent trials | Shuffle given each list's hit total |
|---|---:|---:|---:|
| Scales covered by rank 231 | 1,452 | 1,428.78 | 1,448.60 |
| Scales covered at the full cap | 1,837 | 1,827.00 | 1,837 by construction |
| Genuine starts in the full search | 4,740 | 4,588.17 | 4,740 by construction |
| Trials used to first hit or rank 231 | 268,897 | 276,638.45 | 272,694.51 |

All 2,048 lists were longer than 231. The scanner retained 888,355 starts in total. We checked every retained reading including the 3,630,694 labeled as products of two primes. The four-box cross-check matched all 1,639 retained starts there, including 12 genuine hits.

**Count versus order.** Holding each list's hit total fixed and permuting the labels leaves a gap of just 3.40 covered scales at rank 231, or 0.21 conditional standard deviations. A [post hoc calculation](shuffle.py) applies that comparison to the primary statistic itself. Under the shuffle, the first-hit probability at $i$ on a list with $x>0$ hits is $\binom{A-i}{x-1}/\binom Ax$. Including the no-hit mass through the cutoff gives [expected $D=0.01962$](shuffle.txt). The observed value is 0.79 conditional standard deviations above that. Thus much of the discrepancy is consistent with the observed number of hits per list. We have little evidence for an unusual ordering given those counts.

**A wider, retrospective comparison.** At rank 231 the conditional ordering gap was small. A [scan across the fractions of each list](prefix.md) found larger departures at other cutoffs. After pooling all 4,096 searches, the observed coverage exceeded the shuffle prediction by as much as 2.41 percentage points near the first third of the list. The simulation accounts for scanning fractions, while the broader analysis choices were made after seeing the data.

### What happened to the radius?

As a descriptive check after the primary test, we used the [existing size-adjusted forecast](../model.md) without fitting any parameters to this sample. The table counts scales with at least one hit. Predictions are rounded to the nearest scale.

| Radius cutoff | Observed | Leading formula | Size-adjusted forecast |
|---|---:|---:|---:|
| Individual leading median, 73,861 to 95,446 | 572 | 1,024 | 567 |
| 126,000 | 1,030 | 1,578 | 988 |
| 252,000 | 1,837 | 2,041 | 1,833 |

The actual sample median was **125,758.5**. The individual leading medians use $b_{10}(\log h)^5$ rounded down. They covered only **27.93%** of this sample. The integrated calculation uses the varying sizes of the ten readings. It tracks coverage much better here while still missing 42 scales at half the cap. The leading formula is a conjecture about a limit and gives a poor finite forecast in this band. [Script](radius.py) · [Output at two quadrature orders](radius.txt).

## Why rank 231?

We first reanalyzed the full traces from [band 18](../probe/README.md) and [band 19](../isolation/README.md), each with 1,024 scales. The two radii were 215,519 and 252,000. This exploratory comparison used the results after they were opened.

A retained start passes the size, distinctness and step-exclusion checks. Each reading $n$ must have no proper prime divisor at most 997 or at most $n^\beta$. The additional cutoff 997 can matter at finite sizes. For each scale $h$, let $A_h$ be the number retained and $K_h$ the first genuine rank, with infinity if none. The files encode infinity as zero. We compared two models.

1. **Given the hit count, where do the hits fall?** Shuffle $x$ true labels uniformly among $A$ positions on each covered scale. The first rank has mean $(A+1)/(x+1)$ and variance $x(A+1)(A-x)/((x+1)^2(x+2))$. These follow by summing the tail $\binom{A-i}{x}/\binom Ax$. The table reports the departure of the sum in standard deviations using independent shuffles across scales. This check excludes uncovered scales.
2. **How quickly do hits accumulate?** Give each retained candidate an independent probability $p=(1+\log((1-\beta)/\beta))^{-10}$ of success. This uses the [unconstrained norm calculation](../notes/parity.md) as a heuristic for ten positions on one prime step. It also ignores the extra 997 cutoff in setting $p$. With $N$ scales, at rank $r$ calculate

$$
 D(r)=\frac1N\sum_h
 \big(\mathbf1_{K_h\le r}-p\min(r,A_h,K_h)\big).
$$

A search contributes possible trials only until it ends. This includes all uncovered scales up to their caps. Each term has mean zero under this model conditional on the caps, since each trial still in progress has success probability $p$. The statistic measures a difference in hits per scale. This quantity can differ from the gap in coverage probabilities. For each row we simulated 20,000 independent sets of geometric ranks with the actual caps. The final column compares the maximum absolute discrepancy over **all ranks** in that row with these replicates, using a plus-one tail. It does not adjust for selecting from six rows.

| Band | $\beta$ | Retained | First-rank sum | Shuffle mean | Shuffle deviations | Peak rank | Signed $D$ there | Simulation tail |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 18 | 1/3 | 435,068 | 128,195 | 131,549.60 | −1.12 | 223 | +0.0393 | 0.348 |
| 18 | 2/5 | 68,119 | 20,368 | 20,815.98 | −0.96 | 80 | +0.0234 | 0.744 |
| 18 | 9/20 | 14,107 | 4,476 | 4,521.73 | −0.48 | 3 | −0.0368 | 0.281 |
| 19 | 1/3 | 443,573 | 122,642 | 127,087.54 | −1.50 | 231 | +0.0672 | 0.043 |
| 19 | 2/5 | 69,738 | 19,430 | 20,186.85 | −1.64 | 39 | +0.0531 | 0.121 |
| 19 | 9/20 | 14,648 | 4,322 | 4,418.09 | −1.02 | 11 | +0.0304 | 0.428 |

The three cutoffs within each band reuse the same hits, 2,216 on 919 covered scales in band 18 and 2,391 on 918 in band 19. Their departures cannot be treated as independent replications. The largest excursion motivated the fixed follow-up above.

## Link to the conjecture

The [rank argument](../notes/clock.md) works at the conjectured radius with a much earlier screen whose logarithmic cutoff divided by $\log h$ tends to zero. In that setting the first-radius law is equivalent to a vanishing cumulative first-hit discrepancy with a specified normalization. The [large-box shuffle calculation](../notes/clock.md#7-a-comparison-that-preserves-the-actual-number-of-genuine-hits) explains how the ordering comparison becomes an exact asymptotic target with that earlier cutoff. Here $\beta$ is fixed and the reference conversion rate is a separate finite model. Even an exact match at rank 231 would leave both the shape at other ranks and the asymptotic question open.

## Replay and evidence

Use Python 3.12 with NumPy and SymPy and keep assertions enabled. Full scans require Bash, a C++17 compiler and OpenMP. From this directory run

~~~bash
bash replay.sh --quick
bash replay.sh --fresh
bash replay.sh
~~~

The first repeats the statistics from the checked-in lists, the fixed job hash and finite mathematical checks. The second repeats the new search and validation. The last also regenerates the two archived traces and extracts their ranks again. Existing full endpoint traces can be supplied in FRESH_TRACE, TRACE18 and TRACE19.

* [Exploratory extraction](extract.py) compares every genuine coordinate against the archived witnesses. [List sizes and ranks](ranks.txt) use pairs of columns for each cutoff in the order shown in the table. [Scorer](score.py) and [full results](results.txt) include finite checks with exact small subsets and censored lists.
* [Fixed plan](PLAN.md) · [Sample generator](plan.py) · [Full search](../isolation/pool.cpp) · [Factor recording](../isolation/near.inc) · [Verification](verify.py) · [New list counts, first ranks and genuine coordinates](follow.txt) · [Scorer](follow.py) · [Primary output](follow-results.txt).
* [Independent four-box check](subset.txt) uses the [alternative walk](../isolation/direct.cpp) with [cube-root tests](../probe/check_subset.py) and the band guard set to 19. All remaining boxes depend on the main enumeration for completeness. The second calculation of the readings and SymPy checks verify the retained rows. They cannot reveal omitted rows.

[Animation source and data](movie/README.md) reproduce the individual search, the sample and the comparison of the original and scaled grids.
