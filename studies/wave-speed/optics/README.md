# Can a dielectric guide mimic the open arc?

A 2D Maxwell model reproduces the scalar equation under specific assumptions. The shape alone is insufficient. Replacing its magnetic mirrors with ordinary perfect metal loses the entire selected family in the scanned band. All results here are simulations.

## Results on the highest grid

The original training split used modes 1–8. The next six give these errors in the original illustrative Hz scale. The last column shows the largest movement among modes 1–14 when refining the mesh.

| Guide | Selected / in band | Fit RMSE | Test RMSE | Test RMSE after clock refit | Largest movement |
|---|---:|---:|---:|---:|---:|
| H = 6, maximum n = 6.92802 | 14 / 28 | 0.0405 | 0.1213 | 0.1014 | 0.0839 |
| H = 6, maximum n = 6.90000 | 14 / 28 | 27.362 | 40.164 | 8.099 | 0.0796 |
| H = 5, maximum n = 5.77335 | 15 / 28 | 0.0407 | 33.042 | 33.066 | 0.0824 |

The small profile change shifts all frequencies and changes their spacing. Resetting a single clock helps but leaves substantial errors. Shortening the guide preserves the fit to the lower frequencies while damaging the higher ones. In the 16-case sweep the fine-grid PEC control gives 25 poles with **zero** passing the decay filter. Closing the top gives 44 and zero. Removing bulk conduction gives 44 and 16, with about 3,457 Hz test RMSE. These are conditional spectral comparisons, with some modes changing rank. They do not establish a unique profile, a universal material tolerance, or a statement about all zeros.

## Polarization and material law

Use electric field perpendicular to the drawing, with components (E_z,H_x,H_y) independent of the third coordinate (TM to z). Let physical distance be L times the plotted coordinates and physical time be T times dimensionless time τ. Use constant μ₀, permittivity ε = ε₀ n² and conduction current σ E. Eliminating the magnetic field in Maxwell's curl equations gives

    Δ_physical E_z = μ₀ ε ∂²_time E_z + μ₀ σ ∂_time E_z.

Here n specifies the **real permittivity**. Conductivity makes the propagation index complex. Choose the nominal top index as one, H as the top coordinate, T = HL/c₀ and σ = η ε/T. For u = E_z this gives

    Δu = (n/H)² (u_ττ + η u_τ).

Thus n = H/y and η = 1 reproduce u_ττ + u_τ = y² Δu. Spatially varying ε multiplies the electric time derivatives. Interchanging the two polarizations would put inverse permittivity inside spatial derivatives in the lossless magnetic-field equation. Ordinary dielectric grading then solves a different problem.

* Reflecting sides and curved base require zero normal derivative, equivalent here to ideal perfect magnetic conductor (PMC) walls for oscillating modes. A perfect electric conductor (PEC) enforces E_z = 0 on these walls. A symmetry plane can supply a magnetic boundary in a symmetric continuation. A curved base would require its own implementation.
* The top obeys H u_y + g u_τ = 0 pointwise. In SI units Faraday's law gives the resistive termination E_z = (Z₀/g) H_x for outward power in the positive y direction. Here Z₀ = μ₀ c₀. For η = g = 1 and n = H/y the horizontally uniform wave F(τ − log y) satisfies both the PDE and the outlet exactly. A local resistor need not match other transverse modes, a changed profile or a changed loss. g = 0 closes the top magnetically.
* The energy of the scalar field decreases by the volume integral of η(n/H)² u_τ² and the top integral of (g/H) u_τ² per unit time. Hence all tested loads and loss terms are passive.

At H = 6 the locked base reaches y = 0.866049. Nominal index runs from 1 to 6.92802, so relative permittivity reaches about 48. The conduction loss tangent at real angular frequency ω is η/(ωT), about 0.141 to 0.033 over the 14 reference frequencies. The assumed coefficients are frequency independent over a factor of 4.3 in frequency. No measured material, finite-thickness implementation, broadband magnetic wall, optical dispersion model or detector is supplied.

**Example scales.** A pole s has frequency Im(s)/(2πT). A choice of 1/(2πT) = 100 MHz makes the guide width L/2 about 39.8 mm at H = 6. The nominal conductivity ranges from 0.00556 to 0.267 S/m. Choosing 20 THz instead would give a width of 199 nm and span about 141 to 608 THz, with conductivity scaled up 200,000 times. This is a dimensional rescaling. Physical constants alone do not select these frequencies or a visible color. The table uses the original illustrative clock, about 1 kHz per unit of Im(s).

## Controls

The coefficients and scale in frozen.json are copied from entry 0, final stage of open_search/results/locked.json (seed 1032). Its 14 labels come from train.txt and test.txt in that directory. There is no geometry search here. The six coefficients define the Bernstein polynomial b(2x) on 0 ≤ x ≤ 0.5. We use the original clock except in the separately marked recalibration diagnostic.

For a chosen maximum nominal index C, smoothly soften the entire profile at H = 6 while preserving its value at the outlet. With b₀ = min b,

    d = (H² − C² b₀²)/(C² − 1)
    (n/H)² = (1 + d/H²)/(y² + d).

