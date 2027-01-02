# Did genuine hits come early in a new sample?

**The apparent excess did not replicate.** We fixed the sample, threshold, direction and analysis [before searching](https://github.com/JoeLorenzoMontano/prime-light/commit/4bfadb669f32a61d93894858202f0f5df976116b). Among 3,072 new searches, 1,632 had a hit in the first 34% of screened candidates. Shuffling each list while preserving its actual hit count predicted 1,622.43. The excess was **0.312 percentage points**. The inclusive one-sided probability under that model was **0.351720142159**, above the planned 0.05 threshold.

| Sample | Scales | Hits anywhere | Scales with a hit | Scales with an early hit | Shuffle expectation | Excess in percentage points |
|---|---:|---:|---:|---:|---:|---:|
| Earlier [exploratory scan](../rank/prefix.md) at exactly 34% | 4,096 | 9,347 | 3,674 | 2,301 | 2,204.65 | +2.35 |
| **New sample** | **3,072** | **6,821** | **2,741** | **1,632** | **1,622.43** | **+0.31** |
| Of which, band 18 | 1,024 | 2,303 | 910 | 546 | 540.86 | +0.50 |
| Of which, band 19 | 2,048 | 4,518 | 1,831 | 1,086 | 1,081.57 | +0.22 |

The [plan](PLAN.md) calls for one pooled test on the **new** sample. The earlier maximum of 2.41 percentage points occurred at a slightly different fraction, $33/97$. Neither the maximum nor its data enter this test. The [output](results.txt) includes a descriptive breakdown by total genuine hits. We did not select a new cutoff or run a second test on those groups.

## What the comparison means

Each search has its own number $A$ of survivors after the [divisor screen](../isolation/near.inc), ordered by distance with ties broken by coordinates. The first $\lfloor17A/50\rfloor$ form the prefix. If a list had $x$ genuine hits, shuffle their locations uniformly without replacement. Independently repeat for each list. The resulting count of lists with at least one prefix hit is the reference statistic. Its standard deviation was 23.79 searches. The observed excess was 9.57 searches.

Across 449,143 prefix candidates there were 2,337 hits against 2,311.47 expected. Some fell in the same lists. Counting just the hits **beyond the first** in a prefix gives 705 against 689.05 expected. Subtracting those extra hits leaves the observed 1,632 covered scales. This is an accounting identity.

This test conditions on the hit counts, so it cannot verify how frequently genuine hits occur in the first place. It provides little evidence for an unusually early first hit here. It also cannot establish uniform placement, rule out smaller differences, or settle the [limiting first-radius law](../README.md#definition-and-conjecture). The cube-root cutoff in this experiment is much later than the one in [the asymptotic rank argument](../notes/clock.md#1-statements).

## What we checked

* A new sample excluded 4,096 earlier rank searches and 2,304 earlier validation scales. The sampled job files matched both locked SHA-256 values.
* The [verifier](verify.py) recomputed 13,253,620 reading labels on all 1,325,362 recorded survivors by expanding the norm in a different form. It checked every prime with SymPy and every recorded composite by checking its two prime factors and cutoff inequalities. It also checked bounds, distinctness, step exclusion and unique coordinates.
* An alternate full enumeration of the first four boxes per band matched all [1,807 candidates and 7 hits](subset18.txt) and [1,755 candidates and 16 hits](subset19.txt). For the remaining boxes, completeness relies on the primary scanner. Verifying recorded candidates alone cannot detect omissions.
* The [main score](score.py) convolves the individual hit probabilities using integer masses with denominator $2^{128}$, rounding downward after each update. Adding the entire lost mass to the tail gives an upper bound. The [independent audit](audit.py) ranks by direct counting and propagates tail probabilities forward in integers with denominator $10^{45}$, including a complementary failure calculation. Its [bounds](audit.txt) agree with the primary calculation. Both methods check small examples by exhaustive enumeration.

## Reproduce

Run these commands from this directory with Bash, Python 3.12 with assertions enabled and SymPy 1.14. Full enumeration also uses GNU C++17 and OpenMP.

~~~bash
bash replay.sh --quick
bash replay.sh
~~~

The quick pass regenerates job hashes, verifies the genuine starts in the compact tables and scores the test. The full pass regenerates both traces, rechecks every recorded label, repeats the eight alternate searches and runs the independent audit. To reuse saved raw traces set both environment variables TRACE18 and TRACE19 to their absolute paths. The default uses eight scanner threads.

Each row of the [band 18](lists18.txt) and [band 19](lists19.txt) tables lists the scale, survivor count, hit count and first rank (zero if absent). Next come eleven counts each for the prefix and remainder, indexed by the number of composite readings from zero to ten. Finally there is one triple of rank and coordinates per hit.

## Illustration

The [animation source](animate.py) uses the first covered band-18 search in sample order. We chose a window **around its known hit**, so its patch counts are illustrative. [The patch note](../notes/patches.md) explains the separate question of squares where every reading is composite. To render, run the command below with NumPy, Pillow, FFmpeg with x264 and the fonts specified in the [earlier film instructions](../rank/movie/README.md). Use an unused output path.

~~~bash
python3 -B animate.py PrimeLight-TenReadings.mp4
~~~
