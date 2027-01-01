# From blurred waves to exact prime patterns

[Interactive experiment](../../groups.html) · [Sharp uniqueness proof](UNIQUE.md) · [Internal test plan](plan.md) · [Results](archive/scores.csv) · [Asymptotic argument](ONESIDED.md)

**Further work.** [Explore the updated lab](../../index.html), [read the periodic proof](PERIODS.md), [check the smallest sufficient counters](COUNTERS.md) and [verify the Lean files](lean/README.md). The [six-prime scan](../sixes/README.md) and [15-weight follow-up](../reach/README.md) test the next questions.

A wave can give a poor answer about one number and a precise answer about several numbers together. Take **40,529**, a prime. The single-number score was 0.353, below our threshold of 0.5. The score for its group was 74.09061. Rounding to 74, then using overlapping groups, put the prime back in the right place.

Two questions have different answers.

1. **If we know the totals, is the pattern forced?** Yes, for the weights and lengths below. The finite proof works for arbitrarily large starting numbers.
2. **Will the wave always give us those totals?** We obtained them in a held-out simulation. We have no such guarantee for a fixed number of measured tones over an unlimited range.

## An exact result about prime indicators

Start at any integer above 7 and count by 60. Mark a prime with a 1 and a composite with a 0. Take 13 slots at a time and add the weights below wherever a 1 appears. Move over by one slot and repeat.

$$
1,4,10,19,29,37,40,37,29,19,10,4,1
$$

**23 exact totals determine all 35 slots uniquely**, even if we allow every possible binary pattern as an alternative. This is sharp. Starting at 24,007, two different patterns fit the first 22 totals. The 23rd total is 66, while the competing pattern would need 67 or 68. For the seven weights $1,3,5,6,5,3,1$, the corresponding guarantee is 22 totals for 28 slots.

The [proof and explicit counterexamples](UNIQUE.md) use a simple property of primes. One position in every seven has to be composite. If two binary patterns fit the same totals, the differences between them satisfy a recurrence. Checking all possible starting differences shows that any nonzero difference surviving this long would put a prime at a multiple of 7. The decoder never needs to know where that multiple is. [Run the exact integer check](unique.py).

This is a result about what information is sufficient to identify a prime pattern. It also holds for other binary patterns with the same forced zeros. It gives no independent forecast of the next prime. We have not established priority for this formulation.

## Test on numbers from 30,001 through 60,000

The [earlier ring study](../ring/README.md) reached 30,000. For this test we fixed the settings in a [local plan](plan.md) after exploring lower ranges. We computed the measurements and then the labels, saving checksums at each stage. Only then did the [grader](grade.py) use a sieve. These are internal checks, without external preregistration. The underlying spectrum carries information about primes in every range.

Of the 30,000 integers, 22,000 are divisible by 2, 3 or 5. Setting those aside leaves 8,000 candidates, split into 16 classes by their remainders modulo 60. Each class has 500 slots and 488 complete windows of length 13. Only the 7,808 windows entirely inside the range enter the decoder. No starting labels are supplied.

| Method | False positives | Missed primes | Total errors |
|---|---:|---:|---:|
| Overlapping groups, simulation grid A | 0 | 0 | 0 |
| Same experiment, grid B | 0 | 0 | 0 |
| Individual scores, same frequency support | 601 | 998 | 1,599 |
| Earlier Hann window | 172 | 1,523 | 1,695 |
| Randomized phases and best binary fit | 1,817 | 1,824 | 3,641 |
| Always composite | 0 | 2,812 | 2,812 |

The largest absolute error in a group total was **0.37836**, below the rounding boundary of 0.5. Without the corrections for powers, 202 of 8,000 totals would have rounded incorrectly, including 196 of the 7,808 interior ones. The two numerical grids agreed to within $8\times10^{-10}$ on corrected totals. They sample the same model.

The [decoder](decode.py) checks all 4,096 initial strings of length 12. A final weight of one means the next bit is forced. Each class had exactly one consistent string. A separate dynamic program minimizes the sum of squared differences from the unrounded measurements. This agrees with the exact solution here and supplies a best fit when randomized phases give inconsistent equations. The randomized control scrambles the main phase sum while keeping the small-base corrections. The individual thresholds are 0.5 for the matched support and 0.75 for Hann. This compares specified methods, without optimizing every possible competing decoder.

A secondary test on 30,001 through 50,000 used the seven weights. It recovered 1,888 primes among 5,334 candidates, with maximum total error 0.31213. The corresponding single-number method made 914 mistakes. The ranges overlap. In earlier calibration at height 850 the 13 weights missed seven totals among 3,866 candidates. Perfect rounding is sensitive to scale and bandwidth.

