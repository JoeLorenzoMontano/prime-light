# Can waves pick out a row of ten primes?

**Two types of waves gave different answers.** Exact counts from triangular waves have a simple spacing rule on a successful row. A score formed from the first 1,000 Riemann tones picked the successful row 50.48% of the time in a paired test, consistent with chance. How far we usually need to search for the first success remains open.

[Proof and example at 13](spacing.md) · [Test plan recorded before searching](https://github.com/JoeLorenzoMontano/prime-light/commit/40d26ea4e3c9078069a0c818678a59e7260c2d67) · [Results](results.txt) · [Lean run](lean.txt) · [General conjecture](../README.md#definition-and-conjecture)

## How we got here

1. **The Riemann tones** are the heights of zeros of the zeta function. They enter a [classical formula](https://www.math.kth.se/math/GRU/2008.2009/SF2724/primenumbers.pdf#page=17) for the accumulated weight of primes and prime powers. The waves oscillate as a function of the logarithm of a number. In the [earlier grid experiment](../../../lattice/README.md) a square and a triangular grid shared 1,000 matching heights. Both transforms have a zeta factor.
2. **Triangular waves** use a different list of frequencies, starting 0, 1, 3, 6, 10. [Counting combinations of four](../../README.md) gives an arithmetic signal. Giving some combinations negative weight [locates a known prime on the grid](../../trace/README.md#a-geometric-interpretation) when it leaves remainder one on division by six. For 13 the signed count is 2. Halving gives 1 and $13=1^2+3\cdot2^2$ gives the other coordinate, 2.
3. **The grid** gives us a step and a way of generating related numbers from each possible starting point. We chose to [stretch by five twice](../../frequencies/README.md). Two initial numbers plus four at each stretch give ten. The starting point still has to be found. We call it a hit when all ten are distinct primes above seven and different from the scale.
4. **The proposed law** concerns how far we search for the first hit, across many prime scales. Here frequency means *how often a pattern occurs*. Neither set of tones by itself tells us that probability.

## A pattern in the signed counts

At scale 13, a successful group of four after the first stretch has signed counts **−24,676 → −24,652 → −24,628 → −24,604**. Each step adds 24. The next stretch subtracts 24 at every step. In general, at a scale $c^2+3d^2$ the step size is $12d$ and the direction alternates. This concerns the counts attached to the primes. The gaps between the primes vary.

The [calculation](spacing.md) derives that rule from the geometry, includes a near miss and states a converse with an explicit screening condition. It uses exact signed counts. It is separate from the following test, which uses only a short list of Riemann tones.

## A fixed prediction on 2,048 new scales

We [fixed the sample, choices and score](PLAN.md) before searching. In each box keep candidates with no prime divisor at most $v^{0.475}$ in any reading $v$. If both types are present, pick one ten-prime row and one near miss using the fixed seed. The higher average score wins. This is a comparison **within the same scale**, conditional on having both types in the box.

* Of 2,048 scales, 1,769 supported a comparison. The ten-prime row won **893**, lost **876**, and tied **0**.
* The win rate was **50.48%**, with a descriptive 95% Wilson interval of **48.15% to 52.81%**. The planned one-sided reference test against independent fair choices gave $p=0.351825$.
* This gives no evidence of an advantage for this particular score. Small effects, other scores and other ranges remain possible. The fair, independent signs are a reference model, without a theorem asserting such randomness for prime data.

A [separate small reconstruction](small.txt) used a different smoothing formula and 873 stored positive heights. On integers 2 through 50 it recovered the von Mangoldt weights with maximum observed absolute error about $1.46\cdot10^{-9}$. For example 13 gave $\log 13$, 15 gave zero, and 25 gave $\log 5$. This is a numerical example of a known connection. It does not validate a fixed score for much larger numbers. A [draft calculation](../notes/ordinary.md) gives an explicit growing-height construction and explains how mirror pairs can cancel changes in low-frequency scores.

## Can we estimate totals on a fresh sample?

For a count $X$ of ten-prime rows at one scale, count ordered pairs as $X(X-1)$. Sum both quantities over the scales. The [earlier rates](../genuine/hazards.txt) were applied without adjustment to the new screened counts of 11,958 rows and 70,266 ordered pairs.

| Method | Hits | Ordered pairs |
|---|---:|---:|
| Previous rates applied to new screened counts | 4,644.40 | 10,546.27 |
| Size-adjusted model integrated over each box | 4,577.54 | 10,274.68 |
| Search | 4,629 | 10,340 |

The first forecast was about 0.33% high for hits and 2.0% high for pairs. It had access to the target sample's screened totals. These are descriptive comparisons in the same size band. They do not determine which row will win or prove the limiting distribution. The search found a hit on 1,835 scales.

The [next mathematical question](../notes/hazards.md) is how often a row or a pair of rows survives the remaining tests. A [partial argument](../notes/logmass.md) concerns rows with a large prime factor at **every** position, which still permits composite readings. It is a proof draft for review.

## Reproduce the work

Run from this directory. The recorded environment used Python 3.12.16, NumPy 2.3.5 and SymPy 1.14.0, with GNU C++17 and OpenMP for full enumeration. The optional proof uses Lean and leanc 4.19.0. Floating-point output can vary in the last digits between platforms.

~~~bash
bash replay.sh --quick
OMP_NUM_THREADS=8 bash replay.sh
JOBS=6 bash check_lean.sh
~~~

* [Quick checks](replay.sh) reproduce the [locked digests](locked.txt), independently validate every archived late label in [late.txt](late.txt), compare vector and scalar cosine scores, rebuild the [paired data](pairs.txt), and reproduce both wave examples and the finite inequality checks. Each late block starts with a scale. Each following line contains the starting coordinates and zero or more pairs of a zero-based composite position and its smaller prime factor.
* The full run also rebuilds the search trace and checks its late rows. An [independent enumeration](subset.txt) of four boxes matched all 1,701 cube-root survivors and 13 genuine hits. Set TONES_TRACE to reuse an existing full trace.
* The [Lean build](check_lean.sh) checks [mirror identities](../../lean/Mirror.lean), [spacing arithmetic](../../lean/ToneSpacing.lean) and [witness lower bounds](../../lean/Genuine.lean) on 2,048 distinct eligible prime scales. The reported hits, ordered pairs and covered scales are **at least** the observed counts. The data proof uses native evaluation. Completeness of enumeration, sample selection, waveform identities, floating-point analysis and the general law are outside this certificate.
