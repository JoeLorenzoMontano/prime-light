# How often do the first two candidates both fail?

**The fresh sample was consistent with the finite model.** Of 1,024 new searches, 760 had at least two candidates at the specified cutoff. The first two both failed in **28**, compared with **24.53** expected. The two-sided binomial tail was **0.529**. This is the single comparison fixed in the [plan commit](https://github.com/JoeLorenzoMontano/prime-light/commit/05b6fe015f7f4424114da9bc15b4ce8de3d792a7).

The searches found 2,218 genuine ten-prime starts on 889 scales. The search cap was 215,519 on every scale. We counted infinity as an answer when no point qualified by that radius. A false candidate has at least one composite reading.

| Divisor exponent | Candidates | Searches with at least two | Both first candidates false | Wrong first radius before check | Wrong first radius after check |
|---|---:|---:|---:|---:|---:|
| **0.495 (primary)** | **2,699** | **760** | **28** | **171** | **28** |
| 0.499 | 2,305 | 675 | 2 | 30 | 2 |
| 0.490 | 3,261 | 844 | 92 | 301 | 92 |

All error counts use **all 1,024 searches**. The last column checks the first candidate until a composite reading is found, then skips every candidate sharing that reading's center and returns the next remaining radius without verifying it. If all ten readings pass, it keeps the original candidate. The [two-mark bound](../../notes/two-marks.md) concerns this error on growing prime shells.

In this sample the first two candidates never shared a center at any of the three cutoffs. Thus an incorrect corrected radius required the first two both to fail. Ties can prevent a radius error even after two failures. Here the counts coincided.

## How to interpret the test

At exponent 0.495, the [comparison model](../../notes/marked.md) assigns probability 0.03227666 to two successive failures. The observed fraction was 28/760, or 3.684%. The reference model treats candidates as independent given list lengths. We used the smaller inclusive binomial tail doubled, as [specified](PLAN.md), and obtained the same rounded values with 60- and 100-digit decimal arithmetic. Agreement at one cutoff does not establish independence, quadratic decay or the first-radius law. The other rows are descriptive. The screen at 0.499 already tests divisors to very nearly the square root.

## Reproduction and checks

The [archived table](late.txt) starts each search with a line containing the prime scale. Each subsequent row contains the two coordinates of a candidate at exponent 0.490, followed by zero or more pairs of zero-based reading index and least prime divisor. An empty list of pairs denotes a genuine hit. The [scorer](run.py) independently expands the norms and verifies all prime labels and composite decompositions of these candidates with SymPy. Integer powers decide each stricter cutoff.

The [quick replay](replay.sh) also regenerates and verifies the locked sample digest. The full replay reconstructs the archive from the complete scanner and separately enumerates four entire boxes. The second method matched all [1,781 cube-root candidates and eight hits](subset.txt) there. For the other 1,020 boxes completeness depends on the scanner. [Recorded scores](results.txt).

From this directory, with Python 3.12, SymPy and assertions enabled, use the first command. The second additionally uses GNU C++17 and OpenMP. It accepts an optional FRESH_TRACE path to an existing raw trace.

~~~bash
bash replay.sh --quick
bash replay.sh
~~~