[Results by block](archive/blocks.csv) · [Paths and consistency](archive/paths.csv) · [Small base scores](archive/bases.csv) · [Numerical data](archive/)

## How the frequencies enter

The 60-position simulated ring supplies 16 character channels associated with Dirichlet L-functions. We used 24,793 positive heights from its earlier archive and [50 low crossings](low.py) through height 10. The upper height is 1,420. For a candidate $n$ coprime to 60, write $\theta=60\gamma/n$, and let $h_j$ denote the symmetric weights centered at zero. Multiply the trigonometric polynomial $h_0+2\sum_{j>0}h_j\cos(j\theta)$ by a smooth taper to form $W$. The 13-weight setting cuts off at 1.4 radians with a 0.15 transition, the seven-weight setting at 1.7 with a 0.21 transition. The raw reading is

$$
\frac{60}{16\log n}\left[ W(0)-\frac{2}{\sqrt n}
\sum_{\chi}\sum_{\gamma>0}W(60\gamma/n)
\Re\left(\overline{\chi(n)}e^{i\gamma\log n}\right)\right].
$$

This implementation uses the critical-line specialization of the [local explicit formula](BRIDGE.md). The finite scan cannot certify completeness or every horizontal coordinate. The [numerical code](spectral.py) estimates contributions from higher powers using bases through 300 selected by the earlier low-number Hann readout. Powers of 2, 3 and 5 receive a separate adjustment for the inducing characters. It truncates these corrections at 300,000 and at log distance $|(n/60)\log(m/n)|<240$. These are numerical choices.

The [uniform-grid bounds](MARGIN.md) explain why these weights help. The ideal error is below 0.345 for the 13 weights and 0.415 for the seven, for *any* binary input. Actual log coordinates are uneven. The bounds do not cover the full simulation.

## Ordinary Riemann zeros and noise

In an exploratory [zeta-only run](ordinary.csv), 6,147 heights through 6,500 recovered every label from 2 to 4,600 with no preliminary removal of multiples. We used a direct smooth window through 1,200, then the 13 weights on consecutive integers. The higher-power corrections came from the first stage. The archived reference heights and a clean [simulated blind scan](../echo/blind/README.md) gave the same labels. The seven weights were tested through 3,800.

In eight earlier noisy recordings replayed here, a guarded single reading gave zero errors through 4,600. The paired rule made three errors, each at 4,600. Several additional sensor tests gave inconsistent rounded equations even when the best fit got every label right. [Full replay table](stress.csv). These trials reuse simulated data and do not establish laboratory performance.

## Further mathematics

The link between prime powers and zeta zeros is classical. See [Sakhr, Bhaduri and van Zyl](https://arxiv.org/abs/nlin/0212042) for numerical reconstruction and [Büthe](https://arxiv.org/abs/1511.02032) for smoothed explicit formulas.

A [separate draft](ONESIDED.md) argues that the complete complex zeta zeros through height $32768N/\log N$ suffice for sequential recovery for all sufficiently large $N$. It subtracts the contributions already recovered. It requires both coordinates with multiplicity, has an enormous constant and still uses order $N$ zeros. It assumes no Riemann hypothesis and proves no such hypothesis. It needs independent mathematical and literature review. Other drafts cover [integer weights](RECOVERY.md), [initialization](SMALL.md) and [periodic sampling](WHEEL.md).

## Repeat the checks

Use the repository [Python dependencies](../../requirements.txt) and Node.js for the viewer. Run from this directory. Only the first command is needed for the finite proof, and it uses the Python standard library alone.

```sh
python -B unique.py
python -B verify.py --full
node check_view.js
```

The full audit uses a fresh sieve, checks the manifests and all saved labels, traverses the rounded constraints backwards, repeats selected spectral sums, regenerates the ordinary reference test and checks the ideal margins. To regenerate the main run in a separate directory, use

```sh
python -B generate.py out --workers 4
python -B decode.py out
python -B grade.py out
python -B view.py out/experiment.html
```

The viewer is built from the checked-in archive. Floating point output can vary slightly by platform. Optional scripts `low.py`, `train.py` and `training2.py` regenerate low heights or revisit calibration. To reproduce the sensor replays after making the output directory above, run

```sh
cd ../echo/blind
python -B run.py out --workers 2 --select clean_original m1p1_original m1p2_original m2p1_original m2p2_original m2p3_original
python -B followup.py out --workers 2
python -B folded.py out fold5
python -B triangle.py out
cd ../../groups
python -B stress.py ../echo/blind/out --out out/stress.csv --workers 4
python -B ordinary.py --ring ../echo/blind/out/clean_original_1.csv --check
```
