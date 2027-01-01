# Independent height reference for scoring

[reference.csv](reference.csv) contains 6,147 numerical critical-line zero heights between 10 and 6,500, rounded to twelve decimal places. The [generator](reference.py) takes only the height interval and numerical parameters as inputs. It uses no simulated wave, candidate list or downloaded table.

The calculation samples the real Hardy Z function every 0.025 height units. Zeta is computed on the critical line by an [Euler–Maclaurin expansion](https://dlmf.nist.gov/25.2#iii) with a cutoff of 2,304 and 24 corrections. Within each sign-change bracket the code refines a degree-11 local interpolant. A fresh direct sum to a cutoff of 2,576 gives a final Newton correction. The largest correction in the production run was below 1.3 × 10⁻¹⁴.

| Upper height | Sign changes | mpmath count from 10 |
|---:|---:|---:|
| 10 | 0 | 0 |
| 1,420 | 1,000 | 1,000 |
| 3,000 | 2,469 | 2,469 |
| 4,500 | 3,993 | 3,993 |
| 6,000 | 5,598 | 5,598 |
| 6,500 | 6,147 | 6,147 |

The count check uses [mpmath.nzeros](https://mpmath.org/doc/current/functions/zeta.html#mpmath.nzeros), which counts zeros in the strip. A separate 30-digit [Hardy Z](https://mpmath.org/doc/current/functions/zeta.html#mpmath.siegelz) calculation checks every 256th index starting with the first, the neighbors of the six cutoffs, and both members of the closest observed pair. All 36 sampled heights in the saved CSV agreed to within 1.1 × 10⁻¹². The smallest spacing is about 0.043254 near height 5,229.2.

A sign scan alone can miss multiple zeros or pairs in a single interval. These numerical consistency checks give a scoring benchmark. They do not certify completeness or constrain zeros outside this band.

From this directory, run `python -B reference.py --check` to audit the saved table. Use `--compare` to regenerate the numerical heights in memory and compare them with the file at absolute tolerance 2 × 10⁻¹⁰. Running without an option regenerates the CSV. The production run used NumPy, SciPy and mpmath from the [repository environment](../../../requirements.txt) on Linux. The precision of NumPy long double depends on the platform.
