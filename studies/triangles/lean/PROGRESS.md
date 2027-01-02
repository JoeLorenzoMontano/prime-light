# What the Lean proofs establish

**January 1, 2027.** Lean verifies a finite existence theorem, a rule for checking candidates in order, and a conditional bound on the fraction of searches with no hits. The [proposed distribution of first radii](../first-hit/README.md#definition-and-conjecture) remains open.

The [additional wave comparison](../first-hit/tones/README.md) has a [separate build](../first-hit/tones/check_lean.sh) and [run record](../first-hit/tones/lean.txt). [ToneSpacing](ToneSpacing.lean) checks the consequences of the coordinate formula and the example at 13. [Mirror](Mirror.lean) checks cancellation for the raw readings. The wave formulas and analytic estimates are separate.

[ParityFinite](ParityFinite.lean) checks the two grid statistics against the divisor definition of a prime through 10,000. [GridParity](GridParity.lean) proves their joint implication under explicit representation and recurrence inputs. [AngleLock](AngleLock.lean) verifies uniqueness in the signed-count argument. See the [scope and separate build](../first-hit/coordination/README.md#what-lean-verified) for these three files.

The [column experiment](../first-hit/columns/README.md) has a [separate build](../first-hit/columns/check_lean.sh) and [witness record](../first-hit/columns/lean.txt). It checks 4,096 distinct eligible prime scales, at least 3,352 hits, 2,792 ordered pairs and 2,285 covered scales at radius 120,000. It cannot certify that a box is empty.

[TraceModSix](TraceModSix.lean) checks the exponent restriction given the prime-power recurrence inputs. [CycleLoss](CycleLoss.lean) checks arithmetic under explicit support and loss assumptions from the [cycle draft](../first-hit/notes/cycles.md). The asymptotic comparisons are outside these checks. To repeat the [remainder](records/tracemodsix.txt) and [cycle](records/cycleloss.txt) builds from here with Lean 4.19.0, run the following in a subshell.

~~~bash
(
  set -eu
  work=$(mktemp -d)
  trap 'rm -rf "$work"' EXIT
  export LEAN_PATH="$work"
  lean -DwarningAsError=true -o "$work/GridParity.olean" GridParity.lean
  lean -DwarningAsError=true TraceModSix.lean
  lean -DwarningAsError=true CycleLoss.lean
)
~~~

The [sign experiment](../first-hit/halves/README.md) has its own [witness build](../first-hit/halves/check_lean.sh) and [record](../first-hit/halves/lean.txt). This time 4,096 larger prime scales have at least 3,685 hits, 3,324 ordered pairs and 2,407 covered scales through radius 150,000. The [example build](../first-hit/halves/check_examples.sh) checks [two nine-prime rows](SignExample.lean), [the two-half algebra](HalfSwap.lean) and [the adjacent weight bounds](BlockBalance.lean). The two rows use native evaluation. The algebra assumes the displayed balance or ordering conditions. [TraceLimit](TraceLimit.lean) checks the exponent arithmetic in the [lower bound on the averaged trace](../first-hit/notes/trace_limit.md). These checks do not certify empty boxes, relative frequencies or asymptotic claims.

[WindowGram](WindowGram.lean) verifies a finite bound on the sum of squared correlations for integer arrays with a shared selector. [Isolation](Isolation.lean) verifies exponent identities and the absolute sum for a single surviving term. The [first record](records/windowgram.txt) and [second record](records/isolation.txt) are checked by running the command below from this directory. The [new analytic estimates](../first-hit/notes/windows.md) and [empirical tables](../first-hit/windows/README.md) are outside these Lean statements.

~~~bash
bash ../first-hit/windows/lean.sh
~~~

[Successive](Successive.lean) verifies an error bound for one round of shuffling columns on a given list. It uses the row and column flag totals and the earlier [pair inequality](Probe.lean). The [same build](../first-hit/successive/lean.sh) separately verifies 2,048 distinct eligible prime scales and lower bounds of 1,790 complete rows, 1,564 ordered pairs and 1,186 covered scales at radius 150,000. See the [record](../first-hit/successive/lean.txt) and [limits of the result](../first-hit/successive/README.md#4-what-the-arguments-cover). Run from this directory with Lean 4.19.0 and leanc.

~~~bash
JOBS=4 bash ../first-hit/successive/lean.sh
~~~

[RateProduct](RateProduct.lean) verifies a signed product error decomposition, a contraction bound and a sensitivity bound for the empty probability under independent row draws. The [forecast build](../first-hit/forecast/lean.sh) also checks lower bounds of 3,064 hits, 3,198 ordered pairs and 1,899 covered scales on 3,072 distinct eligible prime steps at radius 190,000. See the [build record](../first-hit/forecast/lean.txt) and [scope](../first-hit/forecast/README.md#what-changed-in-the-proof). Run from here with Lean 4.19.0 and leanc.

~~~bash
JOBS=5 bash ../first-hit/forecast/lean.sh
~~~

## Reproduce the build

Run from this directory on Linux with Lean and leanc 4.19.0 on the path. The scripts use the standard library and a temporary build directory. The second command includes the first set of proofs and all ten-reading witness batches.

~~~bash
bash check_progress.sh --quick
JOBS=5 bash check_progress.sh
~~~

The [script](check_progress.sh) enables warnings as errors. See the [full output and axiom lists](records/progress.txt). Parallel batch messages can appear in a different order. The witness checks use native evaluation and therefore trust Lean's native evaluator, visible as `Lean.ofReduceBool`. The new screening and probability inequalities use only the standard logical axioms shown in the output. The quick path still builds two older dependencies that include their own native examples.

## 1. Every eligible scale in the finite range has a hit

[through_250000](Through250k.lean) combines the two earlier certificates. For **every** prime $h\le250000$ with $h\equiv1\pmod6$ there exist $a,c,d>0$ and an integer $b$ with $h=c^2+3d^2$ and $\max(a,|b|)\le520184$ giving ten distinct prime readings, each above seven and different from $h$.

| Eligible scales | Count | Radius upper bound | Source |
|---|---:|---:|---|
| Through 50,000 | 2,556 | 390,866 | [RevisedTen](RevisedTen.lean) |
| Above 50,000 through 250,000 | 8,440 | 520,184 | [Extension](Extension.lean) |

This establishes **existence**. A formal proof of individual minimum radii would also have to exclude every earlier point. There is no assertion here about scales above 250,000.

### A separate finite sample with many hits per scale

For [2,048 preselected larger scales](../first-hit/genuine/README.md), [Genuine](Genuine.lean) and [GenuineReport](GenuineReport.lean) prove lower bounds of **4,715 genuine ten-prime starts, 10,922 ordered pairs and 1,839 covered scales** within radius 215,519. This is one sample in a larger shell. The certificate verifies each listed step and start, their distinctness and the totals. It does not show that the enumerator found every start. From this directory run `JOBS=6 bash check_genuine.sh` with Python 3 and Lean 4.19.0. The [driver](batch_genuine.py) builds 16 modules and the combined report. [Build record](records/genuine.txt).

The [interval inequalities](Probe.lean) also pass Lean independently using `lean -DwarningAsError=true Probe.lean`. See [axiom list](records/probe.txt) and [the application](../first-hit/notes/hazards.md).

## 2. How checks of individual rows control errors

Start with any finite list of grid points. For a first-radius search, order the entire box by increasing radius and break ties consistently. Discard inadmissible rows and rows that fail any specified proper-divisor test. Check up to $n$ remaining rows, always starting with the first one. If all ten numbers are prime, return that row. At the first failed reading remove every row sharing its center and repeat. Once the budget runs out, **return the first remaining row unchecked**, or report none if the list is empty.

* [Original](Original.lean) defines an original hit using the ten readings, exclusion of the step, distinctness, size and positivity. It proves that a hit has $3\nmid a$ and relates the exact filtered result to the first such hit in the unfiltered input.
* [TenEndpoint](TenEndpoint.lean) proves for $a>0$ and $3\nmid a$ that three times the center identifies its reading, even when different rows share it. The test on these labels recovers the original ten primality tests. No proper-divisor cutoff can exclude a genuine hit.
* [Endpoint](Endpoint.lean) proves that if the answer is wrong after $n$ checks, the screened list contains at least $n+1$ **distinct** bad labels. The result allows repeated labels, arbitrary order, any score on the returned row and arbitrary finite samples.

In particular, if $B_i$ counts distinct composite centers remaining at scale $i$, [original_error](Original.lean) and [sample_pair_bound](Endpoint.lean) give

$$
 n(n+1)\,\#\{\text{wrong first radii}\}\le\sum_i B_i(B_i-1).
$$

The list theorem does not verify a particular enumeration of the box. It also does not estimate the arithmetic frequency of bad centers. The [analytic argument](../first-hit/notes/local.md) and [replay of 3,072 searches](../first-hit/endpoint/budget.txt) address different parts of those questions.

## 3. From counts to the probability of an empty search

Let the sample be any nonempty list of $W$ hit counts $X$. Fix a rational target $s=a/b>0$ and a cutoff $n\ge1$ with $s\le n+1$. Write $c_i$ for the number of observations equal to $i$, $T_i$ for the number at least $i$, $U_i$ for the sum of counts strictly greater than $i$, and $F=\sum X(X-1)$. Suppose the following inequalities hold for nonnegative integers $e,q$.

$$
 b^2F\le a^2W+q,\qquad aT_j\le bU_j+e\quad(0\le j\le n).
$$

Put $d=\min(a,b)$ and $B=q+(a+bn)e+abT_{n+1}$. Then [Recurrence](Recurrence.lean) proves

$$
 d\,|b(i+1)c_{i+1}-a c_i|\le B\quad (0\le i<n),
 \qquad n(n+1)T_{n+1}\le F.
$$

[Empty](Empty.lean) propagates these errors to the empty fraction. Set $V_i=b^i i!$, $E_0=1$, $p_0=Z_0=0$ and define

$$
 E_{i+1}=b(i+1)E_i+a^{i+1},\quad
 p_{i+1}=V_i+a p_i,\quad Z_{i+1}=b(i+1)Z_i+p_{i+1}.
$$

In particular $E_n/V_n=\sum_{i=0}^n s^i/i!$. The theorem named **void** gives, after division by positive denominators,

$$
 -\frac{B Z_n}{d E_n W}
 \le \frac{V_n}{E_n}-\frac{c_0}{W}
 \le \frac{B Z_n}{d E_n W}+\frac{V_n T_{n+1}}{E_n W}.
$$

[Deficit](Deficit.lean) also bounds the sum of all remaining shortfalls $\max(0,aT_j-bU_j)$ over $j>n$ by $aT_{n+1}$, for $s\le n+2$. The [generating function draft](../first-hit/notes/empty.md) uses this to bound distance to the exponential prediction directly. It explains the limiting argument separately.

**What is missing.** We have no proof that the actual prime counts at the proposed radius satisfy the necessary estimates with sufficiently small errors as the scales grow. In particular the $j=0$ inequality requires a lower bound on the average number of genuine hits. The [interval approach](../first-hit/notes/flow.md) proposes a different sufficient test involving one reading at a time. Its calibration is also open.
