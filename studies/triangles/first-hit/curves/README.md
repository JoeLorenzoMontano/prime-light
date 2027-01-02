# Retrospective finite-radius checks

**Exploratory comparison on the [3,072 archived searches](../third/README.md).** At the largest departure from the finite forecast there were 2,587 successful searches against 2,631.58 expected. The gap of 1.45 percentage points lay inside the simulated simultaneous 95% band. The curve comparison conditions on the scale and search limit. We also repeat it with each total hit count fixed. These use the original, unpermuted hit coordinates.

Run the [replay](replay.sh) from this directory with Bash, Python 3.12, NumPy, SymPy, SciPy, and GNU C++17 with OpenMP. It uses temporary storage and compares against the archived [main output](fine.txt), [coarser integration](coarse.txt) and [continuous checks](continuous.txt). Exact floating-point output may depend on compiler, processor and library versions.

~~~bash
bash replay.sh
~~~

## Model and scans

Write $\Lambda_h(r)$ for the integrated forecast from [the finite model](../model.md), $R_h$ for the search limit, $x_h$ for the recorded number of genuine hits and $T_h$ for the least hit radius or infinity. The 1,024 searches through 215,519 and 2,048 through 252,000 gave 6,821 hits against about 6,941 expected. At least one hit occurred in 2,741 searches against about 2,747 expected.

For a common fraction $f\in[0,1]$, count searches with $T_h\le\lfloor fR_h\rfloor$. Compare to $\sum_h F_h(\lfloor fR_h\rfloor)$ under two reference laws.

* Independent Poisson processes give $F_h(r)=1-\exp(-\Lambda_h(r))$.
* With observed counts fixed, $F_h(r)=1-(1-\Lambda_h(r)/\Lambda_h(R_h))^{x_h}$ for $x_h>0$ and zero otherwise. This isolates the radial placement of genuine hits. The reference draws positions from the integrated intensity, which addresses a separate question from shuffling ranks among known survivors.

The maximum absolute residual over the entire curve occurs just before or at an observed jump, or at the endpoint, since the expectation is nondecreasing. [The scan](raw.cpp) computes both expectations using exact integer cuts in both bands. To approximate the integrated model it uses 1,024 equally spaced midpoint cells in $s=(r/R_h)^2$ and 64 Gauss–Legendre nodes per edge. For $g$ the product of reciprocal logs and $K=C_{10}D_h$, inversion symmetry gives

$$
 \frac{d\Lambda_h}{ds}=\frac{KR_h^2}2\int_{-1}^1
 \left(g(r,ry)+g(ry,r)\right)\,dy.
$$

The program accumulates the intensity at bin edges and interpolates $F_h$ linearly in $s$ between edges. Halving both resolution parameters changes either peak by less than 0.002 search. There is no rigorous numerical error bound.

Simulations repeat the entire scan using independent first hits from the same interpolated distribution, rounding upward to integer radii and retaining nonhits. For each reference there are 19,999 replicates with separate seeds. We include equality at the observed maximum, with a numerical tolerance of $10^{-9}$ in the counts, add one to the number of exceedances and divide by 20,000. Both observed shortfalls peak immediately before $f=231259/252000$, at integer cuts 197,780 and 231,258 respectively.

| Comparison | Observed | Expected | Signed difference / 3072 | Simultaneous 95% half-width | Monte Carlo p |
|---|---:|---:|---:|---:|---:|
| Unconditional | 2587 | 2631.577 | -1.4511 pp | 2.4249 pp | 0.5284 |
| Counts fixed | 2587 | 2620.530 | -1.0915 pp | 2.2000 pp | 0.7728 |

## Continuous clock cross-check

For $u_h(r)=1-\exp(-\Lambda_h(r))$, the expected number with observed $u_h(T_h)\le t$ is $\sum_h\min(t,u_h(R_h))$. This keeps every censored search in the denominator. [The continuous check](ks.py) compares the largest absolute discrepancy over all times to 49,999 simulated datasets of independent uniforms with the same censoring times. At 64 by 64 quadrature the pooled peak is -35.395 searches (-1.1522 percentage points), p=0.80290. The separate band p-values are 0.94050 and 0.48032. A separate conditional continuous KS check of $F_h(T_h)$ for $x_h>0$ gives p=0.81434. Applying a pooled continuous KS check to all $\Lambda_h(\text{hit})/\Lambda_h(R_h)$ gives p=0.58071. These last tests ignore lattice discretization. The common-fraction scan above accounts for integer radii.

All p-values describe model simulations or reference distributions. The simultaneous calibration applies within each curve, with no adjustment for the collection of exploratory diagnostics. Agreement can coexist with persistent small departures or deficiencies in other aspects of the model. These results give no asymptotic proof.
