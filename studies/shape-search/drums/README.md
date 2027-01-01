# Closed planar membranes

Can a smooth, asymmetric membrane with a fixed outer edge reproduce the first eight scaled Riemann zero heights and predict the next six? This test uses every mode in ascending order, counting multiplicities. The membrane has a uniform wave speed. It has no opening or damping. Its frequencies and the selected resonances of an open model answer different physical questions.

## Run

Use Python 3.11 or later with NumPy and SciPy installed. From this directory, run the commands below. The scripts use single-threaded BLAS and write results to local subdirectories, replacing matching files on a rerun. Use a copy to preserve the bundled results.

```sh
python planar.py check
python planar.py train
python planar.py test
python alignment.py
python synthetic.py
```

The file `heights.csv` reproduces the first column of rows 1–14 of the existing Prime Light `cusp/extended.csv` after its header. Training loads only the first eight rows and multiplies each by 500 to set the comparison scale in Hz. The test loads all 14 and checks the eight training values against the frozen file. These are numerical comparisons. The authors of the lab had previously seen the Riemann data. Only the fitting procedure withholds the six test rows.

## Method

Use the scalar Dirichlet Laplacian. A radial graph has physical radius

    R(t) = exp(a₂ cos(2t) + Σ [aⱼ cos(jt) + bⱼ sin(jt)]),   j = 3, 4, 5.

Seven coefficients have independent symmetric bounds of 0.36, 0.17, 0.17, 0.12, 0.12, 0.085 and 0.085 respectively. Choosing the axis so that b₂ vanishes fixes a rotation. This finite family can have lobes and asymmetry. It excludes holes, overhangs, arbitrary fine features and variable wave speed.

Map the disk to physical polar radius ρ = r R(t). Write L = d log R / dt. The Rayleigh quotient for a field u(r,t) is the integral of

    r [(∂ᵣu)² + (∂ₜu/r − L ∂ᵣu)²]

divided by the integral of r R² u², both over dr dt. Angular functions are Fourier modes through order m. Radial functions are degree 0 to n−1 Jacobi polynomials times (1−r), with a further factor r for nonzero angular modes. This enforces a fixed rim and continuity at the center. Gauss–Legendre quadrature handles the radial integrals. A periodic angular grid uses max(128, 4m+32) nodes. The generalized symmetric eigensolver returns squared frequencies. Fit one least squares multiplier, s = (f · y)/(f · f), to the first eight square roots. There is no intercept and no per-mode calibration. For local optimization, differentiate the symmetric eigenproblem and the common scale. At degeneracies individual ordered frequencies may be nondifferentiable.

Sixteen independent Latin hypercube batches of 256 shapes use seeds 45021 through 45036. Each batch winner starts a bounded least squares search. The (m,n) stages are (10,7) and (15,8), with evaluation budgets 54 and 24 per start. Recheck at (20,10) and keep the best five. Give each up to 22 further function evaluations at (20,10). Rank and freeze their scales using (31,12). The test recalculates each frozen shape at three levels, (31,12), (39,14) and (47,16), without refitting the scale. It reports the finest level. A disk uses Bessel zeros. The rectangle baseline fits an aspect ratio in [1,6] and a scale to the same eight observations. An affine fit of mode index to frequency is another baseline.

## Results

The search logged 5,454 evaluations during sampling and optimization, covering 5,417 distinct coefficient vectors. The final rankings were frozen before the test. Errors in Hz are relative to the chosen 500 Hz per unit scale.

| Model | Training RMSE | Test MAE | Test RMSE | Worst absolute test error |
| --- | ---: | ---: | ---: | ---: |
| Best training drum | 693.83 | 3189.10 | 3305.11 | 4289.68 |
| Circle | 989.74 | 2683.92 | 2798.32 | 3899.53 |
| Rectangle | 781.54 | 3054.85 | 3183.45 | 4135.22 |
| Affine trend | 615.81 | 2389.86 | 2663.98 | 4375.19 |

The drum's test RMSE is 2.58 times the mean of the five successive spacings among modes 9–14. In the winning drum, the largest change over the 14 predictions from order (31,12) to (47,16) was under 0.00001 Hz. The error therefore greatly exceeds the observed sensitivity to discretization. Resolution checks are empirical, with no rigorous error bounds.

The five training finalists aligned within 0.87% radial RMS of the winner after optimizing rotations and reflections on 4,096 angular samples. This percentage divides RMS radius difference by the winner's mean radius, without translations or rescaling. The alignment is a post-fit diagnostic. All five test RMSEs exceeded 3,290 Hz. Repeated convergence toward similar outlines is weak evidence when those outlines fail to predict the next tones. The search cannot exclude a better unsampled shape.

## Files and checks

- `results/frozen.json` records solver versions, all 16 intermediate results, five finalists in training order and their scales. Each row in starts gives the zero-based start ID, intermediate RMSE, coefficients and best initial RMSE.
- `results/train_trace.csv` contains the sampled shapes and optimization visits. Identical parameters evaluated repeatedly count once in the unique total.
- `results/frequencies.csv` and `results/metrics.json` contain ordered predictions, differences, and convergence data.
- `results/alignment.csv` and `results/contours.csv` give reflection and rotation choices, radial distances, and aligned finalist profiles sampled on a common polar grid.
- `python planar.py check` reproduced the unit circle's first 14 analytic frequencies to a maximum relative error of 2.27 × 10⁻⁸ and the offset circle's to 2.83 × 10⁻¹⁰. The offset case exercises the mixed derivative terms. The analytic derivative check against centered differences agreed within 1.01 × 10⁻⁷ in absolute unscaled frequency derivative.
- `synthetic.py` repeats the optimization on a manufactured spectrum from the same family with coefficients [0.18, 0.06, 0.05, 0.04, 0.018, 0.022, −0.05], scale 2950 and basis (40,14). The hidden shape is outside the initialization design. The synthetic test checks recovery under the assumed physics, without measurement noise. It cannot validate a physical realization.

The positive control recovered the generating radius function to a relative RMS of 2.11 × 10⁻⁷ after alignment. Its six withheld frequencies had RMSE 0.000635 Hz and maximum error 0.00125 Hz rounded up. This is an idealized in-family check. Both the generator and search use the same wave law and basis type. Results are in `control/`.

The winning Riemann fit nearly merges modes 8 and 9, at 20,925.002 and 20,925.005 Hz. The target gap between 8 and 9 is about 2,339 Hz. This is one visible failure of extrapolation at the fitting boundary. No test tones were included in the objective. The estimates may change between software versions at nearly repeated eigenvalues.
