# How far to the first prime pattern?

Each point of a two-dimensional grid produces a list of numbers. Enlarge the box until all numbers at one point are distinct primes. Across many prime scales, how far do we usually have to look?

**The prediction remains open.** The finite existence theorem below passed Lean. The proposed distribution and the analytic draft have no such proof. This is AI-assisted exploratory research, with no claim of novelty or independent peer review.

## What Lean checked

For every prime $h\equiv1\pmod 6$ through 250,000, at least one point within radius 520,184 produces ten primes. The [10,996 witnesses](../data/full_range.csv) can be checked without trusting the search that found them.

| Range | Eligible primes | Upper bound | Lean theorem | Recorded run |
|---|---:|---:|---|---|
| Through 50,000 | 2,556 | 390,866 | [corrected_bound](../lean/RevisedTen.lean) | [Output](../lean/records/prior_lean.txt) |
| Above 50,000 through 250,000 | 8,440 | 520,184 | [extended_bound](../lean/Extension.lean) | [Output](../lean/records/extension.txt) |

The two checks use Lean 4.19.0 with native evaluation. The CSV records the search's first radius. Lean verifies existence inside a box, leaving the exclusion of smaller boxes to the search. The [earlier screening error](../bridge/fives/FILTER.md) missed valid starts. Its correction reduced 1,235 radii through 50,000. [Reproduce the checks](#replay).

## Definition and conjecture

Write $h=c^2+3d^2$ with positive integers $c,d$. At integer coordinates $a>0,b$ measure radius by $\max(a,|b|)$. Compute

$$
(ma-3rd)^2+3(mb+rc)^2.
$$

Start with $(m,r)=(1,\pm1)$. For each level $i=1,\ldots,q$ add the four positions $(5^i,\pm1),(5^i,\pm3)$. A hit requires $k=4q+2$ distinct primes greater than seven, all different from $h$. Let $R_*$ denote the smallest radius of a hit, allowing infinity.

For a uniform eligible prime scale in $(S^2,4S^2]$ as $S$ grows, the conjecture for each fixed depth is

$$
\Pr\{R_*>t(\log h)^{k/2}\}\longrightarrow \exp(-2C_k t^2),\qquad t\ge0.
$$

The [precise statement](notes/result.md) defines the local factor $C_k$. Natural logarithms are used. The exponent $k/2$ comes from balancing about $2R^2$ opportunities against a conjectural density $C_k/(\log h)^k$. A Poisson approximation needs separate justification because some positions overlap. See [the overlap study](notes/orbits.md) and [a conditional moment argument](prior/RADIUS.md).

## First sample of 3,008 scales

For ten primes each forecast picks its own radius targeting 50% coverage in each band. All cutoffs are rounded down. [Design](sample/design.md) · [Forecasts](sample/predictions.csv) · [Observed medians](sample/results.csv) · [First hits](sample/first.txt) · [Verification scope](sample/verification/README.md).

| Forecast | j = 10 | j = 16 | j = 22 | j = 28 | Total hits | Coverage |
|---|---:|---:|---:|---:|---:|---:|
| Leading power of log | 33 | 191 | 206 | 106 | 536 | 17.82% |
| Logarithms at central sizes | 58 | 344 | 320 | 159 | 881 | 29.29% |
| Integrated over the actual box | 514 | 512 | 320 | 159 | 1,505 | 50.03% |
| Scales | 1,024 | 1,024 | 640 | 320 | 3,008 | |

Here $S=2^j$. The [adjustment](model.md) accounts for how the sizes of the tested numbers change across the search area. At the same integer cutoffs, doubling the quadrature resolution changes the expected total from 1,503.99 to 1,507.56. The close agreement across all four bands is more informative than a one-hit difference from half. The pure limiting formula substantially underpredicts the distances at these sizes. None of the median comparisons establishes the limiting curve.

## Replication

The [second test plan](validation/PLAN.md) specifies 2,304 different prime scales and [forecasts](validation/predictions.csv) up to double the integrated median. It also tests the number of successful starts and pairs at a scale.

## Mathematical drafts

1. [Large-box argument](notes/result.md) and [local uniformity](notes/uniform.md). The proposed bound for almost all eligible scales is $h^{3/8+\epsilon}$ for every fixed positive $\epsilon$. Even if valid, this still greatly exceeds the conjectured radius. The new two-dimensional uniformity step especially needs scrutiny.
2. [Dilations](notes/coeff.md), [higher degrees](notes/peel.md), [high frequencies](notes/high.md), [Möbius](notes/mobius.md), [zero density](notes/density.md) and [low frequencies](notes/twists.md) supply Parts III–VIII.
3. [Almost primes](notes/switch.md) works at the desired order of radius with a weaker test. All ten readings may be composite. [Growing depth](notes/depth.md) bounds certain chains of overlapping tests.

Background documents in [prior](prior/) retain their original notation and section numbering. For context, compare [Kowalski on conditional Poisson statistics](https://arxiv.org/abs/0805.4682) and [Kai on linear patterns in number fields](https://arxiv.org/abs/2306.16983). Neither is being cited as a proof of this first-hit conjecture. There is no claimed implication for the Riemann hypothesis.

## Replay

From this directory on Linux use Python 3.12 with NumPy and SymPy, Bash and a C++17 compiler with OpenMP. Keep Python assertions enabled. Lean and leanc 4.19.0 are needed only for the final command.

~~~bash
python3 -B finite/check.py
python3 -B finite/verify14.py
python3 -B checks/check_patterns.py
python3 -B checks/check_switch.py
python3 -B checks/check_orbits.py
(cd sample && sha256sum -c fixed.sha256 && python3 -B analyze.py)
(cd sample/verification && sha256sum -c inputs.sha256 && bash run.sh && bash middle.sh)
(cd validation && sha256sum -c frozen.sha256)
JOBS=4 bash ../lean/check_extension.sh
~~~

The archived logs include the [early](../lean/records/early.txt) and [late](../lean/records/late.txt) witness batches. The fourteen-prime runs check [73 outer examples](../lean/records/lean14.txt) and [one central example](../lean/records/central.txt) separately. The finite ten-prime checker tests every input against the merged table. A further independent check of the extension uses trial division and the recurrence for the two central labels.

~~~bash
g++ -O3 -std=c++17 -fopenmp finite/trial.cpp -o /tmp/prime-light-trial
cat ../data/[EL][0-5].txt | OMP_NUM_THREADS=4 /tmp/prime-light-trial
~~~

The [sample replay notes](sample/README.md) describe exact columns and rebuilding the earlier search. The analytic claims would require independent mathematical review even if every computation here were repeated.
