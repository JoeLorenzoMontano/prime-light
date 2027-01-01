# Growing a prime pair · January 1, 2027

[Interactive lab](../../../expansion.html) · [Proofs and limits](GEOMETRY.md) · [Fixed forecast](https://github.com/JoeLorenzoMontano/prime-light/commit/118d1fe94ef7c7ecfedee204404c273417e7aa49) · [Replication forecast](https://github.com/JoeLorenzoMontano/prime-light/commit/0c26acdf5426214bdd437769649aaf1343708027) · [Lean scope](../lean/README.md)

## What we found

Give each point $(a,b)$ on our grid the number $a^2+3b^2$. Choose two neighboring points giving primes. Stretch the segment by multiplying both endpoints' coordinates by the same whole number. Can *every* point inside give a prime?

* **Five and seven are the only possible scales** for a complete row of primes above 7 when starting from a shortest step. At every other integer scale above one there is a forced divisor among 2, 3 and 7. [Lean proof](../lean/ScaleLimit.lean).
* **One pair works at both scales.** We found two primes that give four prime interiors at 5× and six at 7×. This attains the maximum number of complete scales for a single pair. [Verify all twelve by trial division](verify_joint.py).
* **Another pair works twice in succession.** The central two primes from a 7× expansion give another six when expanded again. In the third round all six are composite. [Verify the fourteen primes and six failures](verify_central.py). Any fixed starting pair eventually fails on this central path. The [proof](GEOMETRY.md) also explains why ordinary remainder tests alone cannot establish a uniform maximum depth for all starting pairs.

The two examples came from targeted searches with $d>100$. They establish existence within this construction. The selected points need not be consecutive in the ordinary list of primes. No historical priority, general prime predictor, Riemann-zero mechanism or measured physical effect has been established.

## Forward test

We [previously shrank lines](../occupancy/SCALE.md) that were already known to contain primes. Here we start from the smaller pairs. The [plan](PLAN.md), [model](model.py) and [forecast](forecast.json) were committed before counting. These are time-ordered Git records without external preregistration.

The 98 gap choices and parameter interval in the plan contain 1,959,999,975 possible starts, of which **16,754,176** gave two primes. The model predicted 16,751,926 such pairs. Each pair is used once at each scale. Each row counts a prefix of prime positions starting from the left. Blank entries exceed the number of positions available.

| At least this many prime interiors | 5× forecast | 5× actual | 7× forecast | 7× actual |
|---:|---:|---:|---:|---:|
| 1 | 1,255,056 | 1,256,211 | 1,861,965 | 1,865,555 |
| 2 | 81,722 | 81,761 | 207,890 | 208,154 |
| 3 | 3,869 | 3,902 | 21,030 | 20,990 |
| 4 | 100.97 | 125 | 2,012 | 2,064 |
| 5 | | | 189.77 | 188 |
| 6 | | | 16.79 | 16 |

No pair succeeded at both scales in this sample. All four forbidden gap classes for sevenfold expansion gave zero complete lines. [Individual successes](examples.csv) · [Counts by d](counts.csv) · [Totals including remainder classes](summary.json).

**Replication.** The fivefold count was 23.8% above prediction, so we recorded a [new forecast](REPLICATION.md) before extending t from 100 million to one billion with the same d range. The independent program reproduced the 125 original pairs exactly, then returned [557 complete rows](replication.txt) versus 583.24 expected, 4.5% below prediction. The earlier excess did not persist. This replication concerned fivefold expansion only.

## What explains success?

Treating the interior positions as independently prime with probabilities $3/\log R_i$ would forecast about 695 complete rows at 5× and 4 at 7×. Those positions share arithmetic constraints. For instance, the fivefold case needs d and t both divisible by 7. The sevenfold interior is always safe from 7.

For a closer comparison we retained starting pairs with at least one composite number. We screened both groups at the stated cutoff, on the two original and all interior numbers. Within each d, multiply the comparison group's success fraction by the number of surviving prime pairs. Sum these values to get the reference count. All d with surviving prime pairs had comparison data. As the screen tightens, all 125 and 16 successes remain.

| Cutoff | 5× pairs remaining | 5× reference | 7× pairs remaining | 7× reference |
|---:|---:|---:|---:|---:|
| 3 | 16,754,176 | 682.90 | 16,754,176 | 27.13 |
| 13 | 268,456 | 119.18 | 2,875,380 | 20.63 |
| 31 | 114,439 | 109.32 | 713,835 | 17.95 |
| 97 | 39,516 | 106.75 | 147,022 | 16.82 |
| 997 | 8,456 | 106.09 | 14,314 | 16.89 |
| 9,973 | 2,735 | 109.10 | 2,504 | 16.20 |

Ordinary small divisors account for much of the difference. The comparison matches the gap, not the exact starting size. The screens are nested, the sample contains few complete rows and the estimates are descriptive. We see no reliable evidence here that the original prime labels add a useful general prediction after accounting for these constraints.

## Calculation and verification

We used the [Bateman–Horn heuristic](https://arxiv.org/pdf/1807.08899#page=10) with [Li's logarithmic weighting](https://arxiv.org/pdf/1906.03370#page=2) and the [earlier normalized product](../occupancy/MATH.md). For a prefix of length k include the two parent quadratics and k interior quadratics. For each prime $\ell\ge5$, count the union of residues of t making any of their numerators zero. If $\ell=m$, no interior is zero there. Otherwise divide each numerator by $m^2$ modulo $\ell$ and apply the earlier square rule. Integrate over the fixed range in t with density $1/3$ for odd d and $1/6$ for even d, using 128 quadrature points and the corrected prime product through one million. These estimates are conjectural.

[scan.cpp](scan.cpp) sieves the parent forms through the square root of the largest parent. Interior primality checks use the first twelve prime bases of Miller–Rabin within the [Sorenson–Webster range, Theorem 1.1](https://arxiv.org/pdf/1509.00864#page=2). [verify.py](verify.py) checks complete examples with SymPy, compares every column in a separate small sample with direct evaluation and verifies the model's local factors through 47. The CSV columns `prefix0..6` count prime parents with each prefix, padded with zeros for unavailable lengths. The `pairs`, `other` and `other_hits` columns give screened prime pairs, screened comparison pairs and their full successes for each cutoff.

Run from this folder using Python 3.12, NumPy 2.3.5, SymPy 1.14.0, Node, g++ with OpenMP and Lean 4.19.0 with Std. The four geometry checks below need only standard Python. Leave assertions enabled.

```sh
python -B verify_joint.py
python -B verify_central.py
python -B verify_branches.py
python -B verify_tree.py
python -B verify.py
python -B repeat_check.py --run
python -B export.py --check
node check.js
lean -DwarningAsError=true ../lean/ScaleLimit.lean
lean -DwarningAsError=true ../lean/Expansion.lean
lean -DwarningAsError=true ../lean/Joint.lean
OMP_NUM_THREADS=7 python -B verify.py --full
```

The final command reruns the full scan, which took about four minutes on the test host. The two optional searches below only look for examples in selected favorable classes. Their stopping point depends on worker order. Check any new result independently.

```sh
g++ -O3 -std=c++17 -fopenmp joint.cpp -o /tmp/prime-light-joint
OMP_NUM_THREADS=3 /tmp/prime-light-joint
g++ -O3 -std=c++17 -fopenmp centralwheel.cpp -o /tmp/prime-light-center
OMP_NUM_THREADS=5 /tmp/prime-light-center 4
```
