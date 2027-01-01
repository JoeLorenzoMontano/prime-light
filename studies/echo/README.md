# One pulse, five time scales

**Follow-up** · [Blind tests through height 6,500](blind/README.md) · [Interactive comparison](../../blind.html)

[Open the viewer](../../echo.html) · [Read the mathematical argument](PROOF.md) · [Compare the earlier ring](../ring/README.md)

**Can a sensor add a zero that looks like part of the signal?** Yes. In this simulation, changing the detector position changed a repeating pattern along both edges of the critical strip. The first 1,000 interior zeros stayed in place. With a sensor at the pulse source, we can clear the edges by combining five time scales from a single recording. We can also change the weights and check which crossings stay put.

This is a model of a damped, rotating field on a circle. It requires coherent measurements of both field components. The modes rotate at rates proportional to the squares of integers. The Riemann zeros appear after a transform over logarithmic time. The ring has no physical units assigned and the results are numerical. The construction makes no prediction of a previously unknown prime.

## Why five?

Let H(t) be the source reading after subtracting the constant spatial mode. The following combination takes one value for each of five time scales, repeated throughout the recording.

$$ G(t)=7H(t)-H(t/4)-2H(4t)-H(t/9)-3H(9t). $$

Two requirements motivate the choice. A scaled copy of the field carries two early-time background terms. We want them to cancel. We also want to preserve reflection across the middle of the strip without adding any zeros on or between its edges. Each symmetric pair of scales has a periodic edge pattern. The periods associated with 2 and 3 have an irrational ratio, so they never coincide again at positive height.

The [proof](PROOF.md) classifies the minimum within finite real combinations of time-scaled copies of H, with exact reflection symmetry after a common change of time units. It requires simple endpoint cancellations and forbids other multiplier zeros on the closed strip. Five scales are necessary and sufficient. All such minimal filters use two pairs with the same sign in the centered representation and an irrational ratio of log spacings. If we relax symmetry, three suffice. If we only care about the open strip, the symmetric three-scale case also suffices.

