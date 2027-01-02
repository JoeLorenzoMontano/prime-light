# Do the two halves meet at the same start?

**Fixed before searching.** Use the [seeded list](plan.py) of 4,096 distinct eligible prime steps in $2^{38}<h\le2^{40}$ at common radius 150,000, with the [recorded digest](locked.txt). The radius is scaled up from the [previous test](../columns/README.md) for the larger steps. Keep the original geometric exclusions and the same [cube-root screen](../isolation/near.inc) as before. No scale will be dropped.

For the [ten forms](../README.md#definition-and-conjecture), group positions by the sign of $r$. On each scale let $A$ count retained starts, $B$ those with all five negative positions prime, $C$ those with all five positive positions prime, and $X$ those satisfying both halves. A covered scale has $X>0$.

## Single primary comparison

Keep each five-position vector intact. Uniformly permute the positive vectors among the $A$ starts independently on each scale. This preserves all relationships within each half. The reference chance of coverage is $1-\binom{A-B}{C}/\binom{A}{C}$, including zero when $A=0$. Sum the observed coverage indicators over scales. Compare with the Poisson-binomial convolution of the reference probabilities, using twice the smaller inclusive tail capped at one, at the two-sided 0.05 level. This tests one aggregate statistic under artificial random matching.

## Descriptive comparisons

Also record hit and ordered-pair totals and the prediction from separate columns. Split each box into four groups using $bc-ad\ge0$ and $2\max(a,|b|)\le R$, retaining the same groups when shuffling halves within each group. This checks sensitivity to the geometry of the sign split. Compare against the earlier size-adjusted model. Record how the coverage difference decomposes into the two-half mean and the effect of multiple hits. These comparisons are exploratory.

Recompute all retained labels independently, check the first four boxes by separate enumeration, and verify positive witnesses with Lean. A finite match cannot prove the first-radius conjecture.
