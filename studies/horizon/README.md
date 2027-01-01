# Horizon · A formula-assisted comparison

This is the preceding benchmark for the [direct reflection study](../nulls/README.md). The input is the simulated return of an ideal, open modular chamber. The reference calculation uses Fourier evaluation of the completed zeta function. All heights are dimensionless.

## What worked

The wave solver uses no prime or zero tables. A wider follow-up phase scan, over log frequency 0.4–4.62, recovered 36 lines near log n for primes and higher prime powers through 101. We deliberately chose a geometry with a known arithmetic scattering formula. The readout removes a known smooth phase. In the reconstruction, we exponentiate a sum of waves, keeping product terms through an integer cutoff. We evaluate a Riemann–Siegel sum with the measured, unrounded delays, the standard phase and the leading correction. The integer cutoff ranges from 88 to 96. Only 33 or 34 measured lines enter at any given height. See the [fitted peaks](chamber/circle_fine_wide.csv), [matching counts](tones/band_scores.csv) and [ordered errors](tones/ordered_errors.csv).

In 49,000 ≤ t ≤ 59,000, two independent numerical grids gave 14,416 reference heights, ranks 62,092–76,507. We counted sign changes and matched them one-to-one within 0.01 height units.

| Reconstruction | Sign changes | Matches |
|---|---:|---:|
| 4,000 chamber samples | 14,416 | 14,416 |
| 2,000 chamber samples | 12,304 | 1,074 |
| Remove the line near log 11 and its product contributions | 13,533 | 1,226 |
| Lower 17 lines only | 13,349 | 1,253 |
| Standard formula with exact integer inputs | 14,416 | 14,416 |

Mean absolute error was 0.00013123 for the fine sweep and 0.000001680 for exact inputs. The coarse case includes a likely cutoff jump. The numerical experiment shows how measurement error can accumulate. The Riemann–Siegel formula supplies essential information in this comparison. The [later study](../nulls/README.md) instead searches for near-zero returned amplitude.

## Repeat the calculation

This folder includes the code and compact results. Regenerate the larger raw tables with the commands below in this directory. The commands overwrite generated results and need several GB of RAM. Use the repository's Python requirements. The optional final pair evaluates the earlier 17-line two-step model on ranks 50,001–60,000.

```sh
export OPENBLAS_NUM_THREADS=1
(cd chamber && python -B generate.py && python -B variants.py && python -B readout.py && python -B expand.py && python -B check.py)
(cd tones && python -B crossings.py && python -B check_band.py && python -B controls.py && python -B stress.py && python -B audit.py && python -B spotcheck.py)
(cd tones && python -B predict.py && python -B reference.py && python -B score.py)
```

The two contour grids agreed within 6.36 × 10⁻⁸ in the test band. Counts also agreed with mpmath.nzeros. The six [spot checks](tones/spotchecks.csv) include the largest reconstruction error. The noise stress rows each used a single common random draw scaled to the stated level. This is an exploratory benchmark of established mathematics.

See [Levitin and Strohmaier, §7.3](https://eprints.whiterose.ac.uk/id/eprint/147183/1/LS-journal-v2.pdf) and the [Riemann–Siegel formula](https://mathworld.wolfram.com/Riemann-SiegelFormula.html).