This is a draft result about the measurement filter. The link between theta sums and zeta is classical. A targeted prior-art search found related work on Mellin transforms, exponential polynomials and almost-periodic returns. Publication priority for this precise classification remains unverified. See the [references](PROOF.md#sources-and-reproducibility).

## Which crossings moved?

The test interval is 10 < height < 1,420. Reference matches use complex distance below 0.00001 to the [stored reference list](../lattice/spectra/zeros.csv). Edge counts include both vertical boundaries, at real parts 0 and 1. We omit exterior candidates in this table.

| Observation or source filter | Reference matches | Edge crossings | Fitted symmetry weight |
|---|---:|---:|---:|
| Opposite the pulse, time ratio 4 | 1,000 | 310 | 0.500000 |
| One third around, time ratio 9 and rate 1.37 | 1,000 | 494 | 0.500000 |
| Source, three symmetric scales | 1,000 | 310 | 0.500000 |
| Source, five symmetric scales | 1,000 | 0 | 0.500000 |
| Source, three asymmetric scales | 1,000 | 0 | 0.525711 |

The first two rows use distinct observation points away from the source. They are outside the scope of the minimum theorem. We recorded the expectations for the second setting in [design.txt](design.txt) with a local checksum. The known identities informed both choices. This was an internal design check.

The edge spacings are 2π/log 2 and 2π/log 3 respectively. Moving the first sensor by just 0.037 radians removed all reference matches at the stated tolerance. Changing only the time ratio from 4 to 1.91² kept all 1,000 matches while the fitted weight shifted to 0.538782. A symmetry fit and an accurate list of zeros are different tests. Extending the early part of the one-third record reduced the worst reference discrepancy from about 0.00000109 to below 0.000000000003.

[Detector summaries](scans.csv) · [Source grid A](bank_A.csv) · [Source grid B](bank_B.csv) · [Extended record](longer.csv)

## A check using the same readings twice

Write the two contributions as F₂ and F₃, where

$$ F_k(s)=(1-k^s)(1-k^{1-s}). $$

Combine them as F₂ + F₃ and F₂ + 2F₃. A zero shared by the two multipliers would have to be a zero of both F₂ and F₃. This is possible only at 0 and 1, where they cancel poles. Consequently **the ideal full transforms share exactly the nontrivial zeta zeros**, including multiplicity. This identity holds whether or not the Riemann hypothesis is true.

To test the idea numerically, we chose two known exterior crossings near height 480.417 and their two neighboring interior zeros. Each simulation applied a separate constant Gaussian gain error to each of the five scales. The two weightings shared those errors. We tracked each candidate locally with degree 16 and degree 12 expansions of the sampled transform and checked agreement of the two refinements. The test accepted a pair if both positions fell strictly inside the strip and differed by less than 0.001.

| RMS gain error | Exterior candidates entering on first mix | Still accepted after checking both | Interior checks retained |
|---|---:|---:|---:|
| 0 to 0.0001% at four tested levels | 0 per level | 0 | 2,048 per level |
| 0.001% | 66 | 0 | 2,048 |
| 0.01% | 858 | 0 | 2,048 |

Each row uses 512 gain draws on each of two grids, with two positions of each kind per trial. Draws repeat across error levels within a grid. At zero error these are identical controls. The test tracks **four preselected positions**. It gives no global false-positive rate. A numerical counterexample to a universal tolerance already appears near height 6,028.039. The clean exterior zeros there differ by only 0.0000373. They would pass the distance check alone, although both are outside the strip. We evaluated the theoretical multipliers directly at that height.

[Local test design](pair_design.txt) · [Gain study](pair.csv) · [Simulation](pair.py)

## Even a clean edge needs a margin

The [bound](PROOF.md#how-close-can-a-false-zero-get) uses the nearest simultaneous return of two phases. It bounds the absolute value of the multiplier throughout a finite band. All rows use a first scale parameter of 2 and the same coefficient convention. The numbers are high-precision estimates of a mathematical lower bound, rounded for display.

| Second scale parameter | Heights 10 to 1,420 | Heights 10 to 1,500 |
|---|---:|---:|
| 3 | 6.17 × 10⁻⁵ | 6.17 × 10⁻⁵ |
| 3.0695645 | 6.37 × 10⁻⁵ | 6.37 × 10⁻⁵ |
| 3.0075895, tuned | 2.70 × 10⁻⁴ | 1.36 × 10⁻⁹ |

The tuned choice improves this bound about 4.4 times over the original band. The gain disappears when we include the near return at 1,432.226. A multiplier bound alone cannot establish a signal-to-noise ratio. [Full comparison and rational control](guard.csv)

## Numerical limits and hardware questions

- [Forward model](wave.py) sums damped complex modes with time t = exp(2u) and D = exp(2iα), with α = π/4 − 0.00225 in the baseline. The mode cutoff targets a decay exponent of 50. Both halves of the log-time record are computed directly. No zeta zeros, prime labels or reflected samples enter the wave calculation.
- [Search](scan.py) uses a Fourier transform along log time and phase winding around small cells in two dimensions. The mesh extends beyond both edges and omits ½ as a grid node. A local polynomial and complex Newton steps refine the crossings. An independent fit varies a weight from −0.3 to 1.3 to maximize overlap with a shifted conjugate reflection. The quadratic dispersion and choice of log-time coordinate already build in mathematical structure.
- [Filter tests](filters.py) repeat the source comparison with a changed time rate, damping and mesh. Reversing one contribution's sign gave 64 well-separated interior candidates away from the center in each run that also passed a multiplier check. This control had a negative winding on each mesh and unresolved near collisions. None of the scans certifies completeness.
- [Discrete rings](cells.csv) show the effect of finite spatial resolution. At 8,192 cells the second-order model recovered 100 of 1,000 crossings within 0.01. The fourth-order model recovered 797 at the same size. At 131,072 cells the latter recovered all 1,000 within 0.00001. Its stencil includes next-nearest neighbors. These numbers describe simulation grids.
- [Additive noise](noise.csv) tests the symmetry fit only. Across 12 seeds at 1% RMS complex noise on the raw antipodal recording, the median fitted weight was about 0.4951. The separate gain study above tests a different error source.
- [Moving detector](moving/README.md) explores how one detector could synthesize spatial measurements when the propagation law is known.

A useful next experiment would vary both calibration and additive noise across a new band, fit a frequency-dependent acceptance threshold on one set of simulations and score it on a separate set without supplying candidate positions.

## Reproduction

Use the [project dependencies](../../requirements.txt) and run these commands from this directory. The first two verify archived results without changing them. The full check repeats two detector scans in memory. Node.js runs the viewer checks.

~~~sh
python -B verify.py --full
node check_view.js
~~~

To regenerate the measurements and viewer data, run the following in sequence. The noise script uses multiprocessing with fork on Linux. The last command can take an optional output path for a standalone HTML copy. See the [moving sensor instructions](moving/README.md#reproduce) for its separate checks.

~~~sh
python -B scan.py
python -B filters.py
python -B controls.py
python -B noise.py
python -B guard.py
python -B pair.py
python -B view.py
~~~
