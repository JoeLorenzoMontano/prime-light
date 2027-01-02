# Can two totals per scale certify a majority?

At radius **336,000** the search found 980 ten-prime rows on **432 of 512** fresh prime scales. The planned test based on two moments certified at least 286 of those scales. Its one-sided 99% confidence bound for the finite shell was **49.15%**, short of half. The law for growing prime scales remains open.

[Plan published before the scan](https://github.com/JoeLorenzoMontano/prime-light/commit/225082b209cb5068857f6cfdde3624358f472df4) · [Results](results.txt) · [Lean report](lean.txt) · [Witnesses](witnesses.txt) · [Counts by scale](marks.txt)

## The arithmetic question

For each eligible prime $h$ keep every row that survives division through $v^{47/96}$ for each of its ten readings $v$. Let $A$ count the rows, $D$ count their composite positions and $U=A-D$. A genuine row adds one, a row with one composite adds zero and a row with several composites subtracts the excess. On an empty scale $U\le0$. On any scale $7U-U^2\le12$ since $U$ is integral.

* **Finite theorem.** The sum of $7U-U^2$ divided by 12 is a lower bound on the number of covered scales, regardless of dependence. The input uses all composite counts. Expanding its expectation needs terms involving at most two flagged positions at once after the common screen. This does not mean testing just two readings in each box suffices.
* **Analytic draft.** A [two-mark argument](MOMENTS.md#3-how-accurately-does-the-signed-count-recover-both-moments) shows that as the interval of late tests shrinks, the signed count recovers both genuine factorial moments with quadratic error in the interval width, up to a vanishing remainder. A [companion bound](../notes/levels.md#9-counting-individual-positions) controls the cost of counting repeated readings separately on very fine meshes.
* **Open target.** A limiting lower bound strictly above 6 for $\mathbb E(7U-U^2)$ at the analytic normalization $s=2$ would suffice for median order. [Six mixed divisibility counts](MOMENTS.md#six-counts-with-mixed-cutoffs) give a precise version stopping short of the square root. The stronger exponential distribution conjecture needs more.
* **Comparison model.** [Two and three positions](FRONTIER.md) have different sharp thresholds for forcing a majority. The proof constructs dependent flag laws that reproduce all the permitted tests while leaving at least half the scales empty below those cutoffs. They need not be realizable by primes.

## What happened on the fresh scales?

The [generator](plan.py) drew 512 distinct eligible primes in $(2^{42},2^{44}]$ using the [locked seed](locked.txt). The extra 997 screen is retained from [the earlier experiment](../levels/README.md). The sample radius is a finite choice. No equality with the asymptotic normalization is assumed.

| Measurement | Result |
|---|---:|
| Rows after the 997 and cube-root tests | 196,311 |
| Rows at the fixed cutoff | 1,520 |
| Rows with 0, 1, 2, 3 late flags | 980, 450, 80, 10 |
| Rows with more than three | 0 |
| Flagged positions | 640 |
| Sum of $U$ | 880 |
| Sum of $U^2$ | 2,738 |
| Scales with $U>0$ | 397 |
| Genuine rows, ordered pairs, covered scales | 980, 1,970, 432 |

The primary statistic uses $7\cdot880-2738=3422$, hence $\lceil3422/12\rceil=286$. The observed average was $3422/512=6.68359375$. This is a sample outcome at one size. It supplies no lower bound in the limit. The secondary [cubic inequality](MOMENTS.md#4-separate-three-position-bounds) gives $\lceil(6\cdot980-2222.9)/12\rceil=305$. A positive $U$ certifies the scale directly if we retain its sign per scale. That uses more distributional information than the first two moments.

**Dependence.** The diagonal part of the signed second moment totaled 1,100 and the ordered cross part 1,638. Subtracting the squared sample mean from the per-scale cross term gives $251/1024\approx0.2451$. This is a descriptive excess over the product calculation. It includes fluctuations in row counts and the use of the same sample to estimate both terms. Setting it to zero would increase the coverage bound before rounding by about 2.04 percentage points. Among 540 false rows, 90 had multiple flags and accounted for the full 100-row shortfall of the signed mean. [Independent mesh check](mesh.txt) · [Mixed counts](rough.txt).

## What is the statistical evidence?

Under ideal uniform sampling without replacement, [Hoeffding's bound, Proposition 1.2](https://arxiv.org/pdf/1309.4029#page=2) applied to the **actual coverage indicators** gives the planned lower bound $286/512-\sqrt{\log(100)/1024}=0.491532312$. The substitution of 286 is conservative on every sample. This argument needs no lower bound on the polynomial itself. The primary test failed its target. Using the separate cubic certificate in the same formula would yield 52.86%. Using all witnesses gives 77.67%. These last two are individual secondary comparisons without a simultaneous confidence guarantee.

**Exploratory calculation after the scan.** Under population coverage at most half, the chance of certifying at least 286 scales is bounded by the chance of actually covering that many. The latter is at most
$$
 2^{-512}\sum_{i=286}^{512}\binom{512}i=0.004528057073\ldots
$$
up to rounding. [Integer tail calculation](diagnostics.py) · [Exact fraction](tail.txt). This sharper calculation was chosen after the planned test, so we keep its status separate.

To prove the bound, increase the covered set to half the population rounded down. For an odd population remove one uncovered element, replacing it by a random unsampled element if drawn. This only increases the count and gives a uniform sample from the remaining even population. For size $2m$ with $m$ covered, the hypergeometric mass $p_i$ and fair binomial mass $b_i$ are symmetric around 256. On the upper half, consecutive ratios of $p_i/b_i$ equal $(m-i)/(m-512+i+1)$ while both masses are positive, then the ratio stays zero off support. Thus $p_i/b_i$ decreases with distance from the center. Its average under the binomial is one, so its average over the two outer tails is at most one. Symmetry gives the stated one-sided inequality.

## Geometry and verification

The [signed triangular counts](../tones/spacing.md) still have spacing of magnitude $12d$ along successful stretches for $H=c+d\sqrt{-3}$. The common step cancels from a difference of scaled reading vectors, which is why the two-mark estimate can use a nonzero difference of centers. The signed statistic $U$ subtracts failures from the row count. It is distinct from the original wave scores. The [earlier Riemann-frequency test](../tones/README.md) has yet to show predictive power.

* [Pooled.lean](../../lean/Pooled.lean) and [CubicGate.lean](../../lean/CubicGate.lean) prove universal list inequalities in Lean 4.19.0 with Std. [PooledData.lean](PooledData.lean) checks the primary and secondary arithmetic using the recorded counts. [Output](scores.txt).
* [The witness run](lean.txt) checks lower bounds on distinct eligible prime scales, genuine rows, ordered pairs and coverage with native evaluation. It does not certify exhaustion, smallest radii, probability sampling, or the analytic arguments.
* Independent checks covered [1,963,110 position labels](labels.txt), [the nine stage counts and flags](independent.txt), and [a second enumeration](subset.txt) of the first four boxes. The [512-bin method](../survival/mesh.py) and direct integer exponent comparison agreed on every list. In [marks.txt](marks.txt) each line is $h$ followed by the sorted flag counts, one per surviving row. In [stages.txt](stages.txt) the nine counts use exponents $16/48$ through $24/48$. The [witness file](witnesses.txt) lists $c,d$ then the successful starts as coordinate pairs.

Run from this directory with Python 3.12, SymPy 1.14.0, Lean and leanc 4.19.0, g++ with OpenMP and standard Unix utilities. Keep Python assertions enabled.

~~~sh
bash replay.sh
OMP_NUM_THREADS=8 JOBS=4 bash replay.sh --full
JOBS=4 bash lean.sh
~~~

The short run checks the plan, model arithmetic, statistical calculations, recorded marks and three Lean files. The full run also searches and compares every derived data product. Set POOLED_TRACE to an existing raw trace to skip only that search. The separate witness check compiles the genuine report in a temporary directory. Batch order can vary. We generated a fresh trace, replayed its checks and ran the witness verification.
