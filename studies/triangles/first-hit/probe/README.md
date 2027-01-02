# Auditing the first candidate and recovering the hit count

On **1,024 new prime scales**, the search found 2,216 genuine starts on 919 scales. The [forecast](forecast.txt) expected 2,280.41 starts on 912.39 scales. The most informative result was how little information about the survivors sufficed to recover those totals.

* A [precommitted audit](#one-reading-per-first-candidate) of one reading per first candidate gave a 99% lower confidence bound of 470 genuine first candidates. We found 656 when we opened the complete data.
* A [retrospective check](#retaining-the-positions) using counts by position and pair of positions recovered every scale's hit count in this sample and the preceding one. This result describes information retained **after** the divisor tests. The method does not predict how these summaries are distributed across larger scales.

## One reading per first candidate

[Plan and random choices](https://github.com/JoeLorenzoMontano/prime-light/commit/ac3281bf645d40471bbdb92f10145e15ca2feecf) · [Masked result committed before scoring all readings](https://github.com/JoeLorenzoMontano/prime-light/commit/7d2ea61c33b4482d408209b9789b2422c22cfb2f) · [Full results](results.txt).

For each sampled prime $4^{18}<h\le4^{19}$, scan the [original ten readings](../README.md#definition-and-conjecture) to radius 215,519. We excluded scales from the earlier band-18 validation set. Require all readings to pass the size, distinctness and step-exclusion checks. Remove proper prime divisors through 997 and through $n^{0.49}$ for each reading $n$. The fixed 997 test is an additional finite restriction. It keeps genuine hits and becomes redundant as the scale grows.

Only the earliest surviving candidate on each scale was audited, with ties broken by $(a,b)$. Each false candidate has at least one composite reading. A uniformly chosen position catches it with probability at least one in ten. The probes were independent across the 1,024 scales. The scanner can generate all factor labels internally. The [audit](mask.py) uses those labels to apply the prescribed screen and tests only the selected reading for primality afterward. We moved one forecast import to the script entry point to resolve a circular Python import before scoring. The job bytes and forecasts matched the original commitments.

| Audit quantity | Result |
|---|---:|
| Scales with a candidate at exponent 0.49 | 987 |
| Probes finding a composite | 36 |
| 99% upper confidence bound on false first candidates | 517 |
| 99% lower confidence bound on genuine first candidates | 470 |
| Genuine first candidates after unmasking | 656 |
| Incorrect first radii, including false coverage | 331 |
| Of those, scales with no genuine hit within the cap | 68 |

The other 263 errors were on scales that did have a genuine hit later. Of the 331 false candidates, 285 had one composite, 38 had two, and eight had three. The [binomial argument](../notes/first-probe.md) gives confidence over the random choice of probes conditional on the candidate list. It gives no 99% guarantee about the asymptotic law. No independence between prime readings was assumed.

## A test of the predicted change of sign

For a given exponent let $A$ be the number of surviving starts, $D$ the total number of composite readings in them, and $P$ the total number of unordered pairs of such readings within a start. Both $A-D$ and $A-D+P/5$ are deterministic lower bounds on the number of genuine starts. The second bound credits back part of the repeated charge on candidates with several composites.

| Exponent | Survivors | Predicted linear | Actual linear | Predicted quadratic | Actual quadratic |
|---|---:|---:|---:|---:|---:|
| 0.47 | 6,987 | −514.71 | −588 | 219.56 | 147 |
| 0.475 | 5,840 | 534.03 | 508 | 974.98 | 932.6 |
| 0.49 | 3,364 | 2,077.21 | 1,990 | 2,122.16 | 2,040.2 |

The signs matched all six forecasts. At 0.47, the pair term alone moved the bound from inconclusive to strictly positive. Its size was below forecast. The model predicts different thresholds for the two bounds, approximately 0.472251 and 0.468791. These thresholds concern the [comparison model](../notes/frontier.md). The [marked example](../notes/marked.md) shows why a surviving-count curve on a range short of full primality can conceal the absence of genuine hits in an abstract model.

## Retaining the positions

This part was developed **after seeing the results**. At exponent 0.49, keeping $A,D,P$ separately for each scale restricted the new sample to 2,213–2,217 hits and 918–920 covered scales. Four scales had ambiguous hit counts. Three more were ambiguous in the [previous sample](../isolation/README.md).

Instead keep the survivor total, ten counts of failures at individual positions, and 45 counts of failures at pairs of positions. The [pair inequalities](../notes/position-pairs.md) resolved all seven remaining cases. In a triangle-free graph of failing pairs, no start can have three composite readings, so $A-D+P$ is exact. In the other ambiguous cases, the single-position counts forced the missing correction.

| Band | Scales | Counts resolved by three totals | Counts resolved by labeled pairs | Reconstructed hits | Reconstructed covered scales |
|---|---:|---:|---:|---:|---:|
| 18 | 1,024 | 1,020 | 1,024 | 2,216 | 919 |
| 19 | 1,024 | 1,021 | 1,024 | 2,391 | 918 |

All reconstructed counts matched direct verification. The solver sees counts, without witness coordinates or primality labels for individual starts. Constructing these counts still requires identifying failed readings. The totals here do not specify the exact first radius.

### Distance bands

At smaller exponents more composites survive. We divided each original box into concentric bands with equal area before rounding and kept the same 56 counts in each band. We used the small-count uniqueness rule when there were at most three starts and otherwise the computable intervals. We counted a scale as unresolved if even one band had an interval wider than one possible integer.

![Single and pair counts with different numbers of distance bands](bands.svg)

At 0.47, there were 282 unresolved scales with one band and four with eight. At 16 bands, every band count matched exactly on both samples, also at 0.475 and 0.49. This gives the bin of each first hit within the search cap. First-hit locations within a bin are still unknown from these summaries.

The [draft bound](../notes/position-pairs.md#4-a-bound-for-the-whole-first-radius-curve) predicts an upper bound of order $J^{-3}$ on the limiting probability of any ambiguity for exact pair reconstruction over $J$ equal-area bands. Its constant is not a practical finite error bar. The experiment used a sufficient interval test, which can leave cases open even if full integer optimization would settle them. The finite table does not estimate the asymptotic exponent.

## Reproduction

From this directory use Python 3.11 or later with NumPy and SymPy, Bash and a C++17 compiler with OpenMP. Leave assertions enabled. The full replay needs several minutes, memory for six workers, and temporary disk space for two traces.

```sh
bash replay.sh --quick
bash replay.sh --new
bash replay.sh
```

The quick check runs the forecast, masked audit checks, summary reconstruction, chart and mathematical checks using the recorded data. The second command also repeats the new search, compares a separate four-scale enumeration and verifies all factor labels in the new retained sample. The last command includes both samples and regenerates the distance-band comparison. The archived trace can be supplied through the ARCHIVE_TRACE environment variable.

* [Generator](design.py) and [random indices](slots.txt) use draw order. [Masked rows](masked.txt) contain $h,a,b$, the zero-based slot and composite flag, with $a=b=0$ and flag $-1$ for no survivor. [Bound](bound.txt).
* The new search reuses the [full scanner](../isolation/pool.cpp) with two changes to the input guards for band and radius. [Scorer](score_all.py) rechecks the 435,068 cube-root survivors and all 1,777,717 semiprime readings using the cross-term identity and SymPy. It compares all genuine coordinates against a second pass using the scanner's usual witness test. Both passes use the same initial search. A [separate implementation](check_subset.py) independently recovered all [1,638 cube-root survivors and seven hits](check_subset.txt) in the first four boxes. Completeness elsewhere depends on the search code.
* [Witness rows](witnesses.txt) give $h$, genuine count and all successful coordinate pairs. [Histograms](histograms.txt) list $h$, cube-root survivors, semiprime occurrences, true first radius, first radius at 0.49, composite count of that first candidate, then 11 counts by number of composites from zero to ten for each exponent in increasing order. The missing radius is 215,520 and the missing composite count is $-1$.
* [Integer check](integers.py) and [output](integers.txt). [Labeled reconstruction](positions.py) and [output](positions.txt). The summaries for [band 18](positions18.txt) and [band 19](positions19.txt) give $h$, $A$, ten individual counts in scanner order, then 45 pairs in lexicographic order. [Shell calculations](shells.py), [tabulated results](shells.txt) and [chart generator](chart.py).
