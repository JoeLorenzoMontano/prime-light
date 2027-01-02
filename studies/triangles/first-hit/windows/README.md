# Four primes in place. How do the other six line up?

**The draft gives an average result about divisor tests. The ten-prime law remains open.** Require any four of the readings to be prime. Keep this same set of rows while testing for factors in separate ranges on the other six readings. We can now compare how often all six pass together with what their separate counts predict, on average across the ranges. The argument also works with five through nine prime requirements.

[Main argument](../notes/windows.md) · [Simultaneous alignment](../notes/windows.md#8-actual-alignment-of-the-remaining-positions-within-a-window) · [Extension to higher cutoffs](../notes/late_windows.md) · [Lean theorem](../../lean/WindowGram.lean) · [Numerical replay](six.txt)

## What changed in the proof

The previous comparison keeps a prescribed cutoff but reaches at most [three genuine prime readings](../notes/joint.md). For four readings, [taking absolute values after two squarings](../notes/isolation.md) can already discard the cancellation the proof needs. [Taking a root earlier](../notes/isolated.md) also fails for the upper weights. These are limitations of the estimates.

The new argument keeps the genuine prime conditions fixed while varying the other tests. For example, choose a divisor range, ask whether each of the six readings avoids that range, and record a six-bit result per row. On the rows with four primes, shuffle the six columns independently within each scale. Compare the actual pattern counts with their expected counts after this shuffle. This tests all 64 possible outcomes.

The [draft bound](../notes/windows.md#8-actual-alignment-of-the-remaining-positions-within-a-window) controls the sum of squared discrepancies across many disjoint ranges. It measures errors relative to a theoretical count scale. It allows individual exceptional ranges and can be small if very few rows have the four required primes. The result for several ranges chosen together also needs averaging over the choices.

There are two important gaps. We need to establish how frequently the original four primes occur, and we need to handle a **fixed, cumulative** test covering all possible factors through the square root. A proof for most separate ranges leaves both questions open. These arguments are drafts and have no independent peer review.

## What the archived rows show

This was an exploratory replay of the [earlier 4,096-scale search](../halves/README.md). The four positions used were $(1,-1),(1,1),(5,-3),(5,-1)$ in the [original formula](../README.md#definition-and-conjecture). Of 711,133 screened starts, **86,808** had all four readings prime. All scales contributed at least one such row.

Use eight ranges $(2^i,2^{i+1}]$ for $i=16,\ldots,23$. For a single range, mark a position successful when its reading has no prime divisor in that range. If $n$ rows have the four required primes at a scale and $c_i$ of them pass each of the six tests, independent column shuffling predicts $n\prod_{i=1}^6(c_i/n)$ rows passing all six. The comparison below sums those predictions over scales. The same six columns are used for the last two comparisons.

| Test on the six remaining readings | Observed | Shuffled expectation | Difference |
|---|---:|---:|---:|
| Eight ranges tested separately, counting each row eight times | 497,806 | 497,895.46 | −89.46 |
| All eight ranges together, counting each row once | 8,626 | 8,574.59 | +51.41 |
| All six readings genuinely prime | 3,685 | 3,714.48 | −29.48 |

Across the 694,464 row and range combinations in the first line, the observed rate was **71.682%** and the reference was **71.695%**. The difference was −0.013 percentage points. Giving each scale and range equal weight, the root mean square difference in rates was **3.60 percentage points**. Positive and negative discrepancies can offset each other in the pooled comparison.

These ranges were chosen after the data were available. The earlier search used a cube-root screen and these illustrative intervals double the divisor itself. The analytic result uses a different initial cutoff and intervals doubling the logarithm of the divisor. No p-value, independence conclusion or validation of the limiting law is inferred here.

## What passed Lean

[WindowGram.lean](../../lean/WindowGram.lean) proves a finite inequality for arbitrary lists of integer-valued tests and a shared selector. Its [record](../../lean/records/windowgram.txt) lists the logical axioms used. The [isolation lemmas](../../lean/Isolation.lean) certify exponent arithmetic and the single-term absolute-value identity in the obstruction analysis. See the [second record](../../lean/records/isolation.txt). The estimates over prime scales and the probability limit are outside these Lean proofs.

For the finite [energy replay](energy.py), use one remaining reading, $(25,3)$, and the first $d=4,\dots,9$ prime requirements in the stored order. If $a$ rows are present, let $f$ be the centered selection indicator and $g_j$ the centered indicator of a divisor of that reading in range $j$. With uniform probability within a scale the inequality reads

$$
 \sum_j \langle f,g_j\rangle^2\le
 \langle f,f\rangle\max_i\sum_j|\langle g_i,g_j\rangle|.
$$

Centering uses the actual per-scale fractions. All **24,576** comparisons passed with integer arithmetic after clearing denominators. The [recorded totals](results.txt) use the number of flags counting a row once per failing range. The bounds are loose. Three small examples help explain the scope.

* All 65,536 possible binary selectors on the 16 four-bit strings pass the common-selector bound.
* On eight independent bits, picking a different selector for each bit can exceed even the bound for unit mass.
* Keeping just the odd-parity eight-bit strings gives perfect uniformity on every seven positions and zero rows of eight ones.

## Reproduce

Run here with Lean 4.19.0, Python 3.12, SymPy 1.14 and a C++17 compiler supporting OpenMP.

~~~bash
bash lean.sh
OMP_NUM_THREADS=8 bash replay.sh
~~~

The replay regenerates the earlier sample from its digest-checked inputs and compares the archived counts and witnesses before rebuilding these tables. To use a saved raw trace of that search, set the environment variable WINDOW_TRACE to its path. [The original replay](../halves/replay.sh) includes additional independent factor checks and four full boxes. [The geometry checks](../checks/check_isolation.py) and [endpoint checks](../checks/check_isolated.py) are finite enumerations, separate from the number theory.
