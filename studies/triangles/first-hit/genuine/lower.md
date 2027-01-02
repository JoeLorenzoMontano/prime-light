# Lower confidence bounds for one finite prime population

This is an **exploratory calculation after the search**. It applies to the eligible scales remaining after the [fixed exclusions](forecast.py) in $(2^{36},2^{38}]$, at radius 215,519 only. Under ideal uniform sampling without replacement the procedure below gives simultaneous nominal 99% lower confidence bounds. Its mathematical coverage statement assumes the procedure is fixed before seeing a sample. The calculation here was added after inspection and uses a deterministic pseudorandom draw. Treat it as a sensitivity analysis.

| Population quantity per scale | Verified sample average | Lower confidence bound |
|---|---:|---:|
| Genuine starts | 2.30225 | 2.172 |
| Ordered pairs of genuine starts | 5.33301 | 4.713 |
| Fraction with a hit | 89.795% | 86.9% |

There is no Poisson or independence assumption on the prime pattern. The [Lean proof](../../lean/Genuine.lean) gives per-scale lower counts through the certified starts and their distinctness. Missing starts could only weaken the displayed lower bounds. No upper bound on clustering is obtained.

## Sampling model and proof

Uniform independent integer proposals for $c,d$ in the sampling rectangle, with rejection of ineligible, excluded and already selected steps, give uniform sampling without replacement. This uses the [unique positive representation](../notes/result.md) of each eligible prime, all of which lie in the rectangle. A seeded generator is a reproducible implementation of that model.

Let $Y$ be a nonnegative function of a scale, with population mean at most $t>0$. For a sample $Y_1,\ldots,Y_n$ without replacement and $0<w<1$, define

$$
 E_w(t)=\prod_{i=1}^n(1-w+wY_i/t).
$$

Its expectation is at most one. Indeed the average product over all distinct samples equals the average product over unordered subsets. For fixed sum of nonnegative factors this average is maximized when all are equal. Replacing the largest and smallest factor by their average preserves terms containing just one of them in aggregate and increases or preserves terms containing both. Repeated averaging converges to all equal factors because each step decreases the sum of squares by half the squared range. Here the mean factor is at most one.

Average $E_w$ over $w=2^{-1},\ldots,2^{-8}$. The average is nonincreasing in $t$. At any true positive population mean, the probability it reaches 300 is at most $1/300$ by Markov's inequality. Hence taking the largest grid point $t$ in steps of 0.001 reaching 300 gives a lower confidence bound, with zero as fallback. If the true mean is zero, every observation is zero. A union bound over the three quantities gives the joint 1% error bound. This calculation uses monotonicity in $t$ and needs no extra correction for the grid search. Monotonicity in every observation allows verified lower counts in place of full counts.

The [integer checker](lower.py) clears all denominators and tests both sides of the last grid step. [Output](lower.txt). This argument offers no lower bound for the population as $S\to\infty$.
