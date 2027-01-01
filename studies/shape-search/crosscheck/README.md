# Independent check of the open guide

This implementation uses only NumPy and SciPy. It shares the continuous wave law and the given base shape with the search but uses a separate mesh, quadrature, outlet and eigensolver. It reads the frozen control heights and clock, never imports the search solver and performs no fitting. The exact circular arc serves as a numerical control.

## Reproduce

From the crosscheck directory run

```
python verify_open.py --workers 2 --out repeat.csv
python -m unittest test_nodal.py
```

The default input directory is ../open_search. Specify --root PATH if that directory is elsewhere. The solver needs results/locked.json in training order, train.txt and test.txt. It takes the first candidate, then the first whose maximum pointwise separation on 1,001 points is greater than 0.001 even after horizontal reflection. It retains each candidate’s fitted frequency scale unchanged. All eight training and six test labels are read for scoring after computing the independent spectra. The unit tests also inspect the included verification.csv.

## Discretization

Seek a free mode exp(z t) u(x,y) for u_tt + u_t = y² ∆u. The two sides and the curved base reflect. At y = H impose H u_y + z u = 0 pointwise. This condition is exact for the outgoing horizontal constant mode. It approximates the other transverse channels far above their turning points. The nodal solver allows variation across the outlet.

For arbitrary test field v the quadratic pencil K + z C + z² M uses

- K given by the area integral of grad(u) · grad(v)
- M given by the area integral of uv/y²
- C given by M plus the edge integral of uv/H along the top.

The horizontal coordinate runs from 0 to 0.5. The base is a degree-five Bernstein polynomial at 2x with six frozen control heights or, for the control, the exact function sqrt(1−x²). The grid concentrates cells at the wall corners. Each cell uses a tensor product of nodal Lagrange functions at cosine nodes. We integrate with degree + 4 Gauss points per coordinate on each mapped cell. The analytic map y = b(x) + (H − b(x))(4^v − 1)/3 uses a graded vertical parameter v from 0 to 1.

The coarse mesh has 5 × 20 cells at degree 6 with H = 8.4 (3,751 scalar unknowns). The fine mesh has 6 × 24 cells at degree 7 with H = 8.8 (7,267 unknowns). Each sparse generalized eigenproblem is solved with shift-invert Arnoldi on the full quadratic dynamics, without mode compression or reference frequencies. The scan partitions the interval 5 to 32 into six equal bins, centering each shift at real part −0.84. It requests 12 eigenvalues nearest each shift. If the interval contains fewer than 14 accepted modes it rescans 5 to 36 with 14 per shift. The code checks the radius covered and the normalized quadratic residual, deduplicates overlaps and uses the same decay window as the original search. It compares the first 14 accepted modes in order, retaining any additional selected modes in the CSV.

This cross-check measures numerical consistency for the assumed equation. The residual concerns the discretized equations only. Grid agreement provides an empirical sensitivity check. A rigorous error bound would need additional analysis. A limited Arnoldi scan cannot certify completeness. The shared choice to screen by decay and omit other modes remains a modeling assumption. No physical measurement is involved.

## Results in the saved run

Errors below use the fine grid and each locked clock. Maxima are absolute values. All entries are in the experiment's illustrative Hz scale.

| Boundary | Train RMSE | Train max | Test RMSE | Test max |
|---|---:|---:|---:|---:|
| 1032 | 0.040497 | 0.105746 | 0.141109 | 0.220868 |
| 1023 | 41.5404 | 68.3545 | 612.474 | 1121.785 |
| Exact arc | 3.65e−8 | 8.26e−8 | 1.19e−5 | 2.85e−5 |

For 1032, changing both the grid and the outlet height moved the first eight estimates by at most 0.000158 Hz and the next six by at most 0.01023 Hz. The largest normalized residual in the saved run was 6.95e−12.

Compare the independent predictions with the search solver by joining verification.csv at degree 7 to results/predictions.csv on seed and mode number (index). Among the 14 frequencies, the largest absolute differences for 1032 were 0.000457 Hz at the search solver's check resolution and 0.0000285 Hz at high resolution. For 1023 the largest difference was 0.000946 Hz or less at check resolution. The numerical agreement supports the reported score under the specified decay filter. It does not address whether the same filter is justified in an actual device.
