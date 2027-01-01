# Can two readings be wrong?

[Open the interactive comparison](../../../blind.html) · [Read the separation proof](SEPARATION.md) · [Explore sensor geometry](FOLDED.md) · [Previous five-scale experiment](../README.md)

The earlier test followed four known positions. Here the solver searched a two-dimensional region of the complex plane without an input list of zeros or a fixed horizontal coordinate. Both clean recordings found **6,147 interior crossings**, including 5,147 beyond the earlier test range. All matched a separately computed reference within 0.001. The initial design's worst discrepancy was below 3 × 10⁻¹² and the revised design's was below 1.1 × 10⁻¹¹.

The most useful finding is that two kinds of errors call for different checks. A filter can introduce its own zeros. We can bound where that happens. An error in the original wave can also move the underlying zeros. Two filters using the same wave can agree perfectly on the displaced values.

## How we tested the measurement

The [internal plan](plan.md) fixed the primary comparison and 0.001 acceptance rule before scoring. We knew of a near recurrence around height 6,028 from the earlier work. No external preregistration or independent replication is claimed. The [reference generator](reference.py) uses a different numerical method and never supplies starting points to the wave solver.

- The simulated ring has quadratic mode frequencies and complex decay coefficient D = exp(2iα). We reduced the decay by setting α = π/4 − 0.00055 to resolve the larger band. The [detector](detector.py) sums the oscillating modes for late times and the equivalent periodic Gaussian images for early times. This efficient use of the classical theta transformation builds known structure into the wave model. No data from a physical device enter the calculation.
- The record covers approximately ±6 units of x = log(t/π)/2. Grid A uses step 0.0001 and grid B uses 0.00009. A Fourier transform across the full record is evaluated at many horizontal coordinates, extending past both edges. Neither mesh contains ½ as a horizontal node. We locate phase windings and refine each candidate using a local degree-13 polynomial. The two grids use different Fourier lengths and spacings.
- Two mixtures combine the same five readings per output time. Each combines three-scale filters based on 2 and a second parameter b. Their multipliers are $M_j=F_2+jF_b$, with $F_k=(1-k^s)(1-k^{1-s})$. We vary the first weight and keep the second at 2. The clean transform contains the zeta factor by the [theta integral](https://dlmf.nist.gov/20.10) and [scaling identity](../PROOF.md).
- A single reading accepts every candidate strictly within the strip. The paired rule requires both readings inside and mutual nearest neighbors less than 0.001 apart. It retains the first location. The [scorer](score.py) separately requires a one-to-one complex distance below 0.001 from a [reference](reference_notes.md). A missed reference and an unmatched reading can describe the same displacement. Edge extras are readings inside the strip within 0.1 of the nearest vertical boundary. No edge cutoff is used to find or pair the zeros.

Across 113 simulated configurations, all 226 scans reported zero nonunit windings and no rejected refinements. This checks the numerical procedure on its chosen meshes. A finite grid can still miss close or multiple zeros. The full range is 10 to 6,500. [Results by band](results.csv) · [Run diagnostics](runs.csv) · [Individual edge entries](edge.csv)

## Calibration tests

We gave the five readings independent, constant Gaussian gain errors with fractional RMS 0.0001. Each pair of mixtures shared those errors. All four designs retained every reference match over the same eight draws. Each column below counts extra readings across the eight runs, with 49,176 reference checks per design. The full eight-draw comparison for the two intermediate settings was added after the first runs.

| Design | Second scale | First weight | Single edge extras | Paired edge extras |
|---|---:|---:|---:|---:|
| Original | 3 | 1 | 53 | 25 |
| Weight change | 3 | 0.1 | 50 | 8 |
| Spacing change | 3.0695645… | 1 | 53 | 18 |
| Both changes | 3.0695645… | 0.1 | 49 | 0 |

The new second scale is 2 raised to the golden ratio. It delays a simultaneous return of the two phases. The wider weight contrast moves the two outputs' filter zeros farther apart. The [argument with rational checks](SEPARATION.md) gives an improvement greater than **66 times in minimum ideal filter separation** through height 6,500. This is a distance ratio. It says nothing directly about the accuracy of noisy data or the significance of the golden ratio in the primes. We have no optimality result for these settings.

At the original 0.001 pairing tolerance, smoothing both record endpoints left the paired gain counts unchanged for the original and revised settings. A [post hoc threshold sweep](sweep.csv) showed that a tighter cutoff of 0.00003 also gave zero misses and zero edge extras on the original gain-only runs. The same cutoff lost 227 good matches with the revised settings. Thus the new design allows a larger cutoff on this benchmark. It is not necessary for perfect gain-only results. [Measured agreement gaps](gaps.csv)

### How far the guarantee extends

We bracketed the first loss of the revised design's 0.001 separation between heights **14,476.35788 and 14,476.35791**. A narrow, targeted wave scan confirmed a pair about 0.00097146 apart. Neither clean zero was inside the strip. See the [prediction, numerical check and window sensitivity](SEPARATION.md#4-the-first-failure-at-a-wider-bandwidth). This was a separate experiment above the blind search range.

## What happens under stronger noise?

We added a disturbance with field scale 0.0001, ten times the initial noise test, in addition to the 0.01% gain errors. This exploratory challenge uses four fresh draws per setting. A complex Gaussian record is spectrally smoothed, normalized to unit RMS before applying a cosine envelope and shifted by each log scale. Shared noise uses one record for all five readings. Separate noise uses five independent records. The control parameter is an absolute field scale, not a percentage of the measured wave.

| Noise model | Design | Matches of 24,588 | Misses | Edge extras | Other unmatched |
|---|---|---:|---:|---:|---:|
| Shared | Original | 24,468 | 120 | 9 | 120 |
| Shared | Revised | 24,467 | 121 | 0 | 121 |
| Separate | Original | 24,499 | 89 | 13 | 89 |
| Separate | Revised | 24,140 | 448 | 0 | 251 |

With separate noise, the revised design lost more matches. For equal independent tap noise the correlation between the two output perturbations is the normalized dot product of their coefficient vectors. It is about 0.990 for the original settings. Agreement between these two outputs supplies limited independent evidence. Correlation between the root positions also depends on the local derivatives.

### A simpler check on eight new trials

After seeing the above results, we [specified a local test](guard_plan.md) on the original design and ran fresh seeds 11700–11703 for both noise models. At each measured interior position z, use the corresponding filter multiplier alone. With d = 0.001, retain the point only if

$$
|M_j(z)|>d\left(3\log(2)2^d+4j\log(3)3^d\right).
$$

Throughout the disk of radius d, the real coordinate is between −d and 1+d. The triangle inequality and convexity of $k^x+k^{1-x}$ bound the absolute derivative by the expression in parentheses. Integrating along a segment proves that a retained disk contains no ideal zero of this multiplier. This sufficient condition can flag a genuine near-boundary signal as ambiguous. [The synthetic control](distance.py) shows that estimates at real parts 0.00005 and 0.99995 near height 6,028.0387 would both be rejected.

| Rule | Matches of 49,176 | Misses | Edge extras | Other unmatched |
|---|---:|---:|---:|---:|
| Single | 48,942 | 234 | 62 | 234 |
| Paired | 48,942 | 234 | 23 | 234 |
| Single with local check | 48,942 | 234 | 0 | 234 |
| Paired with local check | 48,942 | 234 | 0 | 234 |

**One checked mixture performed as well as two here.** The local check does not rule out a common signal error. Each trial reuses the same 6,147 reference heights and draws are shared across methods. The table summarizes repeated measurements, with no independent-trials inference. [Fresh trial data](distance.csv)

## Errors already present in the wave

Increasing the amplitude of the first cosine mode by 1% changes the ideal common factor from ζ(s) to ζ(s) + 0.01. This connects to classical [a-points](https://arxiv.org/abs/1402.0169). Both time mixtures agreed on 6,147 candidates but only 546 met the accuracy target. Averaging opposite positions canceled the faulty odd mode and restored all matches. A mode 2 fault survived this two-position average. Three equally spaced readings removed it.

A [separate geometry study](FOLDED.md) tests sensor placement. At ten microradians of angular error on one side detector, the two-position arrangement with one reading at 120° recovered 791 matches. With three detectors and both side detectors shifted in the same direction, all 6,147 matched. Opposite shifts reduced the count to 791 again. Symmetry cancels the leading shared angular error. Realistic independent misalignment, phase drift and finite spatial resolution remain important tests.

## Scope and reproduction

The separation argument uses standard complex analysis and Diophantine approximation. Related work includes [Lapidus and van Frankenhuysen on nonlattice recurrences](https://www.its.caltech.edu/~matilde/FractalStrings.pdf), [Albeverio and Cebulla on Müntz transforms](https://www.sciencedirect.com/science/article/pii/S0007449706000261) and [Milovanović and Joksimović on trigonometric quadrature](https://www.mi.sanu.ac.rs/~gvm/radovi/rad5-Bilten39n.pdf). Publication priority for the specific separation bounds is unverified. The simulation exploits a known relationship to zeta. It does not establish a new prime rule, a physical origin of the zeros or the Riemann hypothesis.

Run from this folder with the [project dependencies](../../../requirements.txt). These checks read the archive without changing it.

~~~sh
python -B verify.py --full
python -B bounds.py
python -B horizon.py
python -B reference.py --compare
node check_view.js
~~~

To repeat all 113 full-band configurations, use a new output directory. The raw candidate files can be regenerated locally. The repository archives the score tables, reference, diagnostics, edge detections and targeted windows. The worker count is optional.

~~~sh
python -B run.py out --workers 2
python -B challenge.py out --workers 2
python -B folded.py out
python -B triangle.py out
python -B taper.py out --workers 2
python -B followup.py out --workers 2
python -B score.py out
python -B summarize.py out
python -B distance.py out
python -B window.py --check
python -B window.py --smooth --check
~~~

The final three full-band scoring scripts write to the chosen directory. Compare numerical tables with tolerances across platforms. The two targeted window checks regenerate positions in memory and compare the two meshes. Run view.py with a destination HTML path to build a standalone viewer from the archived summaries.
