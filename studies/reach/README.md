# When hundreds of rounded totals fail, can the prime pattern still be right?

**Yes, in this simulation.** Among 4,800 eligible positions from 60,001 to 78,000, the 15-weight fit recovered 1,605 primes and 3,195 composites on both grids. Rounding the same readings individually gave **450 wrong totals out of 4,576**. No binary pattern satisfied all the rounded equations in any of the 16 residue classes. The successful decoder minimized the total squared error against the original, unrounded measurements.

The next question was how close this solution came to changing. An [integer check](robustness.py) establishes a sharp limit for the archived 15-weight measurements. **Every reading can change independently by any amount strictly below 0.09261777 and the unique minimum stays the same.** At that exact size a single change is enough to permit a tie. This limit is specific to these records.

## Test

The [internal plan](plan.md) was fixed before grading this range. It extends the [earlier group study](../groups/README.md), keeping the same 24,843 simulated positive heights across 16 channels through height 1,420. The spectrum encodes prime information. The target labels were withheld from the decoder. The two grids sample the same model.

We set aside 13,200 multiples of 2, 3 or 5. Each remaining residue class modulo 60 has 300 eligible positions. The 15 weights are the convolution of the previous 13 with three adjacent ones.

$$
1,5,15,33,58,85,106,114,106,85,58,33,15,5,1
$$

Each class supplies 286 complete groups of 15 consecutive slots spaced by 60. No outside measurements enter the path fit. The angular ceiling is $\min(1.4,85200/n)$ and the taper width is 0.15. We used the same spectral power corrections as before. The direct version evaluates a trigonometric polynomial at the center. The shifted version sums separately centered one-position readings with the same weights. They differ because the phase depends on the logarithm of the number. The effective width in radians decreases as the target grows.

| Readout | Bad rounded totals | First bad center | Wrong prime labels |
|---|---:|---:|---:|
| Individual, threshold 0.5 | 1,041 / 4,800 | 60,013 | 1,041 |
| 13 direct | 56 / 4,608 | 74,081 | 2 |
| 13 shifted | 52 / 4,608 | 74,081 | 1 |
| 15 direct | 450 / 4,576 | 68,807 | 0 |
| 15 shifted | 415 / 4,576 | 70,759 | 0 |

For the individual control, a bad total means an absolute deviation of at least half a unit from the true bit. The direct 13-weight misses were 77,951 and 77,983. The shifted version missed 77,983. The comparison illustrates a difference between accurately rounding each measurement and correctly identifying the whole pattern. A filter that fares worse on one measure can fare better on the other.

[Results](results.csv) · [By block](blocks.csv) · [15-weight direct records](records.csv)

## Exact stability check

This part was developed **after** grading, to audit the successful direct 15-weight fit. The [records](records.csv) store the 300 predicted bits for each class, together with 286 direct totals quantized to eight decimals, as integers in units of $10^{-8}$. The first bit for class $a$ describes $60000+a$, and the first measurement covers its first 15 slots.

Let $A$ be the sliding weighted sum, $b$ the chosen binary string, $x$ a different candidate, $d=A(x-b)$, $t=Ab$ and $y$ the stored measurements after dividing by the scale. For any common perturbation vector $u$ bounded by $|u_i|\le e$, the worst possible cost difference for that competitor is

$$
\min_u\left(\|Ax-y-u\|_2^2-\|Ab-y-u\|_2^2\right)
=\sum_i \left[d_i^2+2d_i(t_i-y_i)-2e|d_i|\right].
$$

Each coordinate is minimized by choosing the sign of $u_i$ to match $d_i$. The right side is a sum of local terms. A dynamic program stores the cheapest competing prefix per 14-bit suffix. All prefixes except the chosen one start at zero cost. At each extension, allow the chosen prefix to diverge for the first time by taking the opposite next bit. All previously diverged paths can extend with either bit. This covers every distinct alternative, including paths that later rejoin the chosen suffix.

We multiply the expression by $10^8$ and use signed 64-bit integers. Each of at most 300 terms has absolute value bounded by $720(720+2(720+800)+4)10^8$. Their sum is below $10^{17}$, safely below both the sentinel $2^{60}$ and the signed limit even after adding the sentinel. The auditor also compares the recurrence with exhaustive small examples.

Every competing path has strictly positive excess at $e=0$ and nonnegative excess at $e=0.09261777$. Linearity in $e$ for each path gives strict positivity throughout the open range. In class 59 the first measurement, centered on 60,479, equals 213.40738223. Flipping only 60,059 from composite to prime changes the integer prediction from 213 to 214 and leaves every other total unchanged. Raising the first reading to 213.5 makes the two paths tie. Any larger increase favors the flipped path over the original.

This is an exact certificate for the **stored totals**. It allows arbitrary measurement changes inside the stated bound. It gives no corresponding tolerance on zero heights or hardware noise without first controlling their effect on the totals. The example says nothing about other ranges, the distribution of the primes, or the difficulty of generating the required spectrum.

## Reproduce

Use the repository Python dependencies and run from this directory.

```sh
python -B robustness.py
python -B run.py out --workers 3
```

The first command checks the plan digest, verifies all saved bits independently by trial division, audits the exact stability threshold on both grids and checks the block summaries. The optional `--quick` flag omits the large competing-path computations. The second command regenerates all measurements and decisions before loading the sieve to score them. Compare `out/results.csv`, `out/blocks.csv` and `out/records.csv` with the archived files. Last digits can vary across numerical platforms.
