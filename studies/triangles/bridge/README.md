# Choose the step first

[Later finite result and first-radius experiments](../first-hit/README.md) · The bound through 250,000 extends the earlier boxes discussed below.

[Explore the lights](../../../primepaths.html#scales) · [610 revised starts](minima.txt) · [1,945 additional starts](fives/revised/fresh.txt) · [First-success search](MINIMUM.md) · [Lean theorem](../lean/RevisedTen.lean) · [Earlier 18-prime examples](../paths/README.md)

Can a step chosen in advance support a complete prime pattern? **Two centered fivefold stretches work for all 2,556 eligible prime scales through 50,000.** Lean 4.19.0 checked a start within coordinate radius 390,866 at each scale. The first 611 scales include 7 and the original 610 primes from 13 through 10,000. The 1,945 additional scales above 10,000 all worked within radius 367,997.

**Correction.** A screening error discarded some genuine primes. All earlier starts remain valid, but the [corrected search](MINIMUM.md) found smaller radii for 293 of the original 610 scales and 942 of the 1,945 additional scales. Lean checks existence. The first radii depend on the separate search of smaller boxes.

[Review and references](REVIEW.md) · [Alternative proof of the analytic reduction](REDUCTION.md) · [Local tests](audit.py) · [Lean obstruction](../lean/Obstruction.lean)

At $h=7$ take $(c,d)=(2,1)$ and $(a,b)=(1340,100)$. This gives all ten primes. The same scale defeats every sevenfold first stretch under the distinctness requirement. The [review](REVIEW.md) explains how to detect the difference before searching.

A scale $h$ here multiplies **squared** distance. The actual length relative to the shortest step is $\sqrt h$. The scale is neither a prime we are predicting nor a Riemann zero. This is a problem on the integer grid that emerged from the [triangular wave model](../README.md). Its frequencies differ from the original zeta frequencies.

For the general result at almost every eligible prime scale, see the [proof for review](TYPICAL.md), [typeset source](PrimeScales.tex) and [finite inequality in Lean](../lean/OrderedMoments.lean).

## The original 610 scales

For each prime $13\le h\le10000$ with $h\equiv1\bmod6$, choose positive $c,d$ with $h=c^2+3d^2$. Such primes have a unique positive representation by [Hirschhorn, equation (1)](https://www.mat.univie.ac.at/~slc/wpapers/s42hirsch.pdf). The midpoint is $(a,b)$ and the directed step is $(-6d,2c)$, with squared length $12h$ on this grid. For $a>0$ put $r=\max(a,|b|)$. This is a box limit in coordinates, distinct from the geometric step length.

Each listed position has value

$$
n(m,k)=(ma-3kd)^2+3(mb+kc)^2.
$$

Use offsets $k=\pm1$ at $m=1$ and $k=\pm1,\pm3$ at $m=5,25,\ldots$. A stretch keeps the two middle positions to start the next round. We require every listed value to be prime, greater than 7, different from $h$, and distinct within that run. The numbers need not be consecutive or in increasing order.

* With $r\le1036$ there is a start for each eligible $h$ giving all **six** primes through $m=5$.
* With $r\le390866$ there is a start for each eligible $h$ giving all **ten** primes through $m=25$.

These two existence statements passed Lean 4.19.0 with warnings treated as errors. [Scales.lean](../lean/Scales.lean) covers the six-prime results for these 610 scales. [RevisedTen.lean](../lean/RevisedTen.lean) covers ten primes through scale 50,000. The latter uses a [proved odd-divisor scan](../lean/Fast.lean) on machine integers with explicit range checks. Both use native evaluation, so the compiler and evaluator are trusted. An independent C++ verifier reconstructs the rows from the previous pair and checks by trial division.

## What changed as the box grew?

These counts and ranks cover only the 610 scales from 13 through 10,000.

| Coordinate limit | Scales giving six | Total six-prime starts | Scales giving ten |
|---:|---:|---:|---:|
| 70 | 124 | 139 | 1 |
| 140 | 284 | 379 | 5 |
| 280 | 462 | 852 | 6 |
| 560 | 584 | 1,844 | 6 |
| 1,120 | 610 | 4,244 | 9 |
| 2,240 | 610 | 9,937 | 15 |
| 3,360 | 610 | 16,734 | 23 |
| 107,520 | 610 | uncounted | 457 |
| 215,040 | 610 | uncounted | 585 |
| 375,718 | 610 | uncounted | 609 |
| 390,866 | 610 | uncounted | 610 |

Through 3,360 there were exactly 23 ten-prime starts at 23 different scales. Two programs using different sieves and formulas reproduced the same 4,270 six-prime counts, the first witness at each scale and the complete list of 23. For larger limits we sought just the nearest successful start for each remaining scale. [MINIMUM.md](MINIMUM.md) explains the exhaustive search and its dependency on the code. The minimum claims go beyond the Lean statements.

The first six-prime hit had median radius 154 across the 610 scales. For ten primes the median was 60,389. The Spearman correlation of these two lists of radii was **0.0356** using average ranks for ties. In this range, ranking a scale as easy for the first stretch told us little about its rank on the second. This descriptive statistic does not establish independence or a law.

At $h=6637=17^2+3\cdot46^2$, six primes appeared at $(98,42)$. Ten took the largest radius in the study, 390,866, at $(384944,-390866)$. In the other direction, $h=613$ was the last to give six at radius 1,036 and gave ten at radius 24,997.

## Deeper runs

The earlier [three-round search](fourteen.cpp) at limit 331,968 supplied [two verified examples](deeper.txt). The original screen could miss other starts. We recomputed each from scratch, tested all 18 values including a fourth row, and used exact integer trial division in [deeper.cpp](deeper.cpp). Neither is a full four-round success.

| $h$ | Midpoint | $(c,d)$ | First 14 | Last four, in order |
|---:|---|---|---|---|
| 4,051 | (59,689, 268,793) | (28, 33) | All prime | Divisible by 1,447, 73, 103 and 19 respectively |
| 7,129 | (211,694, −784) | (77, 20) | All prime | Divisible by 79, prime, prime, divisible by 163 |

For 7,129 the two middle survivors are 17,506,341,730,013,887 and 17,506,309,523,153,887. The step length is about 84.4 times the shortest length. The previous full four-round example with a prime multiplier uses about 12,083 times that length. Losing either outer prime breaks the rule, even though the next middle pair exists.

Our [targeted four-round search](scan.cpp) recovered the earlier example at $h=145995121$ and yielded no smaller complete run in the batches below. The filters can skip tiny primes, and the input families and bounds cover only part of the problem. This is **not** a lower bound. The [shortest-step search](../branches/four/extension/README.md) concerns a different, fixed geometry.

## How the theory changes with the geometry

| Step restriction | Result in our notes | What remains open here |
|---|---|---|
| Globally shortest, $H=1$ | [Existing argument](../paths/LOWER.md) for one chosen prime and at most three factors at another position. A [proposed refinement](../paths/SWITCH.md) reduces three to two. | Two specified primes infinitely often. The two-factor draft needs independent review. |
| Horizontal change fixed at $-6$, so $H=c+\sqrt{-3}$ | [Two-column argument](RANK.md) using Lam, Schindler and Xiao gives two chosen primes simultaneously in a fixed centered tree. The other positions avoid any prescribed finite set of prime divisors. | A third prescribed prime. The length grows and $N(H)$ need not be prime. |
| Prime $h=N(H)$, direction allowed to vary | [Second-moment argument](TYPICAL.md) using Kai's preprint gives many starts for almost every eligible prime scale at any fixed finite depth passing the local test. | Whether every eligible scale works for centered fives. Universal success across admissible lists is false. |

The last argument counts two independent starts sharing a step. The common step is invertible in each local test in which its norm is nonzero. This makes the two success rates multiply exactly there, so the main terms cancel in a variance calculation. [local.py](local.py) checks this identity for the 18-position list at every prime through 43. The written argument covers all primes. The analytic work is separate from the finite certificates and has no external peer review or claim of priority.

**Prediction test.** In the region $3360 < R \le 663936$, the model predicted 14.45 three-stretch starts among the 1,945 upper-range scales. We found 16. The [data, method and next forecast](fives/RESEARCH.md) cover all starts in the specified region and distinguish them from the nearest start at each scale. The next forecast is 62.68 three-stretch starts among the 8,440 eligible scales above 50,000 through 250,000.

## Reproduce

Run from this folder with Python, NumPy, SciPy, Node and a C++17 compiler with OpenMP. The full Python replay uses about 600 MB for the prime sieve. The [minimum search commands](MINIMUM.md#replay) verify the full numerical table and the separate [Lean commands](../lean/README.md#choosing-the-scale-first) check existence.

~~~sh
python3 scales.py --rerun
python3 wide.py
python3 local.py
python3 audit.py
python3 ../paths/switch.py
node check.js

g++ -O3 -std=c++17 deeper.cpp -o /tmp/deeper
/tmp/deeper < deeper.txt
python3 seeds.py < ../../../scales.js | cut -d' ' -f1-3 > /tmp/steps
g++ -O3 -std=c++17 -fopenmp fourteen.cpp -o /tmp/fourteen
OMP_NUM_THREADS=5 /tmp/fourteen < /tmp/steps | sort -n > /tmp/deeper-found
# Check any additional starts separately. The two archived rows remain in deeper.txt.

g++ -O3 -std=c++17 -fopenmp scan.cpp -o /tmp/scan18
/tmp/scan18 97 97 146000000 1
/tmp/scan18 1 350 48000000 0
/tmp/scan18 351 850 24000000 0
/tmp/scan18 1 660 24000000 2
/tmp/scan18 1 390 145995120 0
~~~

The four-round program takes minimum and maximum input coordinate size, maximum $h$, and a mode. Modes 0 and 1 use $Z=7(x+y\sqrt{-3})$, with mode 1 also requiring a probable-prime multiplier. Mode 2 uses $Z=(2+\sqrt{-3})(x+y\sqrt{-3})$ with only one component zero at 7. Its probable-prime screens are only filters. Use independent exact checks for any output.
