# A benchmark for the first three stretches

The [corrected first radii](corrected.csv) give one start for each scale through 50,000. A different question asks how many starts there are within a specified distance. One cannot answer it by counting only the closest ones.

## Design

For each prime h congruent to 1 modulo 6 with 7 < h ≤ 50,000 we take the positive representation h = c² + 3d². A start means a pair of integers a > 0 and b of either sign. Its coordinate radius is R = max(a, |b|). The ten readings are (ma − 3rd)² + 3(mb + rc)² for m = 1 with offsets ±1, then m = 5, 25 with offsets ±1, ±3. For fourteen readings add m = 125 with offsets ±1, ±3. Every reading must be a prime larger than seven, distinct within the row and different from h.

The main comparisons below include all starts in a square with its central box removed. We omit R ≤ 3,360 deliberately. This ensures no sieving prime can equal a reading, and keeps a consistent benchmark separate from the initial small search. We excluded h = 7 here because its midpoint congruences are different. It remains in the finite ten-prime theorem. One scale may contribute several starts.

The initial [research note](protocol.txt) specified the two-stretch comparison limits. Its archived first-hit numbers were affected by a [false rejection](FILTER.md). The corrected two-stretch comparison is retrospective. We calculated and recorded a [separate third-stretch forecast](forecast.md) before running the new three-stretch experiment on the upper range. The two-stretch data were known. This was a local record with no independent time stamp or public registration.

## Numerical results

| Scales | Readings | Radius | Predicted starts | Observed | Predicted scales | Covered |
|---|---:|---:|---:|---:|---:|---:|
| 13 to 10,000 | 10 | 107,520 | 849.11 | 830 | 457.84 | 452 |
| 13 to 10,000 | 10 | 215,040 | 2,039.60 | 2,059 | 588.17 | 585 |
| 13 to 10,000 | 14 | 331,968 | 2.18 | 2 | 2.18 | 2 |
| 13 to 10,000 | 14 | 663,936 | 4.60 | 5 | 4.59 | 5 |
| 10,001 to 50,000 | 10 | 107,520 | 2,676.75 | 2,648 | 1,453.83 | 1,462 |
| 10,001 to 50,000 | 10 | 215,040 | 6,429.69 | 6,341 | 1,873.67 | 1,882 |
| 10,001 to 50,000 | 14 | 331,968 | 6.85 | 7 | 6.84 | 7 |
| 10,001 to 50,000 | 14 | 663,936 | 14.45 | 16 | 14.40 | 16 |

Each pair of radii for a given depth and scale range defines nested boxes. The larger radius includes all the results from the smaller one. The expected count is a heuristic integral. To estimate the number of scales with any solutions we also posit a Poisson model at each scale. None of the comparisons establishes independence of the primes or the distribution of the first radius. The separate first-hit comparison in compare.py includes the inner box and holds its observed successes fixed.

Twenty-one starts, all at different scales, passed three stretches in the full comparison across both ranges. [Third.lean](../../lean/Third.lean) checked all 21 positive examples using native evaluation. The count of other possible starts depends on the exhaustive scan. Nine had no additional primes at the next stretch, nine had one and three had two. None had all four. This last check is limited to those 21 starts. Previously known examples outside this search are unaffected.

## Model

Use the constant in [the mathematical note, Section 4](../TYPICAL.md) with the ten or fourteen positions. For k readings we use

$$
C_h=\left(\frac{3\sqrt 3}{\pi}\right)^k
\prod_{p\le 500000} t_p^k v_p \;\frac{h-1}{h-\nu_h}.
$$

Here the product is over rational primes. At 2 take (t,v) = (4/3,1/2) and at 3 take (3/2,2/3). At every other prime p, write ν for the number of distinct fractions r/m modulo p over invertible denominators. For p congruent to 1 modulo 3 take t = (1−1/p)⁻² and v = (1−ν/p)². For p congruent to 2 modulo 3 take t = (1−1/p²)⁻¹ and v = 1−ν/p². At p = h one field component of the step vanishes. The last factor replaces the unit-step survival probability by (h−1)(h−ν)/h². The cutoff exceeds all h under study. This truncation is numerical, with no certified error assigned here.

For each h, integrate the following intensity over the indicated continuous region in (a,b).

$$
\lambda_h(R)=C_h\int_{a>0,\ 3360<\max(a,|b|)\le R}
\prod_{(m,r)}\frac{1}{\log((ma-3rd)^2+3(mb+rc)^2)}\,da\,db.
$$

The implementation uses four sectors of the half-square and Gauss–Legendre quadrature in log radius and fractional position along each edge. Summing λ over scales gives the estimate for starts. Summing 1 − exp(−λ) estimates the number of covered scales. There is no empirical scale factor. The integrand smooths the integer grid. No claim of a uniform finite error follows from the asymptotic argument.

## Proposed independent test

Freeze the same 14-reading rule and 3,360 < R ≤ 663,936 on the 8,440 eligible prime scales in 50,000 < h ≤ 250,000. [future.csv](future.csv) contains projections only. The model predicts 62.68 valid starts on 62.45 scales. The same region gives only 0.023 expected starts for 18 readings. For this budget, the 14-reading experiment gives a much better check of the model. Compare counts first, then coverage and clustering. Do not revise the rule after seeing the data. If the outcome differs substantially, check small-prime exclusions, arithmetic ranges and exhaustive enumeration before fitting any adjustment.

The current C++ counters explicitly stop at 50,000. For the future study extend the input range, check the limits and the initial cutoff again, then keep the new outputs separate. For the proposed upper scale the norm square root is at least 3,360 − 3√(3 × 250,000) > 760 outside the inner box. This still exceeds the square root of every sieving prime. Extend the verifier's input limits too. The prospective run has not been carried out.

## Files and commands

- [all10.txt](all10.txt) and [third.txt](third.txt) list every reported hit outside the small box as h, a, b, c, d. [expected.csv](expected.csv) gives integrated means by scale. [corrected.csv](corrected.csv) records original and corrected starts with all ten revised values.
- [archived.txt](archived.txt) and [fresh.txt](fresh.txt) preserve the old data. The two corrected tables are under revised/. Do not use the original C++ files for inference. Their names contain .original. and they are retained only to reproduce the error.
- From this folder, use `bash replay.sh check` for positive checks, cross-formula comparisons, regression tests and count summaries. Use Python 3.10 or later with NumPy and SymPy, Bash and g++ with OpenMP and 128-bit integer support.
- `bash replay.sh search` rebuilds the first-hit tables and compares them byte for byte. `bash replay.sh archive` replays the old code. `bash replay.sh boxes` independently tests for any starts closer than the reported starts. `bash replay.sh counts` reruns the two full shell scans. The last three can take several minutes each. Set OMP_NUM_THREADS to change parallelism.
- `bash replay.sh model` regenerates the two projection files. The check command rebuilds corrected.csv. Work in a fresh copy to keep the original snapshot unchanged.
- For the Lean checks run `sh check_recovery.sh` from the sibling lean folder under studies/triangles with Lean 4.19.0 on Linux. The finite examples use native evaluation. The code does not formally certify the absence of other starts, the forecast or the full asymptotic theorem.
