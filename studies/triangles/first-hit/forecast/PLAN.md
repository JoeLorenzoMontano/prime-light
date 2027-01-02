# A survival forecast with no rates fitted from the search

**Fixed before the search.** Use all [3,072 sampled scales](plan.py) with $2^{40}<h\le2^{42}$ and radius 190,000. The [record](locked.txt) includes a digest of all search inputs. Use the [same initial tests](../successive/PLAN.md) through 997 and the cube root of each reading, with the usual exclusions. Leave all ten positions unresolved. Use the same eight successive equal exponent intervals from $b_0=1/3$ to $b_8=1/2$. A composite fails when its least prime divisor first falls at or below the cutoff. Always drop failed rows.

## Primary comparison

Use the [free-norm reference](../notes/parity.md#2-a-reference-model-and-its-limits) with
$$
 F(b)=1+\log((1-b)/b),\qquad s_i=[F(b_i)/F(b_0)]^{10}.
$$
Condition on the pooled initial row count $A$. The model takes independent first-failure categories for those rows with probabilities $s_{i-1}-s_i$ for $1\le i\le8$, plus $s_8$ for completing all stages. Use the ordinary Pearson sum of squared count deviations divided by expected counts over these nine categories. Calculate the upper-tail probability by 199,999 multinomial simulations with NumPy default_rng seed 20270101233612. Add one to both the inclusive tail count and the replicate count. Use a single 0.05 test of this specified random model. No data fitting, stage selection, correction for the preliminary 997 test or adjustment of the reference after observing outcomes.

## Descriptive comparisons

On scale $h$ with $A_h$ initial rows, predict $s_8 A_h$ complete rows and coverage $1-(1-s_8)^{A_h}$. Record the error in mean coverage and its paired standard error across scales, along with the intermediate stage counts. As a separate forecast using no row counts at all, use the existing [size-adjusted model](../model.md) with 64 nodes per axis, recording the leading formula and alternative quadratures for comparison. Check the new retained labels independently, compare the first four boxes by a separate search and verify positive witnesses with Lean. The joint arithmetic law is open regardless of the test result.
