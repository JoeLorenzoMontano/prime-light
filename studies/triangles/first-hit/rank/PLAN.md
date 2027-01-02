# Fixed follow-up at rank 231

In a retrospective comparison across three cutoffs and two samples, the largest absolute excursion of the cumulative first-hit discrepancy was +0.067191 at rank 231, for the cube-root screen in band 19. In [the exploratory simulations](results.txt) 868 of 20,000 replicates equaled or exceeded that magnitude somewhere on that curve. This selection used the data. We will test that direction and rank once on a separate sample.

Use all 2,048 fresh scales from [plan.py](plan.py), excluding the earlier 1,024 in the same band. The jobs output has SHA-256 `b766f8d5973f3ab81c0a7cf5939ec7f984fdd96351eb792caf481c2c097c2759`. Keep the [same scanner](../isolation/pool.cpp) in endpoint mode, radius 252,000 and the ten original readings. Require distinct readings greater than seven and different from the scale. Reject proper prime divisors through 997 or through the cube root of each reading, as in the exploratory sample. Recheck the prime and semiprime labels. Order starts by radius, then $a$, then $b$.

**One primary comparison.** On scale $h$ let $A_h$ be the number retained and $K_h$ the first genuine rank or infinity. Fix $r=231$, $p=(1+\log 2)^{-10}$ and compute

$$
 D=\frac1{2048}\sum_h \left(\mathbf1_{K_h\le r}-p\min(K_h,A_h,r)\right).
$$

Compare with independent geometric first hits of probability $p$ per trial, conditional on the actual caps $\min(A_h,r)$. Use 99,999 Monte Carlo replicates, NumPy PCG64 seed 231019, uniform draws in replicate-major order with scales in draw order, inverse geometric CDF. Count simulated $D$ at least as large as observed, including ties. Use the one-sided plus-one tail at the 5% threshold. This tests the specified finite comparison model only.

**Descriptive checks.** Record the number of covered scales by rank 231 and at the full cap, the total genuine hits, and the expected coverage under the model. Separately, condition on each scale's actual number $x$ of hits and ask how often a uniformly permuted list of $A$ labels would contain a hit by rank 231. The probability is $1-\binom{A-\min(A,231)}x/\binom Ax$. This separates a change of ordering from a change in overall conversion. These checks do not replace or combine with the primary test.

A positive result would be evidence of an early excess under this particular screen and finite model. A failure to replicate would leave the exploratory excursion unconfirmed. Neither result proves or refutes the limiting first-radius law.
