# Locked follow-up at 34% of the screened list

An [exploratory sweep](../rank/prefix.md) gave a larger fraction of searches with a first hit than a shuffle predicted near 34% of each list. We will use **one** directional test at 34% and one new sample with two strata.

## Sample and outcome

Use [plan.py](plan.py) to draw distinct prime scales, excluding the preceding 4,096 searches and 2,304 earlier validation scales. Use every sampled scale once. Use the same [ten readings](../README.md#definition-and-conjecture), [endpoint scanner](../isolation/pool.cpp) and [cube-root screen](../isolation/near.inc) as the original comparison. Require distinct readings greater than seven and different from the prime scale. Reject proper prime divisors through 997 or through the cube root of the individual reading. Retain all remaining points in the box, sorted by radius, then by $a$, then by $b$. A hit has all ten readings prime.

| Band $j$ with $4^j<h\le4^{j+1}$ | Scales | Radius | SHA-256 of job rows |
|---|---:|---:|---|
| 18 | 1,024 | 215,519 | 264aa55b14eeb70ba624666e56220353974d36226ee0f6fb4b3d9af683d3680c |
| 19 | 2,048 | 252,000 | ccaf5ca3bbb6226caaae1584e75d76ad03cce08580273b0b2967c8f4af429887 |

## Primary test

For each list, take the first $j_h=\lfloor17A_h/50\rfloor$ of its $A_h$ candidates. Let $T$ be the number of the 3,072 lists with a hit in this prefix. Given the number $x_h$ of genuine hits in the entire list, the chance under a uniform shuffle is

$$
 p_h=1-\binom{A_h-j_h}{x_h}/\binom{A_h}{x_h}.
$$

This is zero for a list with no hits. Independently shuffle within each list in the reference model. Compute the Poisson-binomial probability of **at least** the observed $T$ by convolution, including equality. Report the observed excess per search, and use a one-sided threshold of 0.05 for the pooled new sample only. There is no tuning, pooling with past observations, alternative threshold or early stopping in the primary test.

Also report descriptive results by band, by number of genuine hits, and the actual numbers of hits and occupied scales. Check individual labels and compare the first four boxes of each band with the alternate enumeration. The test only addresses uniform placement among these finite survivors. Its outcome alone cannot establish or refute a limiting law for the original grid.
