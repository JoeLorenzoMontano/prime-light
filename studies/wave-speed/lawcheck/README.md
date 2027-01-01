# Independent check of the speed law and boundary

We recompute the frozen top-ranked power and flexible fits on a local finite-element mesh. The circular arc with speed v(y) = y provides a control. Each run keeps the original clock, outlet height H = 6, control heights, and speed coefficients fixed.

## Reproduce

From this directory, with NumPy and SciPy installed, run

    python verify_law.py
    python compare.py
    python -m unittest test_nodal.py

The first script reads the top row of ../laws/power/locked.json and ../laws/flex/locked.json in their existing training order. It independently assembles and solves each system. Only afterward does it read the first 14 target_hz values in ../laws/reference_old.csv. The second script reads the completed FEM predictions and compares them with the separate global Legendre solver in ../laws/guide.py, using (H, nx, ny, edge, order) = (6, 18, 68, 44, 10). The main solver and the comparison each use a single BLAS thread.

The file verification.csv includes the two meshes, decay rates, model frequencies, calibrated frequencies, residuals and errors. The file comparison.csv joins each fine-grid prediction to its target and its counterpart in the other solver. Positive errors mean the estimated frequency was above its target.

## Independent discretization

The modeled domain has 0 ≤ x ≤ 0.5 and b(x) ≤ y ≤ 6. The lower boundary b is a degree-five Bernstein polynomial in 2x, or sqrt(1−x²) for the circular control. For t = log y the speed is v(y) = exp(pt + qt² + rt³). The power family fixes q and r at zero. The base and side walls reflect. All nodes on the upper edge share a single degree of freedom.

For a time dependence exp(z time), the quadratic eigenproblem is

    [K + z(M + D) + z²M] u = 0.

K integrates the product of gradients over the domain. M integrates the product of the basis functions weighted by 1/v(y)². The only nonzero entry of D is 0.5/v(6) at the shared outlet. This fixes the mass damping coefficient to one. The shared outlet suppresses horizontal variation at the top and can shift the higher frequencies even with an exact circular wall.

Each local tensor element uses nodal polynomials on cosine points, with degree + 4 Gauss points on each axis. The vertical coordinate follows y = b(x) + (6−b(x))(4^s−1)/3 for a graded coordinate s in [0,1]. The two meshes use 5 × 20 degree-6 cells (3,721 scalar unknowns) and 6 × 24 degree-7 cells (7,225 scalar unknowns). We solve the full sparse linearization by shift-invert Arnoldi, without reducing the interior modes. Unit tests check the compressed outlet, constant field, weighted area, reflection symmetry and saved frequency comparisons.

As in the search, we sort the complex poles by increasing Im(z) and require Im(z) > 5 and 0.6 < −Re(z) < 1.5. The initial scan covers frequencies up to 32. If fewer than 14 poles qualify, the solver extends the range to 36 and then to 42. The first 8 frequencies are scored as training and the next 6 as test. The comparison checks numerical consistency for this finite model and decay rule. A finite spectral scan cannot certify completeness, and neither numerical agreement nor low target error establishes a unique law or a physical realization.

## Saved results

All errors below use the fine mesh and the experiment's illustrative Hz scale. The last column gives the largest absolute difference with the separate Legendre solver across all 14 frequencies.

| Case | Train RMSE | Test RMSE | Largest absolute test error | Largest solver difference |
|---|---:|---:|---:|---:|
| Circle with v(y) = y | 8.09e−8 | 0.08135 | 0.18174 | 2.42e−5 |
| Power winner 2019 | 0.03242 | 0.09690 | 0.15978 | 2.42e−5 |
| Flexible winner 3019 | 14.03076 | 97.88996 | 153.17308 | 2.33e−5 |

The largest change in a scored frequency between FEM meshes was 0.01277 Hz. Both fine-grid methods reproduce the circle’s 0.182 Hz shift at mode 14. The fixed top matters when comparing to a taller guide. The flexible family contains every power law, so its larger error here reflects the outcome of this particular search. It cannot show that extra parameters inherently worsen the best achievable fit.
