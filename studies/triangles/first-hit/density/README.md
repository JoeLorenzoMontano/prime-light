# Testing the rate and the spread of ten-prime hits

**We tested 8,192 new prime scales.** At the predicted median radius, 1,009 of 2,048 scales had a hit (49.27%). The count of successful starts at twice the median was low enough to trigger our planned check. On 6,144 further scales the shortfall was smaller. The finite model merits more testing. The [general law](../README.md#definition-and-conjecture) remains open.

![Counts of starts relative to the forecasts at the largest cutoffs](rate.svg)

Each point compares total starts with the sum of individual intensity forecasts. The bars use independent Poisson counts as a reference. They show the range within two reference standard deviations of the model mean. Each study has a different mixture of scales. The follow-up uses two fixed cutoffs near twice the median. Table values below retain more precision. [Recreate the chart](chart.py).

## 1. Two tests fixed before the search

The [first plan and predictions](https://github.com/JoeLorenzoMontano/prime-light/commit/2d75c5a18d6847d3c1371f8cd39f6acc9032e093) cover five bands $4^j<h\le4^{j+1}$. A **start** is one point giving ten distinct primes. A **covered scale** has one or more such starts inside the specified box. At twice the size-adjusted median, we asked two different questions.

1. **How many starts succeed?** There were 4,269 against 4,407.94 predicted, a deficit of 3.15% or 2.09 reference standard deviations. This crossed the planned flag threshold of two. At 64 integration nodes the forecast rose to 4,410.93, giving a 2.14-deviation deficit.
2. **Given that count, how do successes group together?** There were 255 empty boxes. Conditioning on the number of successes separately in each band gives 276.97 expected, a deficit of 1.75 reference deviations. This comparison stayed inside the threshold. The unconditioned model expected 260.31 empty boxes.

| Band | Scales | Radius | Starts | Expected | Empty | Conditional expected empty |
|---:|---:|---:|---:|---:|---:|---:|
| 13 | 640 | 124,543 | 1,019 | 1,053.31 | 116 | 130.07 |
| 17 | 640 | 182,006 | 1,297 | 1,348.89 | 76 | 84.72 |
| 20 | 512 | 316,048 | 1,269 | 1,292.53 | 44 | 43.91 |
| 24 | 192 | 709,380 | 510 | 535.21 | 14 | 14.01 |
| 27 | 64 | 1,232,482 | 174 | 178.00 | 5 | 4.27 |

All five bands came in low on the number of starts. Lower counts can still yield good coverage if those successes land on more distinct scales. In the [previous sample](../validation/README.md) the 307 empty boxes at twice the median compare with 284.93 unconditionally and 303.35 after conditioning. That earlier comparison was exploratory. [Previous sample calculation](../checks/occupancy.py) · [Output](../checks/occupancy.txt).

The conditional reference allocates the observed $M$ starts in each band independently to scales with probabilities proportional to their forecast intensities. A scale of probability $q_i$ then stays empty with probability $(1-q_i)^M$. The variance includes the dependence between empty indicators. See the [plan](PLAN.md) and [all results](results.csv) for the formulas and counts of pairs. The reference assumes a model for deterministic arithmetic data. The flags are diagnostic, with no joint significance guarantee.

## 2. Coverage at other distances

| Cutoff | Covered | Finite forecast | Successful starts | Finite forecast |
|---|---:|---:|---:|---:|
| Leading median | 425 | 440.83 | 494 | 510.12 |
| Half the adjusted median | 381 | 411.76 | 427 | 462.24 |
| Adjusted median | 1,009 | 1,024.00 | 1,383 | 1,422.62 |
| 1.5 times adjusted | 1,488 | 1,505.80 | 2,695 | 2,756.05 |
| Twice adjusted | 1,793 | 1,787.69 | 4,269 | 4,407.94 |

Only the first line uses the leading large-scale formula to select a radius. It targeted half the scales but reached just **20.75%**. All expected counts in the table use the [integrated finite model](../model.md) at the corresponding integer cutoffs. The leading radius can be larger or smaller than half the adjusted radius depending on band. The limiting formula by itself works poorly as a numerical rule here.

Among 42,690 prime readings, 42,684 different values appeared. All six repeats come from a single adjacent pair at $h=19{,}534{,}178{,}143$ with starts $(13979,3255)$ and $(69895,16275)$. This is an example of the [six shared positions](../notes/correction.md#7-what-survives-for-genuine-primes). It contributes just one of 4,556 within-scale pairs.

## 3. A fresh check of the rate shortfall

After seeing the first stage we [fixed two new bands, cutoffs, input hashes and two comparison means](https://github.com/JoeLorenzoMontano/prime-light/commit/b3aa2f50935c2a637faee6e4936f1bf55abe0926). The new question concerned the number of starts at those fixed radii. We did not reuse the earlier observations in the comparison.

| Band | Scales | Radius | Starts | Integrated forecast | Empty boxes |
|---:|---:|---:|---:|---:|---:|
| 14 | 3,072 | 130,000 | 5,215 | 5,257.51 | 541 |
| 15 | 3,072 | 140,000 | 5,483 | 5,569.84 | 492 |
| Both | 6,144 | | 10,698 | 10,827.35 | 1,033 |

The observed count was 1.19% low. Its deviations were **−1.24** relative to the unadjusted 64-node forecast and **+1.91** relative to a fixed 3% deficit. Both survived the two-deviation check. This gives no firm basis for applying a universal 3% reduction. The 32-node sum was 10,817.07. The conditional prediction of 1,078.03 empty boxes was about 1.90 reference deviations above the observation, a secondary result in the same direction as the first stage. The [later check at larger scales](../paired/README.md) found more starts than predicted. See also the [analysis of extra starts](calibration.md). [Plan](FOLLOWUP.md) · [Forecasts](followup.csv) · [Output](followup_results.txt).

## 4. A separate route to a lower bound

For the planned experiment on bands 17 and 20, we kept only starts with all readings above a billion, then excluded small prime factors using each reading's own size. Among 1,152 scales there were 2,550 genuine starts in this subset. The extra cutoff removes 16 genuine starts from the main counts. The resulting finite experiment is separate from the median test.

| Minimum factor must exceed | Retained starts | Polynomial degree | Sum of lower estimates | Guaranteed genuine starts |
|---|---:|---:|---:|---:|
| $n^{1/3}$ | 502,279 | 7 | $3433/28$ | 123 |
| $n^{2/5}$ | 78,612 | 5 | $3643/5$ | 729 |

The [polynomial estimates](../notes/parity.md) combine counts of primes and semiprimes. Each retained reading has one or two prime factors counted with multiplicity. The estimated lower bounds were positive in both bands separately. A proof of the corresponding asymptotic estimates is still missing.

**Exploratory result after opening the data.** At the stricter cutoff, counting subsets of up to seven semiprime positions within starts, and keeping those totals separately for each scale, determined the exact number of genuine starts in all 1,152 cases. We recovered 2,550 starts on 1,030 scales. The [integer recovery argument](../notes/recovery.md) explains the sharp universal threshold of 55 retained starts for seven moments and why additional cases can also be certified. [Code](moments.py) · [Output](moments.txt).

## 5. Verification and replay

The two searches use the [existing enumeration](../validation/count.cpp) with zero radii for the unused smaller depths. The output for ten primes is retained. In the first stage each hits file lists band, scale, depth, cap, count and coordinate pairs. Each repeat file lists the scale and all coordinate pairs in the order of the follow-up generator. A scale alone means zero hits. See [scales](scales.txt), [first scoring script](score.py) and [follow-up scoring script](followup_score.py).

We verified all 149,670 prime readings across the two searches using separate integer calculations and SymPy below $2^{64}$. The [direct residue enumeration](../validation/audit.cpp), with [only the band and batch guards changed](audit.patch), agreed on every position in all 2,048 first-stage median boxes. The outer portions and follow-up boxes have one complete enumeration each. Verifying their reported hits alone cannot exclude missing starts. [Audit output](audit.txt).

The [roughness scan](rough.patch) reuses the initial sieve through 997, permissible since $n>10^9$. Its [classifier](rough.inc) uses the first twelve prime bases for the [strong probable-prime test](https://arxiv.org/abs/1509.00864) below $10^{15}$. For composites it tests divisors against the exact inequalities $p^3\le n$ and $p^5\le n^2$. The per-scale [histogram](histogram.txt) lists band and scale followed by eleven counts in increasing semiprime count for each of the two cutoffs. The [trace check](rough_audit.py) confirmed every all-prime position in the restricted set and independently factored one selected start per scale plus every start consisting entirely of semiprimes, 1,218 starts in all. [Output](rough_audit.txt).

From this directory run the following with Python 3.12, NumPy, SymPy, Bash, GNU patch and a C++17 compiler supporting OpenMP. The last four commands repeat the searches and may take several minutes each. They use temporary directories.

~~~bash
bash replay.sh quick
bash replay.sh forecast
bash replay.sh prime
bash replay.sh audit
bash replay.sh rough
bash replay.sh followup
~~~

These are AI-assisted studies with public project records. They have no independent registration, external review or formal proof of the analytic claims.
