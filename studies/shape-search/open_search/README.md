# Open guide • From a wall to a recorded pulse

## Fit and verification

The wall is a degree-five polynomial in Bernstein form at u = 2x, with six independent control heights in [0.55, 1.4]. A circle is never passed to the optimizer. The unit arc is evaluated separately after locking the fits. The finite modal solver uses a mapped Legendre basis, the weak stiffness form ∫∇u·∇v and the mass form ∫uv/y². At height H only the horizontally constant outlet mode is free, with H u_y + u_t = 0. In mass-normalized closed coordinates the radiation damping is rank one. We compress the high part of the closed spectrum by positive quadrature. See wave.py for the full pencil. The independent nodal code uses a different top treatment.

Twelve random starts each drew 64 walls, half with correlated neighboring heights. Sixteen generations used differences, crossover, mutation and random injections. The best twelve survivors were rechecked, then the best was locally refined twice. A candidate with too few usable poles received 30,000 Hz penalty. All rankings used only train.txt and one global scale. Resolution settings are (H, nx, ny, tail cutoff, quadrature order). The coarse, middle and final fitting settings are (4.7,5,22,27,5), (5.3,7,28,30,6) and (5.9,9,35,31,7). Score checks use (8.4,14,55,42,8), then (9,18,68,43,10) for the winner. More resolution can **increase** error against a target because the optimizer can fit numerical inaccuracies. The winning optimization objective was 0.00330 Hz. The recomputed training error was 0.04050 Hz.

Seed 1032 won by a tiny difference among 11 nearly identical solutions. Its fitted multiplier is 999.99747566 Hz per model angular frequency. On a grid of 2,001 points its maximum height difference from the unit arc was 0.000023306 of a unit radius. Eleven solutions came within 0.0001 after reflection. Seed 1023 differed by 0.0884 and missed the next six by 612.47 Hz RMS. The smooth-count control in score.py inverts the leading zero-count trend at index minus one half. It does not use a fit.

The extension evaluates the frozen winner on two larger grids and compares to the exact unit arc with the theoretical scale. A sweep of lower decay cutoffs at 0.501, 0.51, 0.55, 0.6, 0.65, 0.7 and 0.74 returned the same first 30 selected terms. The exact arc has much smaller errors than the learned polynomial, below 0.000001 Hz in this run. This behavior is expected from the known scattering identity.

## Controls and physical sensitivity

Each of 12 other runs shuffled the seven training gaps and preserved the endpoints. Pairing the seeds also paired the initial populations. None of those best walls were within 0.05 radius of the arc. Their median refined training error was 850.48 Hz, compared with 0.04050 Hz for the original ordering. The permutations are a small diagnostic rather than a significance test. Some poor scrambled solutions were unstable across resolutions. Four lacked a complete test set in the trusted band. All appear in scrambled/compare.csv.

We randomly perturbed the six wall coordinates along 32 Gaussian directions, rescaling each to a given maximum absolute wall offset on the same grid. We left the clock unchanged. The table reports median RMS errors on tones 9–14 over those directions.

| Maximum shift as % of unit radius | RMS Hz |
|---:|---:|
| 0 | 0.141 |
| 0.001 | 0.179 |
| 0.01 | 0.976 |
| 0.1 | 9.53 |
| 1 | 108.86 |

The largest 1% miss was 1,651 Hz RMS. The selection can change discontinuously. These are smooth model perturbations, not fabrication tolerances.

## Sensor readout

The default rule selects by decay. We asked whether that family might also be visible after an impulse through the outlet. See visibility/README.md for the decomposition into modes, including failed raw-residue selection and ill-conditioning at time zero. The next test generated the recorded signal directly by applying a matrix exponential to the impulse state. It never summed preselected modes.

listen.py estimates frequencies from the single trace using a Hankel matrix pencil, delays 300 and 301 columns in the shifted data matrix, and retention above the larger of four times the median singular value or 10⁻¹⁰ times the top singular value. Each record begins at simulated time 10, with 720 samples spaced by 0.032. Only stable positive-frequency estimates in a fixed interval were kept. There is no prescribed count and no decay window in this readout. We chose the recording delay after looking at the modal response. Neither the noise levels nor the follow-up floor sweep should be read as a blind benchmark.

We added independent normal noise to each sample with standard deviation as shown relative to the delayed trace's own standard deviation. This says nothing about detector range relative to the original pulse. The two wide discretizations use the same 16 noise draws at each nonzero level. We resolved tones between 5 and 51 in angular model units. We report median ordered RMS errors on 9–30 only when all 30 estimates were found. We do not attempt to pair up missing entries.

| Added noise | Wide count | Wider count | Wide RMS Hz | Wider RMS Hz |
|---|---:|---:|---:|---:|
| 0 | 43 | 35 | — | — |
| 0.0001% | 30 | 30 | 0.182 | 0.204 |
| 0.001% | 30 | 30 | 0.297 | 0.289 |
| 0.01% | 30 | 30 | 2.228 | 1.885 |
| 0.1% | 29 | 28–29 | — | — |
| 1% | 22 | 22–23 | — | — |

Noiseless runs with the original threshold reveal tiny extra components. A separate threshold sensitivity check then varied the minimum retained fraction. At 10⁻⁶ both wide runs recovered 30 frequencies at about 0.178 Hz RMS on the withheld 22. A threshold as high as 10⁻³ also returned the right count but degraded those errors to about 80–88 Hz. Tone count by itself is insufficient. A real front end, finite bandwidth, drift and colored noise remain untested.

## Commands

From this directory, on a working copy, run the following to repeat scoring and exploratory tests on the bundled winners.

    python score.py results
    python extend.py results
    python compare.py results scrambled
    python tolerance.py results
    python listen.py results
    python floor.py results
    python visibility/inspect_port.py

To repeat the search into fresh directories, run

    python evolve.py --out new_search --workers 3
    python scramble.py --out new_scramble --workers 3
    python score.py new_search
    python extend.py new_search
    python compare.py new_search new_scramble
    python tolerance.py new_search
    python listen.py new_search
    python floor.py new_search

The independent crosscheck and visibility scripts default to results/locked.json. Use a separate working copy and substitute your own results directory to repeat them on a new winner. The largest grid requires several dense real matrices and works best with at least a few GB of free RAM.
