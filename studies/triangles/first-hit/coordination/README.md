# Recognizing a complete row with two grid counts

A candidate fooled the earlier signed-wave rule. Counting how many different coprime points give the same number caught the error. **The two counts together recognize every prime reading on this grid**, by the argument below. The open question is how often ten such readings occur together.

[Proof draft](proof.md) · [Ten-number counterexample](verify.txt) · [Combined search](parity.txt) · [Earlier wave rule](../tones/spacing.md) · [General law](../README.md#definition-and-conjecture)

## What failed

Take step $16447=118^2+3\cdot29^2$ and start $(91,91)$. All ten points have coprime coordinates and the expected signed counts. Nine numbers are prime. The exception is

$$
 1120411=19\cdot109\cdot541.
$$

The point $(368,573)$ gives the expected signed count $-736$. The previous [cube-root condition](../tones/spacing.md#3-when-does-the-converse-hold) would exclude this number. The example tests what happens when that condition is removed.

## Why the second count helps

Count positive pairs $(i,j)$ with no common factor greater than one and $i^2+3j^2=n$. Keep only whether the count is odd. This is a second grid statistic, separate from the signed triangular-wave count and the Riemann ordinates.

| Number | Positive coprime pairs | Count | Signed count vs. prediction | Result |
|---|---|---:|---|---|
| 13 | (1, 2) | 1 | 2 vs. 2 | Both pass |
| 49 | (1, 4) | 1 | 9 vs. 2 | Signed test fails |
| 1,120,411 | (644, 485), (472, 547), (368, 573), (172, 603) | 4 | −736 vs. −736 at (368, 573) | Parity fails |

On the eligible grid, an odd count leaves a prime or a power of a prime. The signed test rejects every higher power. This follows from [classical representation formulas and the signed recurrence](proof.md#2-why-the-parity-isolates-prime-powers). The combined rule requires no preliminary divisor cutoff. The grid count still requires a coprimality test inside the sum.

## What changed for the general law

For fixed depth and prime scales between $S^2$ and $4S^2$, the [draft proof](proof.md#4-parity-alone-gives-the-same-limiting-first-radius) bounds the chance that parity **alone** gets even one label wrong anywhere through radius $R$ by $O(R^2/S)$. This tends to zero at the conjectured ten-reading radius, proportional to $(\log S^2)^5$. We can even use parity to select the steps. The [remaining problem](proof.md#5-a-target-involving-only-the-grid) is an average of products of these bits. Computing the bits still involves arithmetic. Rewriting the problem gives no independence estimate or computational speedup.

Three supplementary arguments study the earlier signed counts on their own. These are also mathematical drafts for review.

* [Exact matching](../notes/alignment.md) bounds composite imitations among primitive grid points of norm at most $X$ by $O(X^{2/3}\log(2X))$, using point-line incidences.
* [Limited precision](../notes/precision.md) bounds how many **low bits** of the signed integer suffice in the limit. This concerns exact residues, a different question from noise in a measured amplitude.
* [A fixed modulus](../notes/modular.md) gives a second reduction after an early divisor screen, with the modulus chosen for a prescribed error.

## Numerical comparison

These are retrospective calculations on known scales, with a common **radius cap of 512**. Both programs used all 10,996 eligible prime scales through 250,000. An empty box means that no qualifying point was found by the cap. It says nothing about what happens farther out. The general-law conjecture concerns a growing radius over larger scales.

| Test on all ten positions | Rows accepted | Extra rows | Scales with an incorrect first radius by the cap |
|---|---:|---:|---:|
| Direct primality | 57 | 0 | 0 |
| Signed match | 83 | 26 | 26 |
| Signed match at coprime coordinates | 58 | 1 | 1 |
| Parity alone | 61 | 4 | 4 |
| Signed match and parity | 57 | 0 | 0 |

The 57 true rows were on 57 different scales. At 16,447 the false match occurred at radius 91. The [archived search](../../data/full_range.csv) reports its first true radius as 171,500. Each archived radius was compared after truncation at 512.

* [Signed count comparison](compare.cpp) used symmetry representatives $x>0,y\ge0$ with $7<n=x^2+3y^2\le10^9$ and $n\equiv1\bmod6$. Among 151,155,186 points the signed count matched all 25,422,712 prime points. The number of extra matches fell from 1,999,091 to 1,359 when the given coordinates had to be coprime. [All totals and differing radii](compare.txt) include trials with five small moduli.
* [Combined comparison](parity.cpp) includes 7. It checked the parity bit against primes and higher split prime powers across all 166,666,666 integers in the class from 7 through one billion. There were 1,807 higher powers. Across 151,155,187 represented points, the combined test matched all 25,422,713 prime points and accepted zero composites. [Results](parity.txt). The two implementations use different expansions for the row values. Both compute the signed count by summing coordinates. For the counterexample, [Python](verify.py) also evaluates the independent triangular series.
* The compiled searches omit starts where $3\mid a$ or $a,b$ have different parity. Those give a first-stage value divisible by three or two, respectively. The upper bound $(25\cdot2\cdot512+3\sqrt3\cdot500)^2<10^9$ covers all positions. Only the separate validation uses the sieve in the combined search.

## What Lean verified

[ParityFinite.lean](../../lean/ParityFinite.lean) checks the two grid sums against the divisor definition of primality at every nonnegative point with $1<n\le10000$ and $n\equiv1\bmod6$. This finite theorem uses native evaluation. [Run record](../../lean/records/parityfinite.txt).

[GridParity.lean](../../lean/GridParity.lean) proves the arithmetic implications for arbitrary exponents and rows, **assuming** the representation cases, recurrence and cancellation inputs. [AngleLock.lean](../../lean/AngleLock.lean) checks a uniqueness step in the separate incidence proof. [Parity axioms](../../lean/records/gridparity.txt) · [Uniqueness axioms](../../lean/records/anglelock.txt).

The representation theory, identification with triangular waves, error estimates and limiting distribution have no full Lean formalization. The check through one billion is a C++ experiment. No independent peer review or novelty claim is implied.

## Replay

Run from this directory with GNU C++17, OpenMP, Python 3 with SymPy, and Lean 4.19.0 for the optional proof build. Leave compiler and Python assertions enabled. The full run needs roughly 1 GB for the largest grid arrays plus runtime overhead.

~~~bash
bash replay.sh --quick
OMP_NUM_THREADS=8 bash replay.sh
bash replay.sh --lean
~~~

The quick run checks both recorded radius lists against the archive, the composite example and additional modular identities. The full run also rebuilds and compares every C++ output. In the result files zero denotes no hit within the cap. A row of output is omitted when every method in that program is empty at that scale.
