# Prime Light • Recovering a wall from eight frequencies

A reproducible numerical study of three families of scalar resonators. We asked which systems can predict new entries in a particular ordered sequence after seeing its first eight. A second question was whether we can recover the sequence from an outlet recording.

## The short answer

A search over curved walls recovered the circular base of a known open hyperbolic guide, up to reflection, in 11 of 12 starts. The winner predicted 22 additional members of a **selected family** of damped oscillations with 0.1774 Hz RMS error. The largest miss was 0.3212 Hz on an illustrative 7–51 kHz scale. The other two systems were poor predictors.

The wave equation, width, reflection, radiation and decay rule were chosen with prior knowledge of the zeta connection. The new experiment asks how much of the wall we can recover once we have supplied those assumptions. The study does not identify a unique physical shape, determine the speed of light, generate a list of primes or establish the Riemann hypothesis.

## What exactly was tested?

Order the positive zero heights γ by size. Choose targets of 500 γ Hz, an arbitrary calibration so that a model frequency γ/2 maps to the target at a clock factor of 1,000. One global scale per candidate minimizes the sum of squared frequency errors on indices 1–8. Fit scores below were recalculated at the reporting resolution without changing that scale. RMS here means square root of the mean of squared prediction errors. Maximum is the largest absolute miss.

| Shape or reference | Fit RMS, 1–8 | Test RMS, 9–14 | Worst test error |
|---|---:|---:|---:|
| Open guide with fitted wall and original selection | 0.0405 | 0.1411 | 0.2209 |
| Same guide, counting weak modes as well | 1,756.33 | 5,757.48 | 6,887.52 |
| Open guide with straight sloped wall | 168.67 | 773.15 | 1,267.10 |
| 3D reflecting cavity | 50.05 | 3,171.02 | 3,899.32 |
| Fixed-edge drum | 693.83 | 3,305.11 | 4,289.68 |
| Straight-line trend by tone number | 615.81 | 2,663.98 | 4,375.19 |
| Smooth zero-count approximation | 253.82 | 292.28 | 451.03 |

- All numbers in this table are in scaled Hz. The six test labels were held out from optimization. Other work in this project had seen these reference data, so the split tests the fits within these models. It is not a historically blind test. The extension to 15–30 and the sensor analysis were added after scoring the original six.
- Across the three searches we logged 14,456 distinct open wall control vectors at CSV precision, 5,417 different drum coefficient vectors, and 8,192 distinct initial 3D roof samples before refinement. Some shapes may be physically equivalent under symmetries. These finite parameterizations explore a small part of all possible geometries.
- Convergence on similar outlines alone proved misleading. The five best drums were within 0.87% radial RMS after alignment, yet each missed the later targets badly. The same optimizer recovered a synthetic hidden drum in this family and predicted its withheld tones to 0.000635 Hz RMS.
- The 3D winner missed low on all six test tones. A rectangular box did better. One losing 3D start had poor numerical convergence. See volume/README.md.
- We made no change to the original winner when extending to tones 15–30. This new block had 0.1892 Hz RMS error. The independent finite-element check covers only 1–14. Its frequencies differed from the high-resolution search solver by at most 0.000029 Hz. The two calculations share the wave law and selection rule.

## Why an arc?

The domain is 0 ≤ x ≤ 1/2 with y above the reflecting lower wall. In dimensionless coordinates we used the scalar equation

    u_tt + u_t = y² (u_xx + u_yy).

The effective wave speed grows in proportion to vertical position. Waves can escape upwards. This geometry is related to a hyperbolic surface with a cusp. In the ideal case y = √(1 − x²), the known scattering formula contains a factor 1/Λ(2s) with Λ the completed zeta function. For a critical-line zero 1/2 + iγ, the corresponding pole in our time convention is z = s − 1 = −3/4 + iγ/2. Its imaginary part gives an oscillation rate. Its negative real part gives a decay rate. That decay and the zero's 1/2 coordinate are different quantities.

See Michael Levitin and Alexander Strohmaier, [Computations of Eigenvalues and Resonances on Perturbed Hyperbolic Surfaces with Cusps](https://eprints.whiterose.ac.uk/id/eprint/147183/1/LS-journal-v2.pdf), §7.4, equations 13–15. The other radii in these formulas share a zeta factor and can introduce additional poles. This is a known forward relation. Our numerical contribution here is the inverse experiment and the readout checks.

For the open guide we kept positive frequencies above 5 in model units, with 0.6 < −Re z < 1.5, as in the earlier Prime Light setup. We took the first members in order. There was no nearest-target reassignment. Lowering that minimum to zero adds 12 weak modes within 5 < Im z < 31 in the high-resolution result. The closed models use every positive mode in order. Between these experiments, the physics and observation procedure change along with the shape.

## See the evidence

- open_search/results/extension.csv contains the 30 targets, predictions, signed errors, decays, grid sensitivity and exact-circle control. For 1–14 the earlier two resolutions are also in predictions.csv.
- open_search/results/locked.json lists geometry, scale and seed in training order. scores.json reports the refined scores for the chosen fit and check scores for every seed. Counts and training histories are in seed-*.csv. The star denotes the trial seed.
- open_search/scrambled/compare.csv compares a matched randomized search to each real-data run. Rows with no checked test figure had too few modes in the trusted band. They are not zeros.
- open_search/results/trace.csv, listened.csv and microphone.csv give simulated outlet recordings, all estimated modes in the band and the test score where the count matches. floor.csv is the follow-up noiseless threshold sweep.
- open_search/visibility/README.md explains a separate calculation of the weights of all the modes in a modeled impulse response and the failure of the raw residue test.
- crosscheck, drums and volume each contain their own solvers, test outputs and instructions.

## Reproduce

Use a working copy because several scripts replace their own output CSVs. Our run used Python 3.12.16 on CPU. Change to this directory. Creating a virtual environment is recommended.

    python -m pip install -r requirements.txt
    python verify.py

The verification script checks the archived frequencies and metrics, then runs nine unit tests and the membrane's analytic checks. It does not retrain. See each subdirectory's README for full runs. Scripts use NumPy, SciPy and mpmath. BLAS, solver rounding, mode crossings and software versions can affect individual optimization paths. No cloud account, paid service or external data download is needed after installation.

The first 21 reference heights came from the reference column of the bundled cusp/extended.csv from [Prime Light](https://github.com/JoeLorenzoMontano/prime-light/blob/b0a00b8dad979eacdeec8c6c8a756a3a5d00f2eb/cusp/extended.csv). The extension recomputes all 30 with mpmath.zetazero. That CSV's other columns describe a previous calculation, not the present search.
