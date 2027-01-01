# Do nearby prime angles predict each other?

[Try all 1,533 starts](../../../angles.html) · [Geometry and proofs](GEOMETRY.md) · [Angle plan](PLAN.md) · [Run plan](RUN_PLAN.md) · [Lean](../lean/LatticeShells.lean)

We study consecutive primes **within the sequence $p\equiv1\pmod6$**. Other primes can intervene. Their [triangular-wave trace](../trace/README.md) is twice the horizontal coordinate of $(A,\sqrt3 B)$ with $p=A^2+3B^2$, $B>0$, $A\equiv1\pmod3$. This plane is a representation of integer data. The study uses no physical measurements or Riemann zero input.

**Finding.** A broad angle forecast failed in both later ranges. Very small turns do obey exact geometric constraints. The same constraints occur at composite lattice points. In a follow-up through 1.2 billion, we also found four runs of four successive primes in this subsequence where each gap was 24 larger than the last. We derive the conditional identity below and document how rarely it continued. We found no useful prediction of the next prime from these observations.

## 1. A test of the +24 rule

We assigned each point its canonical coordinates, then looked for the shortest possible step on this grid. Its squared length is 12. Two identical steps give a second difference in the squared radius of $2\times12=24$. The [short-gap argument](GEOMETRY.md#5-why-the-next-gap-can-grow-by-exactly-24) ensures that two successive shortest steps in the tested ranges must point in the same direction. The fitted angle model plays no role in this argument.

**Prospective rule.** Whenever consecutive primes $p,q$ in this class are one shortest step apart, guess that the next is $2q-p+24$. Count every eligible start with another prime in the window, including misses.

| Window | Triples | Guesses | Hits | Hit rate | Matched reference, hits |
|---|---:|---:|---:|---:|---:|
| 12M–240M | 6,186,434 | 1,090 | 41 | 3.76% | 51.44 |
| 240M–1.2B | 23,646,225 | 1,533 | 65 | 4.24% | 70.12 |

In the later window, 1,310 guesses were composite and 158 were prime but came after another eligible prime. Across all triples in that range the same gap formula held 1,074,517 times, or 4.54%. For the matched reference we excluded shortest starts, grouped the other triples by $(q-p,q\bmod35)$, and summed their empirical success rates over the attempted starts. Every attempt had comparison data. This is a retrospective comparison using the same window, with no claim about significance or independent trials. Matching modulo 35 accounts for divisibility by 5 and 7, leaving other arithmetic structure uncontrolled. Neither comparison suggests a forecasting advantage.

The [four longest runs in the later scan](runs.json) are below. Each yields two overlapping hits. There were also 57 maximal three-prime runs and 1,407 isolated shortest steps. Every interval boundary is treated as a cutoff.

| First | Second | Third | Fourth | Gaps |
|---:|---:|---:|---:|---|
| 299,134,321 | 299,134,327 | 299,134,357 | 299,134,411 | 6, 30, 54 |
| 772,756,603 | 772,756,609 | 772,756,639 | 772,756,693 | 6, 30, 54 |
| 974,906,953 | 974,906,971 | 974,907,013 | 974,907,079 | 18, 42, 66 |
| 1,007,395,861 | 1,007,395,867 | 1,007,395,897 | 1,007,395,951 | 6, 30, 54 |

For example, the first run has integer coordinate pairs $(8647,8648),(8650,8647),(8653,8646),(8656,8645)$. Each step adds $(3,-1)$ in these coordinates. Every seven straight positions include a norm divisible by 7, so a straight run above 7 has at most six prime points. The bound and the second difference hold without a claim that six consecutive primes in this subsequence attain it.

## 2. The original angle forecast

Train on 1,386,966 pairs in $(12,60]$ million. Partition the upper semicircle into twelve 15° sectors. Estimate the next-sector distribution in each row, adding one observation per cell. Freeze the table and score both later samples independently. The reference distribution uses the training next-sector counts, with one added to each. Mean log gain is the average base-two logarithm of the ratio of assigned probabilities. Negative means that the reference did better. The top prediction per row is the most likely next sector.

| Test window | Pairs | Correct sector | Bits per pair vs overall frequencies | Positive blocks out of 24 | Correlation of cosines |
|---|---:|---:|---:|---:|---:|
| 60M–120M | 1,639,576 | 8.346% | −0.0000484 | 3 | −0.000423 |
| 120M–240M | 3,159,891 | 8.334% | −0.0000726 | 1 | +0.000017 |

A uniform guess gets 8.333% in expectation. The model also fell behind uniform in log score. In a separate binary forecast, adding the current sector to the current residue modulo 35 made the log score for a gap of six worse by 0.000192 and 0.000203 bits per pair, respectively. These conclusions are specific to the tested predictors. They do not establish independence.

## 3. A finer test with a different result

For a possible turn $\delta$, define $t=4p\sin^2(\delta/2)$ using the first prime. We called $t<576$ a small turn. If $p\ge12$ million and the prime gap is at most 600, it must fall in one of 19 narrow bands inside that window. The [derivation](GEOMETRY.md) fixes their positions and widths without observing the next value. All gaps were scored, with no exclusions based on the future. The largest prime gaps in the two later windows were 444 and 486.

| Sample | Small turns | Outside the bands among small turns | Uniform expected outside | Bits per pair vs uniform |
|---|---:|---:|---:|---:|
| Primes 60M–120M | 2,386 | 0 | 2,678.33 | +0.002335 |
| Angles shuffled locally | 2,557 | 2,527 | 2,678.33 | −0.007908 |
| Represented composites | 2,379 | 0 | 2,676.01 | +0.002333 |
| Primes 120M–240M | 3,224 | 0 | 3,650.24 | +0.001651 |
| Angles shuffled locally | 3,397 | 3,318 | 3,650.24 | −0.005327 |
| Represented composites | 3,297 | 0 | 3,647.13 | +0.001649 |

The two held-out samples contain 4,799,467 prime pairs. Of these, 5,610 had small turns. A narrower region $t<9$ also had no prime pairs, compared with a combined expectation of about 792 under a uniform next angle. The excluded angular measure is a small fraction of the full semicircle. The positive fine-scale score reflects where an angle cannot fall. The composite control shows how much of that result is shared geometry.

The fine forecast is a density relative to uniform angle on $[0,\pi]$. At each start, let $f$ be the fraction occupied by the forbidden part of $t<576$. The density ratio is 0.01 inside the forbidden part and $0.01+0.99/(1-f)$ elsewhere. Clip arcs at the ends of the semicircle when computing $f$. The expected counts sum these fractions over all starts. This score covers turns of all sizes. It is separate from the categorical log score above.

**Controls.** We shuffled the angles once within consecutive blocks of 4,096 indices without moving the radii. In each range we also sampled an equal number of distinct represented composite norms without replacement, assigned one admissible point per norm by a randomized ordering of vertical coordinates, then sorted by norm. These points obey the same lattice constraints and need not have unique representations. The deterministic seed is 20261231 with stream offsets in [scan.py](scan.py). For the optional coarse control columns we fit each control on its own training interval. An initial diagnostic transferred the prime-trained model to composites. We changed that control after seeing the inappropriate residue exclusions it imposed on composites. The prime results and all fine-angle controls were unchanged.

## 4. What is established and what remains open

* [Panidapu and Thorner](https://arxiv.org/pdf/2105.11093#page=1) discuss angle equidistribution for split primes in the complex multiplication setting. That is a statement about the single-angle distribution. [Mok and Zheng](https://arxiv.org/pdf/2301.12823#page=3) investigate successive angles in a different, non-CM setting.
* The [shrinking-scale argument](GEOMETRY.md#3-a-shrinking-scale-consequence-for-consecutive-split-primes) combines the lattice identity with [Koukoulopoulos’s Theorem 1.2](https://arxiv.org/pdf/1405.6592#page=3). It bounds the number of consecutive split-prime turns in forbidden regions as the scale grows. It gives no count for how many should land in each permitted band. This argument and the conditional run analysis have not received independent external review. Priority remains unverified.
* [Lean 4.19](../lean/LatticeShells.lean) checks the lattice separation and congruences, the six closest displacements, the trace change depending on the gap modulo 12, the +24 identity for identical steps, and the obstruction to seven prime points on a straight run above 7. The prime representation theorem, collinearity from short gaps, asymptotic estimates, and empirical counts are outside that file.
* A useful next target is a quantitative prediction of the **number of shortest steps** per window after accounting for local divisibility and intervening primes. That would distinguish a law for actual prime occupancy of the grid from the geometric restrictions shared by its other points.

## Reproduce

Use Python with the repository dependencies, Node, and Lean 4.19.0 with its standard library. Run these commands in this folder. No network, GPU or cloud compute is needed. For a small self-test, add `--quick` to each of the first two commands. The quick angle run uses smaller radii solely to test the implementation, so the finite exclusion bound does not apply there.

```sh
python -B scan.py
python -B runs.py
python -B export.py --check
node check.js
lean -DwarningAsError=true ../lean/LatticeShells.lean
```

The first script generates canonical coordinates and checks them against all 393,908 earlier prime readings. It compares [summary.csv](summary.csv) and [details.json](details.json), including the matrices, block scores and shell counts. The second uses an independent sieve on $6k+1$ and an integer square criterion for the shortest shell, reconstructing coordinates for every accepted pair. It verifies [runs.json](runs.json) and [starts.json](starts.json). The browser code independently checks the 1,533 later starts by trial division and direct coordinate search. The study plans are local records of test design, with no formal preregistration.
