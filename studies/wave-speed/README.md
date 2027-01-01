# Prime Light • When the wall and the wave speed can both change

The target sequence is 500 times the positive heights of Riemann zeros, expressed in Hz as a display convention. We tested which combinations of speed and shape recover this sequence in a specified open resonator. There is no frequency calibration fixed by nature here.

## Results at a glance

The winning power-law simulation gave **v(y) = y^0.999967579** and recovered the unit circular arc up to reflection with maximum wall discrepancy 0.00005541 on a grid of 2,001 points. It predicted tones 9–14 with RMS error 0.0969 Hz. The predicted pitch of tone 9 was 24,002.548 Hz versus 24,002.575 Hz. Four of twelve runs recovered this solution. Several other runs performed very poorly.

For the winning speed, vertical travel time is the integral of 1/v. The time from height 1 to 2 is 0.693155 and that from 2 to 4 is 0.693171 in model units. The exact linear rule gives ln 2 in both cases. Its travel-time metric is the upper half-plane model of hyperbolic geometry. For the fitted law v, the metric is (dx² + dy²)/v², with Gaussian curvature v² (log v)″. In the normalized coordinates, the power winner gives −0.999968 to −0.999851 on heights 1 to 6. The associated geometry changes if the wave law or the normalization changes.

The inverse problem is ambiguous. After starting from the successful fit, 17 different speed and wall pairs matched the first eight pitches within 0.005 Hz RMS at the reporting resolution. Their next-six RMS errors ranged from 0.0666 to 27.2534 Hz. The smallest training residual in that comparison did not identify the best future prediction.

| Frozen calculation | Tones used | Validation tones | RMS error, Hz |
|---|---|---|---:|
| Constant speed, curved base | 1–8 | 9–14 | 1916.13 |
| Power law, direct search | 1–8 | 9–14 | 0.0969 |
| Independent finite elements, same winner | 1–8 | 9–14 | 0.0969 |
| Flexible law, direct search | 1–8 | 9–14 | 97.89 |
| Local follow-up, extra decay preference | 1–8 | 9–14 | 0.1500 |
| Local follow-up, four extra frequencies | 1–12 | 13–14 | 0.2076 |
| Power law with a local electromagnetic load | 1–8 | 9–14 | 0.0759 |

The flexible model contains the power family. Its initial search failed to find the known good region. It does not follow that all flexible speed laws fit poorly. The local experiments explicitly start from a successful neighborhood. Our searches compare finite candidate families with different budgets. No global optimum or uniqueness is claimed.

## Changing the outlet

Fitting used top height H = 6. A single common outlet suppresses transverse pressure variation there, which particularly affects high frequencies. Moving that boundary changes the model. With no retraining or clock adjustment, H = 6, 7, 8 and 9 respectively yielded 14, 19, 25 and 30 consecutive tones within 1 Hz in the first 30. At H = 6 the RMS error on 15–30 was 82.66 Hz. At H = 9 it was 0.155 Hz. The ideal circular wall control showed much the same loss of accuracy with the low outlet. Results do not improve monotonically for every mode or every summary metric. The 1 Hz criterion depends on the chosen scale.

A separate extrapolation at H = 13 scored tones 31–40 with no additional fitting. For the power winner the RMS error was 0.19659 Hz and the maximum error was 0.43791 Hz rounded up. On the entire held-out sequence 9–40, RMS was 0.16769 Hz. The larger guide is an exploratory design change. It was not the apparatus used for training.

The same speed law can be modeled with an out-of-plane electric field, a graded dielectric, distributed conduction, ideal magnetic walls and a local outlet. At H = 9 the new power winner requires a nominal refractive index ratio about 10.39 to 1. The electromagnetic test then gave 0.1410 Hz RMS over 9–30. The mathematical reduction is intentional. Light in vacuum retains its usual constant speed. No physical use of real materials or broadband optical mirrors has been demonstrated. Read optics/README.md for units, approximations and counterexamples.

## What was fixed

