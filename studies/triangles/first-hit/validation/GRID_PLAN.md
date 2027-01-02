# Do exact grid counts improve two-prime predictions?

The continuous approximation counted too few successes for two readings in the [2,304-scale study](PLAN.md). The small boxes suggest counting integer points explicitly. This follow-up is separate from the original test and was motivated by its outcomes. It tests a finite-size correction only.

Use the [fixed generator and scorer](grid_trial.py) with Python 3.12 and seed 20270101803. Sample 1,024 distinct prime scales in each of four new bands with $j=13,17,21,25$, using the original positive-coordinate design in $4^j<h\le4^{j+1}$. These bands are disjoint from both previous distribution studies. Use the four integer cutoffs from each corresponding earlier group in order of scale. They need not approximate the new medians. Keep every group.

Compare these [predictions](grid_forecast.csv) at all 16 fixed cutoffs. Each predicts the number of scales with at least one start giving two distinct primes as defined in the [study](../README.md).

* **Continuous** uses the original 32-node integrated model.
* **Parity and 3** replaces the area divided by three with the exact number of sites that have $a+b$ even and $3\nmid a$. Its intensity is this count times $3C_2/\log^2(3h)$.
* **Local** additionally weights the sites by the local correction in [grid.py](grid.py).

The primary question is whether **parity and 3** gives a smaller mean absolute error than **continuous**, weighting all 16 counts equally. Report all three errors. The local modification is exploratory. No thresholds or coefficients will be adjusted. Comparisons reuse scales within a band and need not be independent. The score is descriptive.

Run the forecast first, then measure only after the inputs are committed. The measurement loops over integer starts without using the grid rules to exclude any potential earlier hit. It uses exact integer arithmetic and SymPy isprime below $2^{64}$. The original forecast and its failure remain part of the record.
