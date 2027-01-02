# Correcting the first radius after a nearly final screen

**Result and limits.** At a divisor cutoff close to the square root we can estimate the first genuine radius by fully testing just the first surviving row and, if needed, moving on once. Our [analytic draft](../notes/two-marks.md) bounds the probability of a wrong radius by a quantity quadratic in the gap in exponents, up to a vanishing remainder. This is an upper bound, with no practical numerical constant. The procedure still needs the list from a very strong screen. We do not know how often that list is empty at the conjectured radius.

## 1. Check one candidate

Use the [original grid](../README.md#definition-and-conjecture) through $R=\lfloor tL^{k/2}\rfloor$ with $L=\log S^2$, $0<t\le T$ fixed. Set $\beta=1/2-\epsilon$ with $0\le\epsilon\le1/6$. Require every reading $n$ to have no prime factor at most $n^\beta$, plus the original size, distinctness and step exclusions. Write $A$ for the survivors in ordinary order. All genuine hits survive.

1. Return infinity if $A$ is empty. Otherwise check the readings of its first row in a fixed order, stopping at the first composite. If there is none, return that row's radius.
2. Given a failed reading with center $X=mZ/r$, remove **all** rows using that center. Return the radius of the first remaining row, or infinity. Do not check another row.

Call this radius $R_1$, and write $R_*$ for the first genuine radius, set to infinity beyond the cap. Every deleted row is false because surviving positions at the same center have the same reading. Therefore $R_1\le R_*$. If this inequality is strict there must be another composite reading with a **different** center, since no remaining row contains the deleted center.

Let $b$ be the number of distinct composite centers among the survivors. All have a mark in $(1/2-\epsilon,1/2]$ in the [two-mark argument](../notes/two-marks.md). Consequently

$$
 \Pr(R_1\ne R_*)\le \mathbb E\binom b2
 \ll_{q,T} t^2(\epsilon+S^{-1/100})^2. \tag{1}
$$

For the empty interval at $\epsilon=0$ the actual error is zero. Equation (1) bounds errors in **every** threshold probability simultaneously and the total variation distance between the two radius laws. It includes the probability of mistakes about whether there is any hit inside the cap. It concerns the original prime scales and original order. In particular we may take the large-shell limit first and then let $\epsilon$ decrease to zero.

## 2. Inspect just one reading on average over its choice

A different version uses a signed estimate. Let $\rho$ be the first radius in $A$. For a center $x$ in the first row let $\rho_x$ be the first radius after deleting every row with center $x$, infinity if none remains. These radii only use the screened coordinates. For a function $0\le f\le1$ on radii including infinity, choose one of the first row's $k$ positions uniformly and independently. If its center is $x$ use

$$
 Y_f=f(\rho)+k\,\mathbf1_{\text{chosen reading is composite}}
                  (f(\rho_x)-f(\rho)).
$$

Use $f(\infty)$ for an empty list. Its average over the random choice adds the signed change once per bad label in the first row. If $b=0$ or $1$ this average equals $f(R_*)$. Otherwise the error in the average is at most $b$. In fact if the first row is genuine the error is zero. If it has $d\ge1$ bad labels the average is $\sum_{\rm bad}f(\rho_x)-(d-1)f(\rho)$, which differs from $f(R_*)$ by at most $d$. Hence

$$
 \sup_{0\le f\le1}\left|\mathbb E Y_f-\mathbb E f(R_*)\right|
 \le 2\mathbb E\binom b2
 \ll_{q,T} t^2(\epsilon+S^{-1/100})^2.
$$

A single random draw can be noisy and can fall outside $[0,1]$. This controls bias. It gives no guarantee that a single random choice returns the correct answer. Averaging the ten choices exactly on the earlier lists gives the signed results below. The deterministic rule in §1 always returns an ordinary radius.

## 3. Earlier data, examined retrospectively

We reused all [3,072 searches](../third/README.md). At each exponent we also retained the original screen through 997, allowing a reading equal to the trial prime. In each column an error means disagreement anywhere in a search's first-radius distribution, including infinity. For the signed column this compares the average signed measure on that search with the exact unit mass. The last two columns report the **largest absolute difference in the pooled coverage curve** in numbers of searches, over all fractions of the two radius caps.

| Exponent | Survivors | At least two failed centers in box | Raw errors | One-row errors | Signed errors | Peak raw gap | Peak one-row gap |
|---|---:|---:|---:|---:|---:|---:|---:|
| 0.499 | 7,108 | 15 | 105 | 2 | 4 | 42 | 1 |
| 0.498 | 7,408 | 67 | 220 | 16 | 26 | 96 | 9 |
| 0.496 | 8,000 | 235 | 420 | 43 | 74 | 186 | 21 |
| 0.495 | 8,358 | 366 | 512 | 72 | 119 | 229 | 36 |
| 0.490 | 10,101 | 1,056 | 958 | 258 | 365 | 438 | 107 |
| 0.475 | 17,685 | 2,787 | 1,878 | 1,132 | 1,419 | 1,012 | 528 |

At 0.499 the one-row estimate returned radius 147,637 instead of 191,044 on scale 460,518,278,659. On 280,111,980,697 it returned 224,679 with no genuine hit in the box. Those are the only two errors. The signed answer also erred at two further scales by counting a double failure in one row twice. [All nine cutoffs and four cases](results.txt). The result does not provide an empirical estimate of the implicit constant in (1). There is no claim of a faster prime search. Testing every candidate almost to its square root can be expensive.

A [separate follow-up](fresh/README.md) fixes a single comparison for the first two candidates before opening a new sample.

## 4. Reproduce

From this directory run the following with Python 3.12, SymPy and NumPy, with assertions enabled.

~~~bash
python3 -B score.py | cmp results.txt -
python3 -B ../checks/check_two_marks.py | cmp ../checks/check_two_marks.txt -
~~~

The [compact file](near.txt) is grouped by scale, with one singleton header row per scale. Each other row gives the two coordinates of a false candidate at exponent 0.475 followed by pairs of zero-based position and smaller prime divisor. Genuine coordinates come from the [archived lists](../third/README.md). The [scorer](score.py) verifies individual primes and both factors of every retained semiprime. Power comparisons are exact integer tests. The signed peak in the output retains its sign.

For full regeneration, set the two trace paths to the raw traces of the [earlier replay](../third/replay.sh) and use the following. The extra extraction uses the original cube-root lists and cross-checks their ordered hit ranks.

~~~bash
python3 -B collect.py "$TRACE18" "$TRACE19" | cmp near.txt -
~~~

## 5. Checking additional rows

After a failed test, repeat the same shared-center deletion up to $n$ times. If no genuine row has been verified at that point, return the first remaining row unchecked or none if empty. The [Lean proof](../../lean/Original.lean) shows that an error requires at least $n+1$ distinct composite centers. [Proof details and assumptions](../../lean/PROGRESS.md). An [analytic extension](../notes/local.md) estimates the arithmetic probability of this event.

Here are the numbers of **incorrect first radii out of 3,072 searches**. This retrospective replay uses the same two search caps as before. Missing hits and spurious hits inside the cap count as errors.

| Divisor exponent | No checks | One | Two | Three | Four | Five |
|---|---:|---:|---:|---:|---:|---:|
| 0.499 | 105 | 2 | 1 | 0 | 0 | 0 |
| 0.495 | 512 | 72 | 13 | 2 | 0 | 0 |
| 0.490 | 958 | 258 | 60 | 17 | 3 | 1 |
| 0.475 | 1,878 | 1,132 | 658 | 351 | 185 | 89 |

A cutoff of 0.499 tests divisors almost to the square root of each reading. That is a strong screen in its own right. Three extra inspections fixed the last error on this sample only. The looser cutoffs show why the distinction matters.

Run [budget.py](budget.py) with Python and SymPy from this directory. It rechecks the saved positions, reconstructs the failures and verifies the inequality at each budget. It does not repeat the original grid search. See [all nine cutoffs](budget.txt).