- Use u_tt + u_t = v(y)² Δu, a unit damping coefficient, x in [0, 0.5] and a reflective base given by six Bernstein control heights in [0.55, 1.4]. The scalar outlet is uniform in x with boundary dissipation 0.5/v(H). In the electromagnetic branch the load acts locally at every point on the top.
- The wave speed is normalized at height 1. Its logarithm is p t + q t² + r t³, t = log y. For the power-law run p is between 0 and 2, with q and r fixed at zero. The flexible search allows q in [−0.35, 0.35] and r in [−0.16, 0.16]. This is a choice of wave laws, not a search over every equation.
- Keep only resonances with Im z > 5 and 0.6 < −Re z < 1.5. Use the first selected terms in order. This gate, the wave equation and guide were inherited from prior work with knowledge of the forward relation. The complete spectrum contains other modes. The choice of gate may favor particular wave laws.
- One positive multiplicative calibration per candidate minimizes squared errors on the fitted frequencies. With six wall parameters, a speed exponent and a clock, there are already eight unknowns for eight observations. The labels in train.txt were rounded to the previous precision. The reference_old.csv target_hz column comes from the prior study's mpmath data. Other columns there describe that earlier study. The investigators have seen higher targets. The optimizers use only their specified labels.
- For the two direct searches, each seed starts with 56 trials, then uses 15 generations, crossover, mutations and three fresh samples per generation. The best twelve are rescored at an intermediate resolution. A local least-squares fit follows at two resolutions. The last step fixes the clock and reranks winners on a separate grid, still using only the first eight targets. The logs contain 13,058 power and 13,475 flexible evaluations including repeated vectors. The corresponding distinct vector counts at recorded precision were 12,846 and 13,290. Missing metrics denote too few selected modes in the guarded band.
- The 17 local profiles fix q, set r = 0 and refit p, the wall and the scale. These targeted examples demonstrate ambiguity without establishing how common it is. The two follow-ups also release r. One uses 12 training tones. The other uses eight tones plus their relative decay deviations from their own mean multiplied by the mean training frequency. This latter preference is an exploratory physical assumption. The apparent near-common damping was known from the prior model. No observed lifetimes were available. For the 12-tone follow-up use rms_13_14 as the test score. Its generic test_9_14 field includes training data.
- The formulas relating open hyperbolic shapes to a selected family of zeta resonances are known. The result does not establish the Riemann hypothesis or any special optical origin for primes. See [Levitin and Strohmaier §7.4](https://eprints.whiterose.ac.uk/id/eprint/147183/1/LS-journal-v2.pdf) and [Series, Hyperbolic Geometry, Chapter 2](https://warwick.ac.uk/fac/sci/maths/people/staff/caroline_series/hyperbolic_geometry_ma448_lecture_notes.pdf). The constant-speed spacing derivation applies only to flat bases under the specified boundary conditions.

## Running the study

Use Python 3.12 and a working copy because repeats can overwrite results. Run from this directory.

    python -m pip install -r requirements.txt
    python verify.py

The tests use fresh numerical checks and saved comparisons. They do not retrain. See lawcheck, optics and homogeneous for independent solvers and their commands. For the main sequence, change to laws. Use a separate copy and move the existing output directories power, flex, family, more and damping aside before training from scratch. The fitting scripts refuse to overwrite those directories. To verify the archived models only, start with score.py.

    python fit.py power --workers 4
    python fit.py flex --flex --seed 3011 --workers 3
    python profile.py power family
    python more.py power family more
    python decay.py family damping
    python score.py power flex family more damping
    python features.py
    python sweep.py power
    python height.py power more
    python beyond.py power more damping
    python audit_beyond.py

The most useful summaries are features.csv, sweep.csv, beyond.csv and the per-directory metrics.csv files. Solver and optimizer versions can change some search paths. Inspect the seed and coefficients in locked.json before comparing reruns to the frozen validations. The short verification suite checks the archived trial identities. Large extrapolations use dense matrices and several GB of RAM. All data are bundled and all computations ran on CPU.

## Precision note

The direct high-resolution exact-circle calculation at H = 13 missed the first reference tone by 0.00000411 Hz. This exceeded the initial 0.000002 Hz numerical check for that reference. A generalized eigensolver for M u = λ (K + M) u avoids representing a small eigenvalue next to very large ones. In guide.py the reciprocal option converts λ back to 1/λ − 1 and normalizes by the mass. The resulting maximum control error over all 40 tones was 0.000000200 Hz rounded up. For the learned law the two formulations agreed within 0.00000431 Hz. Both outputs are kept, including the original discrepancy. The final tests apply the original precision threshold to the reciprocal calculation over all 40 tones and to the direct calculation on the 10 extension tones. The highest 10 frequencies also moved by at most 0.000602 Hz between two direct grids. These are empirical convergence diagnostics, not rigorous numerical bounds.