This becomes the original law at C = H/b₀. C = 1 is the uniform limit. Each case keeps σ/ε fixed. A different way to reduce contrast would give different errors. The short cases instead keep the exact inverse-height law and lower H with L = c₀T/H to preserve the clock and unit top index. These alter the termination location relative to the width. For the first nonuniform transverse mode the local lossless cutoff at the top is 2πH. At H = 5 this lies close to the upper end of the band. A pointwise load can then be a poor substitute for the infinite guide.

The scan covers 5 < Im(s) < 32 and 0 ≤ −Re(s) < 1.5, allowing roundoff at zero. Every pole found in that window is logged, including weak modes. The previous experiment selected only 0.6 < −Re(s) < 1.5. We keep that convention and compare the first 14 selected poles **in order**. A partial group has no score. Added or missing modes can change subsequent ranks. Counts are restricted to the scan window. The filter is a modeling choice and gives no guarantee that an experiment would resolve these poles.

## Numerical method

tm.py adapts the local quadrilateral finite-element solver from crosscheck/nodal.py, retaining the full outlet trace. The quadratic pencil is K + s(η M + g D) + s² M. K integrates gradient products, M integrates field products weighted by (n/H)², and D integrates top-edge products divided by H. PEC removes the side and base degrees of freedom. Complex shift-invert Arnoldi uses seven overlapping frequency searches, a coverage radius check and normalized discrete residuals. Neither the radius nor the residual proves spectral completeness or continuum accuracy.

Run with Python, NumPy and SciPy in this directory, using one BLAS thread.

    python experiment.py
    python refine.py
    python power_check.py
    python -m unittest test_optics.py

metrics.csv and resonances.csv contain the complete sweep with 3 × 13 and 4 × 17 elements at degree six. refined_metrics.csv and refined_resonances.csv repeat three cases with 4 × 19 elements at degree seven. The max_change_14_hz column compares all 14 selected frequencies to the preceding grid if both have 14. For the separate clock check we multiply every frequency by a common least-squares ratio learned on the first eight only. The main scores always use the locked clock.

## Independent power-law input

power_input.json is a copy of the seed, law, scale and heights of entry zero in laws/power/locked.json. The check reverses the coefficients to mirror the fitted boundary left to right. Both side walls have identical conditions. For exponent p = 0.9999675790030694 the nominal index becomes (H/y)^p, T becomes H^p L/c₀, M uses y^(−2p) and D uses H^(−p). The pointwise load and σ = ε/T stay in place. This outlet is no longer an exact outgoing condition even for a uniform transverse mode in a continued graded guide. It remains a specified local termination.

At H = 6 seed 2019 gives 14 selected poles out of 28. Using its own locked scale 1000.047388, the higher mesh fit and test RMSE are 0.03241 and 0.07626 Hz. The largest test error is 0.15973 Hz. The largest frequency shift under refinement is 0.08382 Hz. Since this change is comparable to the errors themselves, small score differences between models deserve caution. See power_metrics.csv and power_resonances.csv for both grids.

### Physics references

The electric-field reduction above follows the [TMz Maxwell component equations, University of Alabama](https://ir-api.ua.edu/api/core/bitstreams/08db88a4-d123-4d77-b5c1-e55ab3d291ca/content#page=29). See also the [COMSOL magnetic wall definition](https://doc.comsol.com/6.4/doc/com.comsol.help.rf/rf_ug_radio_frequency.07.019.html) and the [University of Houston summary of conduction loss and complex permittivity](https://courses.egr.uh.edu/ECE/ECE3317/SectionJackson/Class%20Notes/Notes%2015%203317%20Plane%20Waves.pdf#page=39). The specific graded profile, scale choices and numerical results are our model.

## Further mesh and height check

Run `python height_check.py` to repeat this follow-up. It uses the same power fit, a local load, and the reference column target_hz in ../laws/reference_old.csv. It writes height_check.csv. No parameters were fitted here. The curved reflecting boundary is an ideal magnetic wall.

| Top height | Mesh, degree | Band of Im z | Accepted | Tones 9–14 RMS | Tones 15–30 RMS |
|---|---|---|---:|---:|---:|
| 6 | 6 × 24, 7 | 5 to 32 | 14 | 0.0758913 | — |
| 6 | 7 × 28, 8 | 5 to 32 | 14 | 0.0758908 | — |
| 9 | 7 × 31, 7 | 5 to 52 | 31 | 0.0959887 | 0.153961 |
| 9 | 8 × 36, 8 | 5 to 52 | 31 | 0.0959882 | 0.154549 |

RMS and movement are in scaled Hz. Moving to the last mesh at each height changed individual estimates by at most 0.000025 Hz at H = 6 and 0.00182 Hz at H = 9. The higher outlet at 9 has 31 selected poles within the wider scan. Only the first 30 were scored. The first 30 individual errors were all below 1 Hz on the display scale. On tones 9–30 the largest absolute miss was 0.311 Hz rounded up and RMS was 0.1410 Hz. The modeled index ratio is now about 10.39. The 2D electromagnetic result is a consistency check in an idealized model that mathematically reduces to the same scalar equation. It is not a hardware demonstration or independent evidence for an optical origin of primes.
