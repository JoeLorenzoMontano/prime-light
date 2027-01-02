# Does being alone at a distance predict ten primes?

**Rarely in this sample.** After testing divisors through 997, 2,387 of 2,391 genuine hits were alone at their norm. But 15,810,404 candidates were alone. That gives about **one genuine hit per 6,624 isolated candidates**. Grouping helps identify interference between starts. Most of the work of distinguishing primes from composites is still ahead.

## Full candidate counts

We [fixed the design and forecast](https://github.com/JoeLorenzoMontano/prime-light/commit/6862a008031e6f66b5e2c91d96b0363b86f71102) for 1,024 distinct prime scales in $(4^{19},4^{20}]$ at radius 252,000. Each candidate has [ten distinct readings](../README.md#definition-and-conjecture) above seven, all different from the scale $h$. A cutoff rejects a candidate if a reading has a prime divisor through the cutoff strictly smaller than the reading. A candidate is isolated if no other survivor has the same $a^2+3b^2$ anywhere in the box. The search radius is still $\max(a,|b|)$.

| Cutoff | Survivors | Isolated | Genuine among isolated | Hits per million isolated | Hits per million sharing a norm |
|---|---:|---:|---:|---:|---:|
| 151 | 328,245,485 | 319,234,782 | 2,307 | 7.23 | 9.32 |
| 997 | 15,832,274 | 15,810,404 | 2,387 | 150.98 | 182.90 |

These are ratios of pooled totals. At 997 the comparison group has only four genuine hits in 21,870 candidates. The data give no clear predictive advantage to isolation. The tests share the same genuine starts and the norm groups depend on the step.

We also ran a cheaper divisor test with a much larger survivor pool on the first 64 scales. Here are all three cutoffs on those same scales.

| Cutoff | Survivors | Isolated | Isolated share | Isolated genuine hits out of 152 |
|---|---:|---:|---:|---:|
| 19 | 1,522,362,624 | 510,328,330 | 33.52% | 34 |
| 151 | 20,513,762 | 19,937,532 | 97.19% | 146 |
| 997 | 989,201 | 987,815 | 99.86% | 152 |

The [asymptotic argument](../notes/transition.md) predicts a transition for a growing cutoff as the box grows. This single fixed box does not measure its limiting shape or speed. As a separate retrospective check we counted competitors of genuine starts at cutoff 19 across all 1,024 scales. There were 758 isolated hits. Only the first 64 have full candidate denominators at 19.

## Comparison with the finite forecast

| Quantity | Integrated forecast | Observed | Difference in model standard deviations |
|---|---:|---:|---:|
| Successful starts | 2,323.31 | 2,391 | +1.40 |
| Scales with a hit | 916.48 | 918 | +0.16 |

This comparison uses the [finite model](../model.md) and independent Poisson counts as a reference. The forecast incorporates the actual sizes of the readings at finite radius. The original conjecture concerns a limit across growing scales. One comparison cannot establish that limit.

All 23,910 prime readings were distinct across the hits. Choosing the lexicographically first successful coordinate pair on each covered scale gave 10,098 distinct primes including the 918 scale primes. The [incidence argument](../notes/incidence.md) explains why mutually disjoint hits matter. This sparse sample covers a small fraction of all eligible scales in the band.

## How much of the primality test is necessary?

**Exploratory follow-up after the full candidate counts.** Start from all 15,832,274 survivors at 997. For each reading $n$ also reject divisors through $n^\beta$. At $\beta=1/2$ this gives an exact primality test. Keeping the initial 997 filter changes the finite test for some small readings. It preserves every genuine hit and becomes redundant asymptotically at any fixed positive exponent.

| Exponent | Retained starts | Scales covered | Extra scales | Incorrect first radii |
|---|---:|---:|---:|---:|
| 1/3 | 443,573 | 1,024 | 106 | 1,017 |
| 0.4 | 69,738 | 1,024 | 106 | 993 |
| 0.45 | 14,648 | 1,024 | 106 | 864 |
| 0.475 | 6,206 | 1,023 | 105 | 629 |
| 0.49 | 3,565 | 988 | 70 | 323 |
| 0.495 | 2,935 | 957 | 39 | 165 |
| 0.499 | 2,477 | 928 | 10 | 27 |
| **0.4999** | **2,400** | **918** | **0** | **3** |
| 0.5 | 2,391 | 918 | 0 | 0 |

![Errors at the first radius, split into false coverage and early hits on genuinely covered scales](errors.svg)

An incorrect first radius includes reporting a hit on an empty scale. At 0.4999 the covered scales matched exactly. Each of the [nine extra starts](late_check.txt) produced nine primes and one semiprime. Six arrived too late to change the first radius. Three arrived earlier.

For example, at $h=864064858339$ the start $(66752,75614)$ passed at 0.4999. Its reading for $(m,r)=(5,1)$ was

$$
 3{,}005{,}716{,}961{,}077=1{,}732{,}219\times1{,}735{,}183.
$$

The smaller factor exceeds the cutoff. The only genuine start in the box was $(239197,181097)$. Its radius was 239,197, over three times the apparent 75,614. This shows why comparing the full first-radius curve matters even if a coverage forecast is correct.

The [endpoint draft](../notes/endpoint.md) bounds the probability of any discrepancy as the exponent approaches one half in the large-scale regime. Its implied constant gives no numerical error guarantee here. The main missing estimate is a **lower bound** for how many candidates remain near that endpoint as the scales grow.

## Verification and replay

Use Python 3.11 or later with NumPy and SymPy, GCC with C++17 and OpenMP, and Bash. Run from this directory, leaving Python assertions enabled.

```sh
bash replay.sh --quick
bash replay.sh
```

The quick check regenerates the forecast, verifies every positive witness, recounts the full norm group of each genuine hit at each cutoff, checks the separate four-scale totals, factors the nine late false starts and regenerates the chart. The full version repeats both searches, the independent subset enumeration and all endpoint checks. The full run needs several minutes and a few GB of memory. Lower the thread count with the OMP_NUM_THREADS environment variable if needed.

* [Inputs](plan.py) and [forecast](forecast.txt) use draw order. [Search results](starts.txt) are sorted by scale. Each row gives $h$, hit count, three triples of survivor count, isolated count and isolated genuine count in increasing order of cutoff, then every genuine coordinate pair. A zero triple at 19 outside the first 64 means the test was skipped.
* [Scanner](pool.cpp) and [group counter](pool.inc) adapt the existing validation search. The [filter at seven](../../lean/SevenFilter.lean) and other split-prime tests are followed by inert-prime tests. A separate enumeration recovers small readings below 1,000, including admissible composites. The key is the exact integer $(a^2+3b^2)/49$. The scanner uses strong probable-prime tests for rejection. [Verification](score.py) checks every positive with SymPy. [Results](results.txt) and [independent enumeration](direct.md) cover different checks. Exhaustiveness still depends on the search code outside the cross-checked subset.
* The [endpoint pass](near.inc) uses the [first twelve prime bases](https://arxiv.org/abs/1509.00864) and trial division. The [independent scorer](endpoint.py) verifies all prime labels and both factors of 1,812,439 semiprime readings among 443,573 starts, checks the exact integer inequalities for every exponent, and matches every genuine coordinate to the first pass. The ephemeral trace is regenerated during replay. [Totals](endpoint.txt), [counts](counts.txt) and [first radii](radii.txt) are in draw order where applicable. A radius of 252,001 denotes no hit within the cap.
* [Late starts](late.txt) list $h,a,b$. The [short check](late.py) independently factors their readings, verifies the 0.4999 inequalities by integer powers and reconciles the final two columns across all scales. [Chart source](chart.py).

These are numerical checks. The [existing Lean certificates](../README.md#what-lean-checked) concern finite existence at smaller scales.
