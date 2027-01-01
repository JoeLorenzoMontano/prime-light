# Six in a line · January 1, 2027

[Interactive page](../../../occupancy.html) · [Mathematics](MATH.md) · [Two scales](SCALE.md) · [Frozen model and forecast](https://github.com/JoeLorenzoMontano/prime-light/commit/60990a8cbba6c61fd867ee95e8003929327f2f50) · [Counts by gap](by_gap.csv) · [Summary](summary.json)

## Six consecutive ordinary primes with one wave reading

The [previous study](../angles/README.md) showed why repeating the shortest step on the triangular grid increases each prime gap by 24. It left open whether an uninterrupted line could actually reach the six-point limit. In a **separate targeted search beyond the forecast range**, we found an example that simultaneously reaches the maximum straight length and the minimum six-point span.

$$
A=1035591569467,\qquad p_j=A^2+12j^2,\quad 1\le j\le6.
$$

| $j$ | Prime | Gap from previous | Remainder modulo 42 |
|---:|---:|---:|---:|
| 1 | 1072449898751124286664101 | — | 19 |
| 2 | 1072449898751124286664137 | 36 | 13 |
| 3 | 1072449898751124286664197 | 60 | 31 |
| 4 | 1072449898751124286664281 | 84 | 31 |
| 5 | 1072449898751124286664389 | 108 | 13 |
| 6 | 1072449898751124286664521 | 132 | 19 |

The [standalone certificate](verify_six.py) proves all six prime by Lucas order tests with recursively checked prime factors. Among the other 415 integers, 210 are even and 205 fail Fermat's congruence at base 2. **There are no intervening primes of any kind.** Run `python -B verify_six.py` with standard Python to check this result without repeating the search.

The associated points are $(A,2j\sqrt3)$. They have one shared [signed four-wave count](../trace/README.md) of $2A=2071183138934$. The reading alone cannot distinguish these six consecutive primes. It follows from the arithmetic identity. No physical wave or Riemann zero measurements were made.

* The [bound](MATH.md) concerns increasing prime norms above 7 on this grid. Seven straight positions with identical shortest steps always include a multiple of 7. Six force the displayed mirror pattern modulo 42 and a first gap of at least 36. The minimum span is 420. This is a restriction on the grid configuration, with no such claim for unrestricted primes.
* A second example with $|A|=2424536933$ has the same gaps. Its six primes are consecutive only after restricting to primes congruent to 1 modulo 6. Four ordinary primes intervene at offsets 10, 82, 148 and 328 from the first. [witness.py](witness.py) checks both intervals and the small cases for a possible bend.
* The [Lean files](../lean/README.md) check the modular and geometric arithmetic. Separate code certifies primality and adjacency. Neither priority nor the earliest example is established.

## What the model predicted

Take two prime points one shortest step apart. Repeat the step. How often is the third position prime, and how often is it the **next** prime of this family? We study primes congruent to 1 modulo 6 and initial gaps at most 600. For gap $6g$ the tested line has $4P_j=s^2+3(g-2+4j)^2$ starting at $j=0$. There are 99 gap choices because $g=2$ gives a square.

We wrote a [plan](PLAN.md) for two initial windows, then committed the [predictions](REPLICATION.md) and [code](model.py) before counting the third. The model uses the Bateman–Horn conjecture and finite-range logarithmic weights without fitted parameters. The ledger is a time-ordered Git record. It has no independent preregistration or peer review.

**Largest window** $10^{12}<P_0\le10^{14}$. Each start counts once per length reached. Intervening primes are allowed in the forecasts. The last column imposes an additional condition that every successive point be the next prime congruent to 1 modulo 6.

| At least this many prime positions | Forecast | Observed | Consecutive in family |
|---:|---:|---:|---:|
| 2 | 4,748,200 | 4,746,884 | 470,964 |
| 3 | 416,993 | 416,201 | 15,848 |
| 4 | 31,154 | 31,021 | 483 |
| 5 | 1,784 | 1,696 | 12 |
| 6 | 54 | 59 | 0 |

The forecast for triples was 0.19% high. The six-point count was small and starts can overlap. No independence assumption or confidence claim is implied. Across all three ranges we found [74 six-point lines](sixes.csv), all interrupted. This motivated the later existence search above.

Among the 470,964 consecutive first pairs, 42,381 gave a prime third value (9.00%). Only 15,848 gave the next prime of the family (3.37%). The earlier data through 1.2 billion reproduced 223 and 65 respectively out of 1,533 starts.

## What explains the signal?

Under a finite sieve with uniform residue classes including 7, the ratio of third-position survival after a first gap of 18 versus 36 is exactly 3 for the grid and 1.25 for the ordinary linear comparison. These ratios concern residue classes. Actual prime rates can fluctuate.

| Starting prime, lower endpoint excluded | Prime third after 18 | Prime third after 36 | Rate ratio |
|---|---:|---:|---:|
| 1.2 billion to 100 billion | 422 / 2,448 | 75 / 1,512 | 3.475 |
| 100 billion to 1 trillion | 666 / 4,542 | 151 / 2,907 | 2.823 |
| 1 trillion to 100 trillion | 5,955 / 45,519 | 1,280 / 28,195 | 2.882 |

In the largest window, removing candidates divisible by 7 changes the comparison from 13.08% versus 4.54% to 13.08% versus 13.70%. This is the main reason those two gaps behave differently. Across all gaps the grid model's mean log score gain over the linear model was 0.01058407 bits per starting pair. After screening both models through 31 it fell to 0.00001746, a reduction of 99.84%. Through 97 the gain was 0.00001378. These data give little evidence for a useful additional forecasting advantage beyond ordinary divisibility.

The conditional model given the observed pairs estimated 416,829 prime third points. The absolute forecast of 416,993 was made without knowing the pair count. [MATH.md](MATH.md) gives both calculations, the comparison models, and the distinction between a finite proof and a conjectural frequency estimate.

## Follow-up · Shrinking the grid

Every six-point straight run extends to a segment whose endpoint coordinates are multiples of seven. Dividing those coordinates by seven gives two ordinary neighboring grid points. In [one of the 74 lines](SCALE.md), **both smaller norms and all six enlarged interior norms are prime**. Four possible gap classes are excluded by 13. This exploratory analysis uses data selected for six prime positions. It gives no unconditional success rate for growing a prime pair into a six.

## Reproduce

Run in this directory. The quick certificate and scale checks use only the Python standard library. The remaining checks were tested with Python 3.12, NumPy 2.3.5, SymPy 1.14.0, g++ with OpenMP, Node.js and Lean 4.19.0 with Std. Leave Python assertions enabled.

```sh
python -B verify_six.py
python -B scale.py
python -B witness.py
python -B model.py
python -B verify.py
python -B export.py --check
node check.js
lean -DwarningAsError=true ../lean/Occupancy.lean
lean -DwarningAsError=true ../lean/Witness.lean
lean -DwarningAsError=true ../lean/Scale.lean
OMP_NUM_THREADS=6 python -B verify.py --full
```

The default study verifier tests the residues, model, all 74 sixes and earlier counts. The full run compiles [the enumerator](enumerate.cpp), regenerates the three windows in temporary storage, compares all archived tables and independently samples inclusion and ordering with SymPy. Allow several GB of RAM. The CSV comparison includes rounded floating-point outputs that may differ across numerical libraries. The browser and [witness.py](witness.py) use the first 13 prime bases below the [Sorenson–Webster bound, Theorem 1.1](https://arxiv.org/pdf/1509.00864#page=2). The standalone certificate is independent of that bound.

To try the separate search on 64-bit Linux with GMP development libraries, these commands use the optional starting block near the ordinary-prime example. Omit `90000` to begin earlier or omit both arguments to allow intervening primes outside the family. The search uses a probable-prime filter, stops on a match and depends on thread order. Verify any returned example independently.

```sh
g++ -std=c++17 -O3 -fopenmp find_six.cpp -lgmpxx -lgmp -o /tmp/prime-light-six
OMP_NUM_THREADS=6 /tmp/prime-light-six --all 90000
```
