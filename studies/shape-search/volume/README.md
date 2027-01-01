# 3D control experiment · reflecting cavities

Eight independent searches each screened 1,024 distinct curved-roof cavities and refined the best one. They used the first eight positive zeta heights only, multiplied by 500 to express the reference in Hz. Each cavity received a single fitted frequency scale. We froze its geometry and scale before opening targets 9–14. The reference values are public and had been used before elsewhere in the project. The holdout is a separation within these scripts.

The best training fit missed **all six** subsequent tones on the low side. An ordinary rectangular box predicted the held-out tones more accurately. This particular search produced overfitting, with no evidence that this cavity family generates the zeta spectrum.

| Ordered model | Fit MAE | Fit RMSE | Fit max | Test MAE | Test RMSE | Test max | Test RMSE / mean test spacing |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Chosen cavity, seed 43202 | 37.3 | 50.0 | 97.1 | 3028.9 | 3171.0 | 3899.3 | 2.47 |
| Fitted rectangular box | 459.4 | 572.1 | 923.8 | 1971.9 | 2255.3 | 3249.7 | 1.76 |
| Affine function of index | 484.8 | 615.8 | 1099.6 | 2389.9 | 2664.0 | 4375.2 | 2.08 |

Errors are in Hz except the last column. The denominator is the mean of five consecutive differences among the six test targets, 1282.66 Hz. The median test RMSE across all eight finalists was 2914.99 Hz. The first eight fit frequencies help choose the winner and therefore exaggerate predictive performance.

## Reproduce

Python with NumPy and SciPy is sufficient. The run used NumPy 2.3.5 and SciPy 1.17.0. Use a working copy because scripts overwrite the corresponding results in the current directory. In this directory run the following, replacing the example CSV path as needed with the path to [extended.csv](https://github.com/JoeLorenzoMontano/prime-light/blob/b0a00b8dad979eacdeec8c6c8a756a3a5d00f2eb/cusp/extended.csv) in Prime Light.

```sh
python -m unittest -v test_solver
python train.py ../cusp/extended.csv --workers 2
python evaluate.py ../cusp/extended.csv
```

To rescore the saved fits without retraining, run only the last command with frozen.json and screen.csv present. Small differences are possible across BLAS implementations and local optimizers, especially near mode crossings. The sweep used no more than two processes with one BLAS thread per process.

## Physical model and numerical method

We used the scalar Helmholtz equation with homogeneous Neumann conditions on every wall, a simple model of rigid-wall acoustics. Physical points are (u, b v, h(u,v) w) with u, v, w in [0, 1]. Width b is between 0.52 and 0.85. The ceiling height is strictly positive and varies in both horizontal coordinates. With X = 2u − 1, Y = 2v − 1 and P(t) = (3t² − 1)/2,

    h = h0 exp(a X + c Y + d XY + e P(X) + f P(Y) + g P(X) Y).

Parameter order is b, h0, a, c, d, e, f, g. See solver.py for bounds. Two slopes are nonnegative to limit mirror copies. Every trial uses one connected volume, planar vertical sides and a single valued roof. This is one finite family. It does not explore arbitrary topologies or solve the vector Maxwell equations. A physical size or propagation speed is not determined by the fit.

The mapped trial basis consists of products of orthonormal shifted Legendre polynomials of indices i, j, k satisfying 5i + 7j + 9k ≤ 5D. The stiffness matrix integrates the dot product of transformed physical gradients with Jacobian b h. The mass matrix integrates the product of trial functions with the same Jacobian. A common b cancels. Gauss quadrature handles the roof and the vertical integrals are polynomial. The first constant Neumann mode is dropped. Positive frequencies are taken in increasing order with multiplicities. Every candidate uses the same rule, with no reassignment of modes. Raw angular rates are multiplied by the least-squares scalar (r · y)/(r · r) on the first eight tones.

## Search and controls

- 8,192 distinct scrambled Sobol points at D = 9. Each of eight independent populations provided one start for bounded nonlinear least squares at D = 9, 12 and 16. Limits are 85, 40 and 12 solver steps respectively, excluding derivative evaluations in the step limits. Including all derivative calls and final training solves, the 3D search took 11,740 eigensolves. Some optimizations hit their evaluation cap. Seed 43202 satisfied the relative cost stopping condition at every stage, but two of its parameters reached their bounds. Several finalists were visibly different. Two starts reached essentially the same solution. No global optimum is asserted.
- Each candidate's scale and rank were finalized at D = 20. The first eight frequencies alone determined the winner. Evaluation uses D = 24 with unchanged parameters and scale for all starts. An additional D = 28 check applies to the training winner only. Its largest shift over 14 tones was 0.0381 Hz from D = 20 to 24 and under 0.0027 Hz from D = 24 to 28. One nonwinning start, 43206, shifted by 139.93 Hz or less from D = 20 to 24, so treat that start's reported spectrum as unresolved. Numerical convergence is a diagnostic, not an error bound.
- A separate rectangular box has analytic frequencies proportional to √(i² + (j/b)² + (k/h0)²). Differential evolution fitted b and h0 in the same bounds plus the same scalar calibration. The affine baseline uses ordinary least squares of frequency against integer index with intercept. All baseline tuning used the same first eight targets.
- Four tests passed. They compare three known box spectra, compare a tilted roof to direct 3D quadrature with separately differentiated height, check mirror invariance, and check monotone convergence under basis enrichment.

The CSV screen contains first-stage candidates. The JSON training record contains all finalists, solver termination codes and calibration factors. The predictions CSV gives every frequency and signed error. The results JSON lists the metrics and numerical checks.
