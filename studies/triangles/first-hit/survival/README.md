# A finite lower bound for genuine ten-prime hits

At radius **190,000**, the scan found **2,030 genuine hits on 1,290 of 2,048 prime scales**. The sample coverage was 62.99%. Lean checked the positive witnesses. Under the sampling model below, the lower confidence bound for coverage of the whole finite shell is 59.39%. The conjecture that the typical first radius grows like $(\log h)^5$ remains open.

[Protocol committed before searching](https://github.com/JoeLorenzoMontano/prime-light/commit/8b531ade3ad34579666603e062ef28bff7f76aab) · [Results](results.txt) · [Lean record](lean.txt) · [Witnesses](witnesses.txt) · [Counts by scale](stages.txt)

## What the different arguments establish

| Evidence | Scope |
|---|---|
| [Lean witness report](lean.txt) | At least 2,030 hits, 1,998 ordered pairs and 1,290 occupied scales for the listed 2,048 distinct eligible scales. Native evaluation is part of the trust base. No claim of minimality or exhaustive enumeration by Lean. |
| [Finite survival bounds](HAZARDS.md) | Unconditional inequalities for any linked lists of failure counts. Lean checks the rational lower bound including errors. A linear mesh error for growing shells uses the earlier one- and two-mark estimates. |
| [Two small factor gaps](../notes/gap_pairs.md) | Analytic draft bounding simultaneous very late failures. Lean checks the conic identities. Counting the solutions and averaging over prime steps are separate arguments. |
| [Restricted almost-prime test](FACTORS.md) | An analytic draft obtains median order $(\log h)^5$ when each reading may have up to ten prime factors with restrictions. Rational constants are reproducible. This gives no lower bound on the frequency of genuine hits. |
| [Prime law](../README.md#definition-and-conjecture) | Conjectural. A lower bound on the mean across arbitrarily large prime shells and control of concentration on individual scales remain missing. |

## Finite inference with scales as the sampling units

Each prime $h\equiv1\bmod6$ in $2^{40}<h\le2^{42}$ has a unique positive representation $h=c^2+3d^2$. [The sampler](plan.py) proposes uniform integer pairs from a rectangle containing all such representations and rejects out-of-range norms, composites and repeats. Under ideal independent uniform proposals this samples eligible scales uniformly without replacement. The implementation uses a fixed pseudorandom seed and [input digest](locked.txt). No scales were excluded based on past studies. Observed overlap with [forecast](../forecast/README.md) and [placement](../placement/README.md) was zero.

For each scale, $W$ counts listed distinct witnesses and $X$ counts all genuine starts in the box. The pointwise inequality $W\le X$ suffices even if the search missed starts. Put $d_*=\sqrt{\log(200)/(2\cdot2048)}$. By [Hoeffding's inequality for sampling without replacement, Proposition 1.2](https://arxiv.org/pdf/1309.4029#page=2), the sample mean of $\min(X,b)$ exceeds its population mean by more than $bd_*$ with probability at most $1/200$. Substitute the possibly smaller witness count in the sample, and apply the union bound to the two predeclared choices.

| Population target | Sample statistic | Simultaneous 99% lower confidence bound, rounded down |
|---|---:|---:|
| Mean number of genuine hits | $\sum\min(W,3)/2048=1981/2048$ | 0.85938 |
| Fraction with a genuine hit | $\sum\min(W,1)/2048=1290/2048$ | 0.59391 |

Thus the planned confidence procedure puts the finite-shell median at or below 190,000. The confidence statement is about repeated sampling under that design. It imposes no independence between rows on the same scale. It gives neither a deterministic guarantee for this draw nor an exponent estimate across shells.

## Survival and dependence

Use the original exclusions and initial screening through 997 and the cube root. [42 retained rows](small.txt) had a reading below $997^3$, where the extra cutoff can matter. The initial 385,749 rows had 3,857,490 positions, of which [2,281,115 were prime](labels.txt). The other 1,576,375 were verified as products of two primes, counted with multiplicity. Raising the factor threshold for a value $v$ from $v^{16/48}$ through $v^{24/48}$ left the following numbers of rows.

| Exponent numerator over 48 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Rows | 385,749 | 220,836 | 124,250 | 68,331 | 36,472 | 19,159 | 9,563 | 4,547 | 2,030 |

The [single-reading comparison](../notes/late_rates.md), applied independently ten times, gives $(1+\log 2)^{-10}$ per initial row. It predicts 1,992.31 hits. The specified inclusive binomial upper tail for 2,030 or more was **0.20146**. There is little evidence of excess here. This secondary comparison assumes independent rows with equal probabilities. It cannot validate those assumptions.

| Totals | Independent reference | Uniform placement of 2,030 hits among initial rows | Observed |
|---|---:|---:|---:|
| Ordered pairs on one scale | 1,958.67 | 2,032.48 | 1,998 |
| Occupied scales | 1,270.00 | 1,284.23 | 1,290 |

The conditional placement column separates concentration from the overall number of hits. The sample factorial mean was $1998/2048$. Even using the observed counts as exact, the [sharp two-moment bound](../placement/MOMENTS.md) alone would guarantee only $(2\cdot2030-1998)/(2\cdot2048)=0.50341796875$ coverage in this sample. It would be invalid to insert the Lean **lower** bound on pairs where an upper bound is required.

## Using the flags on each surviving list

[mesh.py](mesh.py) bins the least factor of every retained composite by exact comparisons of integer powers. The floating logarithm only proposes a bin. For a scale entering a bin with $m$ rows and leaving with $y$, let $b_j$ be the number of flags on entering row $j$, $F=\sum b_j$, $Q=\sum\binom{b_j}2$. Ordered pairs enter and leave in counts $m(m-1)$ and $y(y-1)$. Their flag sum is $2(m-1)F$. Their sum of unordered flag pairs is $2(m-1)Q+F^2-\sum b_j^2$, by separating same-row and cross-row flags. This includes positions shared between two rows.

The following are outward-rounded bounds from [the rational recurrence](HAZARDS.md) on the recorded lists. Negative lower bounds are clipped at zero. These diagnostics use observed failures all the way to the endpoint. They check propagation and provide no independent prediction.

| Equal intervals from 1/3 to 1/2 | Hit interval | Ordered-pair interval |
|---:|---:|---:|
| 8 | 0 to 18,559 | 0 to 537,085 |
| 32 | 941 to 4,281 | 0 to 19,499 |
| 128 | 1,817 to 2,504 | 896 to 4,224 |
| 512 | 1,980 to 2,144 | 1,769 to 2,469 |

The [raw comparison](mesh.txt) includes the much weaker single global loss cap as well as the stage-specific bounds above. At 512 intervals the cumulative pair hazard was 10.50777, compared with twice the single-row hazard of 10.48722. Measuring a small difference on one sample leaves its large-shell behavior unresolved.

## Why the original frequencies and geometry still matter

The [triangular frequencies](../tones/spacing.md) give a signed count that recovers a coordinate of a prime norm. At a successful stretch it changes in steps of magnitude $12d$, with direction alternating between stretches. The ten readings are the squared lengths of $mZ+r\sqrt{-3}H$ on the same grid. Subtracting two scaled vectors cancels the common step and gives the [two-gap conic](../notes/gap_pairs.md). This is a direct use of the original geometry in bounding dependence. The separate [Riemann-zero score](../tones/README.md) won 893 of 1,769 held-out comparisons. We have no demonstrated predictive advantage from that score.

The exponent five comes from balancing roughly $2R^2$ possible starts against a conjectural ten-prime density of order $(\log h)^{-10}$. The next target is the [regularized cumulative failure bound](HAZARDS.md#3-a-quantitative-test-for-the-missing-positive-mean) at a fixed earlier cutoff, with the prime step and all ten previous screens enforced. Even a positive limiting mean would still need a sufficiently strong pair upper bound to force a median.

## Replay

Run in this directory with Lean and leanc 4.19.0, Python 3.12, SciPy 1.17.0, SymPy 1.14.0, g++ with OpenMP and standard Unix utilities. Keep Python assertions enabled.

~~~sh
bash replay.sh
JOBS=4 OMP_NUM_THREADS=8 bash replay.sh --full
JOBS=4 bash lean.sh
~~~

The quick check compares the planned digest, scores, rational sieve constants and both new Lean files. The full check also rebuilds and reruns the [forecast scanner](../forecast/build.sh), recreates all tables, checks [independently expanded counts](independent.txt), compares [four directly enumerated boxes](subset.txt), verifies all retained labels and recomputes the meshes. Set SURVIVAL_TRACE to an existing raw trace to skip only the scan. The original run used a fresh scan followed by a full replay of that trace. The trace is temporary.

The separate Lean command adapts only the shell and radius in [Genuine.lean](../../lean/Genuine.lean) in a temporary directory. It builds the witness report in batches. Batch order may vary. Each line in [witnesses.txt](witnesses.txt) begins with $c,d$ followed by pairs $a,b$. Each corresponding [stages.txt](stages.txt) line begins with $h$ followed by the nine survivor counts. [flags.txt](flags.txt) has the stage index followed by ten position totals, counting all flags on rows alive at entry.
