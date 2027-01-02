# Which failure removes the last candidate?

The search found **2,571 genuine rows on 1,458 of 2,048 prime scales** at radius 265,000. That is 71.19% observed coverage. The planned one-reading audit returned a **47.04%** lower confidence bound for the whole finite shell. It failed to certify a majority. The full search and the cheaper audit measure different things.

[Plan fixed before searching](https://github.com/JoeLorenzoMontano/prime-light/commit/65e5764be82918bab8f6f83caaffb173e25acbdd) · [Results](results.txt) · [Lean report](lean.txt) · [Witnesses](witnesses.txt) · [Stage totals by scale](stages.txt) · [Selections and probes](probes.txt)

## What is proved, and what remains open?

* **Formal and finite.** [Lean 4.19.0](lean.txt) checked distinct eligible scales, distinct starts and ten distinct primes per listed hit, giving lower bounds of 2,571 hits, 3,338 ordered same-scale pairs and 1,458 occupied scales. This uses native evaluation. Completeness, minimality, sampling claims and analytic estimates are outside the witness theorem. The new [level](../../lean/LevelLoss.lean), [shared-center](../../lean/SharedLoss.lean) and [three-position](../../lean/SelectedThree.lean) inequalities use ordinary Lean proofs.
* **Analytic drafts.** The [level calculation](../notes/levels.md) gives an early concentration estimate and expresses genuine coverage and two factorial moments using individual failures at small list sizes. The [last-interval calculation](TERMINAL.md) bounds the loss from stopping just before the square root. Both use arithmetic arguments that need independent review.
* **Conditional result.** At $R=\lfloor t(\log S^2)^5\rfloor$, $2C_{10}t^2=2$, proving [one signed inequality](THREE.md) for up to three late flags on a selected row would suffice for median order, given the sieve estimates. Getting the required estimate for all sufficiently large prime shells is open. Proving the exponential empty fraction for every fixed $t$ would be stronger.
* **Relaxed problem.** A [separate sieve draft](CAPS.md) gives a median-order bound with at most ten prime factors per reading, at most two readings at that cap, and at most 84 factors across the ten readings. Every reading may still be composite. This is not a lower bound for genuine prime rows.

## Planned check

The [generator](plan.py) proposes uniform integer pairs $c,d$ in a rectangle covering all positive representations $h=c^2+3d^2$ of primes in $2^{42}<h\le2^{44}$ with $h\equiv1\bmod6$. Each eligible prime has one such representation. Reject out-of-band and composite norms and repeated scales. The ideal design is uniform sampling without replacement. The actual seeds and [digests](locked.txt) are reproducible pseudorandom choices.

Start with the [original search](../README.md#definition-and-conjecture) through 997 and the cube root. Raise the divisor exponent in 511 steps of $1/3072$. Stop as soon as exactly one row is left. A jump to zero leaves the scale unclaimed. If several remain at the last cutoff, select the first in radius order with the planned tie-break. The independent probe tests just one of the ten readings on this row. The experiment replays this decision rule on a complete trace. Only the removals up to the stopping point enter selection. Computational savings from a physically truncated search were not measured.

| Quantity | Observed |
|---|---:|
| Initial rows | 499,827 |
| First singleton selected | 1,304 |
| Several rows at last cutoff, first selected | 734 |
| No row selected | 10 |
| Probes finding a composite | 76 |
| Upper confidence limit for false selected rows | 1,001 |
| Actual false selected rows | 589 |

If $m$ of the selected rows are false, the flag count stochastically dominates a binomial with $m$ trials and probability $1/10$. This follows by independent uniform coupling because each false row has at least one composite. [Exact integer inversion](audit.py) at lower-tail probability $1/200$ yields the upper limit of 1,001. Thus 1,037 of 2,048 sampled scales are certified by the probe at the first confidence step. Subtracting $\sqrt{\log(200)/(2\cdot2048)}$ for sampling via [Hoeffding's bound without replacement, Proposition 1.2](https://arxiv.org/pdf/1309.4029#page=2) yields 0.470381915. The two error probabilities sum to at most 1%. No independence within a scale is assumed.

## What the full labels show

[Independent factor checks](labels.txt) covered 4,998,270 positions including 2,953,132 primes. [Sixteen initial rows](small.txt) had a reading below $997^3$. [An independent expansion](independent.txt) agreed on all nine counts per scale, flags and complete rows. A second enumeration of the first four boxes agreed on [1,023 initial rows and six hits](subset.txt).

The full labels give 1,449 genuine selected candidates. The gap between 1,449 and 1,458 records successful scales the selection missed. The selected rows had 835 composite positions, so the expected number of one-position flags conditional on the lists was 83.5. The assumption of only one flag per false row used by the conservative inversion loses information.

The following comparisons were made **after** the planned test. They do not change its result.

* Using all selected labels the [three-position correction](THREE.md) gives a deterministic sample floor of 1,441 covered scales. It uses the totals of single, paired and triple failures. [Computation](selected.py) · [Output](selected.txt).
* An [exploratory joint test](diagnose.py) flags an unclaimed scale exactly when its independent probe index equals zero. The first 2,048 eligible proposals before any repeat removal were distinct. For a future test using independent draws with replacement, each draw from an empty scale now has at least a tenth chance of a flag, even if nothing is selected. At population coverage at most half, the flag probability is therefore at least 0.05. The inclusive binomial lower tail at the observed 77 flags is 0.004435. The corresponding exploratory inversion rejects fractions through 0.514 at its nominal 1% level. The procedure would abstain on any repeated scale, which only shrinks its rejection event under independent draws. Because this rule was chosen after inspecting outcomes, [these figures](diagnostics.txt) are descriptive and require a new precommitted sample for confirmatory use.
* [Stopping at exponent $1/2-10^{-20}$](before.txt) changed no final row count. Indeed below $38{,}000{,}000^2$ a nonsquare composite with least divisor $p$ has $\log(v/p^2)\ge 1/v>2\cdot10^{-20}\log v$. Only prime squares can evade that cutoff after the cube-root test. The one square position failed to change a complete row. This illustrates how close the analytic target is to primality at these input sizes.

## Which failures matter?

A level $k$ is lost when a scale goes from at least $k$ rows to fewer than $k$. We count each failed center once if its removal alone would cross that level. For $k=1$ this usually means flagging a reading of the sole remaining row. Simultaneous failures may skip the singleton state or overcount its loss. The following diagnostic goes through the square root. Each row of the table uses the same data.

| Intervals | Estimated lost level 1 | Missed | Excess | Actual empty | Estimated lost level 2 | Actual below two |
|---:|---:|---:|---:|---:|---:|---:|
| 8 | 316 | 357 | 83 | 590 | 880 | 1,322 |
| 32 | 515 | 111 | 36 | 590 | 1,230 | 1,322 |
| 128 | 564 | 33 | 7 | 590 | 1,302 | 1,322 |
| 512 | 581 | 10 | 1 | 590 | 1,312 | 1,322 |

At 512 intervals the signed comparison $581-0.49\cdot1312=-61.88$ was favorable in this sample. The corresponding exact comparison was $590-0.49\cdot1322=-57.78$. These calculations measure observed losses at one radius. They do not estimate the limiting signed average uniformly in $S$. The [full results](results.txt) include level three. The shared-center correction did not change these first three charges on these meshes. Synthetic tests include shared readings.

The geometry matters directly. The [triangular frequency counts](../tones/spacing.md) give signed coordinates with spacing of magnitude $12d$ on successful stretches. The vectors $mZ+r\sqrt{-3}H$ for different rows can share the same center $(m/r)Z$. Subtracting the scaled vectors eliminates the common step, which underlies the two-mark estimate. The [separate Riemann-frequency test](../tones/README.md) has yet to demonstrate predictive value.

## Replay

Use Python 3.12 with SymPy 1.14.0, Lean and leanc 4.19.0, g++ with OpenMP, and standard Unix utilities. Keep Python assertions enabled. Run from this directory.

~~~sh
bash replay.sh
OMP_NUM_THREADS=8 JOBS=4 bash replay.sh --full
JOBS=5 bash lean.sh
~~~

The short command checks the sample plan, synthetic tests, last-interval arithmetic and three new Lean files. The full command additionally checks the rational sieve calculation, generates a fresh trace and compares every recorded data product. Set LEVEL_TRACE to an existing raw trace to skip only the search. The separate Lean command builds the genuine witness report in a temporary directory. Batch order may vary. We ran the component checks on a fresh trace, processing positions as the output became available, and ran the short replay. The complete trace and the derived interval stream are temporary files.

Each line of [stages.txt](stages.txt) has $h$ and counts at exponents 16/48 through 24/48. [witnesses.txt](witnesses.txt) has $c,d$ followed by pairs $a,b$. [flags.txt](flags.txt) lists the eight stage numbers with ten position totals. [probes.txt](probes.txt) records each selection, remaining count and zero-based probe index. [stagebins.py](stagebins.py) uses certified integer comparisons for the 512-bin cutoffs.
