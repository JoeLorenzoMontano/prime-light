# Can two groups of five primes meet on one row?

**The search found 3,685 complete rows on 2,407 of 4,096 new prime scales.** Randomly matching the two halves predicted 2,438.73 covered scales. The difference was −0.77 percentage points. The planned two-sided comparison gave $p=0.2965$. The evidence is compatible with that reference for this aggregate statistic. Whether the prime patterns follow the proposed law as scales grow remains open.

[Plan recorded before the search](https://github.com/JoeLorenzoMontano/prime-light/commit/3293ddcca7a130b0c33d00f9c8cddb064e62eb77) · [Test definition](PLAN.md) · [Results](results.txt) · [Lean witness record](lean.txt) · [Proof draft](../notes/blocks.md)

## Two near misses at the same scale

At $h=400{,}965{,}012{,}397=38{,}335^2+3(364{,}918)^2$, the search retained 219 starts. Sixteen passed all five negative positions. Twenty-nine passed all five positive positions. **No start passed both halves.** Here are two rows chosen after the search to illustrate why. The headings give $(m,|r|)$ in the [position formula](../README.md#definition-and-conjecture), with the sign of $r$ set by the half.

![Each row has one composite on a different side of the sign split](example.svg)

| Start | Only failed position $(m,r)$ | Reading | Proper divisor |
|---|---|---:|---:|
| $(35{,}707,-57{,}197)$ | $(25,3)$ | 10,906,732,197,769 | 96,787 |
| $(10{,}388,147{,}770)$ | $(25,-1)$ | 41,931,689,099,791 | 160,243 |

[Lean checked](../../lean/SignExample.lean) the two starts, the prime scale, all 18 prime readings and both failures. The absence of a complete row throughout this box is a search result. The diagram highlights the two successful halves in turn when motion is enabled.

## The fresh test

We used prime scales $2^{38}<h\le2^{40}$ and a common radius of 150,000, increased from 120,000 in the [previous band](../columns/README.md) to account for the larger steps. We excluded geometrically invalid rows and rows with any proper prime divisor through 997 or through the cube root of its reading. The 711,133 surviving rows include 51,408 passing the negative half and 51,462 passing the positive half.

Within each scale, leave the negative positions alone and uniformly permute the five positive positions **as a group** among the retained starts. This preserves every relationship within each half. If $B,C$ starts pass the respective halves out of $A$, the probability that none meet after the shuffle is $\binom{A-B}{C}/\binom{A}{C}$. This artificial shuffle may combine halves from different starts. Actual hits always require a single common start.

| Search or reference | Complete rows | Ordered pairs on the same scale | Covered scales | Coverage |
|---|---:|---:|---:|---:|
| Actual search | 3,685 | 3,324 | 2,407 | 58.76% |
| Shuffle halves | 3,722.16 | 3,416.22 | 2,438.73 | 59.54% |
| Shuffle halves within geometric groups | 3,723.06 | 3,418.34 | 2,438.61 | 59.54% |
| Shuffle all positions separately | 3,731.27 | 3,433.18 | 2,442.01 | 59.62% |
| [Size-adjusted model](../model.md) | 3,720.24 | 3,412.04 | 2,437.80 | 59.52% |

The planned endpoint was covered scales under the unrestricted shuffle of halves. Independent shuffles across scales give a Poisson-binomial distribution by convolution. The central 95% reference range is **2,380 to 2,497**. The lower inclusive tail was 0.148236. The only formal test used twice the smaller inclusive tail, capped at one. Other comparisons are descriptive. In particular, matching within groups defined by the sign of $bc-ad$ and the inner or outer half of the radius moved expected coverage by just 0.12 scales.

An [integer check](certify.py) encloses the primary two-sided probability between **0.296471387095 and 0.296471387096** and verifies the two [reference quantiles](certified.txt). Starting with unit mass, round each of the two transition probabilities down on a grid with denominator $2^{72}$ and round each new mass down on the same grid. By induction every computed mass is a lower bound. The missing mass bounds the error of any event, giving both tails without a floating-point assumption. This check takes the recorded counts and shuffle model as inputs.

There were 37.16 fewer complete rows than expected from shuffling the halves, partly offset by 5.42 fewer repeat hits beyond the first on each scale. This accounts for the 31.73 fewer covered scales. The earlier sample also had a shortfall, 25.97 covered scales in a [retrospective comparison](../notes/halfswap.md#5-retrospective-replay). Neither comparison establishes a persistent bias.

## What remains to prove

The [two-row swap identity](../notes/halfswap.md) measures how often half successes sit on separate rows compared with the same row. The weights depend on how many other hits are present. In this sample pairs with no other hits contributed +47.23 excess empty scales and those with exactly one other hit contributed −20.73. The remaining terms contributed +5.23. These are [weighted totals](swaps.txt).

In an **exploratory** calculation, we further separated each half into its three positions with $m=1,5$ and two with $m=25$. The expected coverage moved from 2,438.73 to 2,438.07 when splitting the negative half and then to 2,436.27 when splitting both. See the [three differences](decomposition.txt). The attribution depends on the order of splitting.

The [joint estimate](../notes/joint.md) compares two divisor screens while requiring two or three specified genuine primes on the same row of a genuine prime scale. It leaves the actual sizes of these prime correlations open. The [trace lower bound](../notes/trace_limit.md) explains why the same estimate breaks down at four genuine positions. The [four-block argument](../notes/blocks.md) uses this estimate to compare the alignment discrepancy across the screens. The screens in those proofs both stop before the empirical cube-root screen. No claim of a proved prime law or novelty is made.

A [separate comparison](../notes/band_marks.md) shows how a specially chosen interval of divisors can imitate the proposed first-radius law even though every marked value is composite. This illustrates why matching a probability curve alone cannot resolve the question about primes.

## Reproduce

Run in this directory on Linux with Python 3.12, NumPy 2.3.5, SymPy 1.14, C++17 with OpenMP, and Lean 4.19.0 with leanc. Byte comparisons use the same numerical environment.

~~~bash
bash replay.sh --quick
JOBS=7 OMP_NUM_THREADS=8 bash replay.sh
JOBS=5 bash check_lean.sh
bash check_examples.sh
(cd ../../lean && lean -DwarningAsError=true TraceLimit.lean)
~~~

The quick path checks the list digest, archived witnesses, table identities, reference probabilities, exploratory decomposition and supporting calculations. The full replay rebuilds the scanner, repeats the search, checks every retained label with a separate expansion and SymPy, and uses a [second enumeration](subset.txt) on the first four complete boxes. This independent search matched all 654 retained starts and five complete rows there. The [label audit](labels.txt) found 4,206,671 prime readings and 2,904,659 composites. The [swap checker](../checks/check_halfswap.py) independently groups the raw trace by sign successes. Its earlier-band table can be regenerated from the previous column trace.

The Lean witness build sets $S=524{,}288$ and the radius to 150,000 in a temporary copy of the [checker](../../lean/Genuine.lean). Lean verifies 4,096 distinct eligible prime scales and **lower bounds** of 3,685 hits, 3,324 ordered pairs and 2,407 covered scales. The positive witnesses and two example rows use native evaluation. The script for the examples also checks finite exchange algebra. The statistical calculations, exhaustive search and analytic proofs are outside these certificates.

[Counts](counts.txt) records $h,A,B,C,X$, ten column totals in [the earlier order](../columns/README.md#reproduce-the-checks), and four sets of $A,B,C,X$ indexed by $2\mathbf1_{bc\ge ad}+\mathbf1_{2\max(a,|b|)\le R}$. Here $X$ is the actual count. [Parts](parts.txt) contains $h$ and the negative triple, negative pair, positive triple and positive pair totals. [Witnesses](witnesses.txt) lists $c,d$ followed by the successful $(a,b)$ pairs. The intermediate trace is regenerated by the full replay.
