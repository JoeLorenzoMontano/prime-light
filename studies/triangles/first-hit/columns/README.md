# How often do all ten primes line up?

On **4,096 new prime scales**, the search found **3,352 complete rows on 2,285 scales**. Keeping each position's prime count and randomly rearranging which rows get those primes predicts **2,320** covered scales. The difference is **−0.86 percentage points**. This aggregate test detected no clear departure from random alignment. It cannot establish independence or the proposed limiting distribution.

[Plan recorded before the search](https://github.com/JoeLorenzoMontano/prime-light/commit/768f02d52644d1709a7da1191a65dc5f7cce7536) · [Test definition](PLAN.md) · [Numbers](results.txt) · [Lean record](lean.txt) · [Mathematical argument](../notes/columns.md)

## What was compared

Use the [ten original readings](../README.md#definition-and-conjecture) on eligible primes $2^{36}<h\le2^{38}$ at radius 120,000. We chose a smaller radius than the previous 215,519 to leave more boxes empty. After the geometric exclusions, eliminate a row if any reading has a proper prime divisor through 997 or its cube root. This leaves **653,098 candidate rows** across all boxes. Each row has ten yes/no cells indicating primality. A box is covered if any one row has ten yeses.

For the main comparison independently shuffle each column within each box, holding its total fixed. This can create or destroy complete rows. We calculated the probabilities directly using inclusion-exclusion, with a positive hypergeometric recurrence as a cross-check for the first eight boxes. The calculation uses floating point. The reference distribution for total coverage comes from convolving 4,096 independent Bernoulli distributions.

| Method | Complete rows | Ordered pairs in the same box | Covered boxes | Coverage |
|---|---:|---:|---:|---:|
| Search | 3,352 | 2,792 | 2,285 | 55.79% |
| Independent column shuffles | 3,430.49 | 2,888.15 | 2,320.13 | 56.64% |
| Size-adjusted model | 3,426.24 | 2,885.19 | 2,317.36 | 56.58% |
| Leading formula at these sizes | 9,322.72 | 21,726.35 | 3,650.87 | 89.13% |

The only planned test statistic was covered boxes. The central 95% reference range was **2,259 to 2,381**. Twice the smaller inclusive tail gives **$p=0.267865$**. This measures compatibility with the artificial shuffle on this sample. It says nothing directly about the probability that the law is true.

The [finite and leading models](../model.md) were descriptive comparisons. The leading expression treats all ten logarithms as $\log h$. Even a modest error per reading compounds across ten positions. The overshoot makes that expression a poor numerical forecast here. It does not settle the limit. Also, substituting a Poisson variable at each shuffled mean gives 2,289.60 covered boxes. Its closeness to the search reflects two differences of opposite signs. The [finite inequality](../notes/columns.md#1-an-exact-finite-comparison) bounds the total change from this substitution by 72.41 boxes.

## Connecting this to the waves

The [odd-count rule](../coordination/proof.md) can also mark powers of primes congruent to one modulo six. In this screened sample the only possible extra marks are squares. Eight cells changed among 6,530,980. **Zero extra complete rows** resulted. Shuffled coverage moved from 2,320.13 to 2,320.16 boxes.

A second test on the signed triangular coefficient removes those squares. The [remainder argument](../notes/trace_six.md) explains the first possible exception, a seventh power, and bounds the joint effect of these exceptions. A different, smaller-scale search without this divisor screen contains an actual extra row at scale 63,391. Neither test tells us how often ten prime cells line up.

## Toward the limiting law

The [column comparison](../notes/cycles.md) uses genuine prime steps. It argues that normalized one-position counts change little on average when the other nine positions are screened much more deeply. Both mathematical screens stop earlier than the cube-root condition here. The [coverage reduction](../notes/columns.md#3-what-would-finish-the-ten-position-case) specifies two remaining estimates on column sizes and alignment. The alignment test here studies just one finite instance of that idea.

A separate [two-position argument](../notes/pair.md) obtains simultaneous primes in two readings when the step itself is allowed to have several prime factors. The [singleton criterion](../notes/singletons.md) gives an alternative way to approach the law by counting how often exactly one hit survives a random selection. These are research drafts with no independent peer review.

## Reproduce the checks

Run in this directory on Linux. We used Python 3.12, SymPy 1.14, NumPy 2.3.5, a C++17 compiler with OpenMP and Lean 4.19.0 with leanc. Use the same numeric environment for bytewise comparisons.

~~~bash
bash replay.sh --quick
JOBS=7 OMP_NUM_THREADS=8 bash replay.sh
JOBS=4 bash check_lean.sh
~~~

* The quick path checks the [seed and digest](locked.txt), positive witnesses, probabilities and the supporting arithmetic checks.
* The full path rebuilds the [scanner](../isolation/near.inc), compares the extracted tables byte for byte, and [checks every retained cell](labels.txt) by expanding the norm independently and using SymPy for primes and both factors of composites. A [second enumeration](subset.txt) found the same 641 candidates and three complete rows in the first four full boxes.
* The Lean script specializes the [witness checker](../../lean/Genuine.lean) to radius 120,000 in a temporary directory. Its report verifies 4,096 distinct eligible scales and **lower bounds** of 3,352 hits, 2,792 ordered pairs and 2,285 covered scales. It uses native evaluation. Search completeness, the column totals, statistical calculations and limiting law have no Lean certificate here. Parallel batches may finish in a different order.

[Counts](counts.txt) has one line per generated step, giving $h$, candidate count, hit count and ten column totals. For steps with extra square flags the line ends with the number of extra complete rows and ten increments to the columns. Order is $(1,-1),(1,1)$ followed by $m=5,25$ in turn with $r=-3,-1,1,3$. [Witnesses](witnesses.txt) gives $c,d$ followed by pairs $a,b$ for the listed starts. The larger intermediate trace is regenerated by the full replay.
