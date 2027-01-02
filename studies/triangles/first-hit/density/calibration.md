# The shortfall is concentrated in additional starts

This is an exploratory analysis of the three rate studies after seeing all outcomes. Use each band's largest archived ten-prime cutoff and recompute the integrated forecasts with 64 nodes per axis throughout. Each prime scale appears once. This pooling and the diagnostic were chosen after the shortfall was seen. These results do not constitute a new preregistered test.

| Quantity | Observed | Model reference | Difference in reference SD |
|---|---:|---:|---:|
| Covered scales out of 10,496 | 8,901 | 8,896.24 | +0.13 |
| All successful starts | 19,925 | 20,336.64 | −2.89 |
| Additional starts given which scales are covered | 11,024 | 11,436.63 | −3.51 |

**The third row tests multiplicity separately.** Take independent Poisson counts $X_i$ with means $l_i$ and set $p_i=1-\exp(-l_i)$. Condition on the exact set of scales with positive counts. Each of those counts has conditional mean $m_i=l_i/p_i$ and variance $m_i(1-m_i\exp(-l_i))$, from dividing the first and second raw moments by $p_i$. The conditional distribution still factors across scales. Sum the means minus one and the variances over just the covered scales. The table reports the excess beyond one hit per covered scale. The [output](calibration.txt) instead adds back the fixed first hits when displaying both total and conditional counts, leaving the same discrepancy and standard deviation.

Ten of eleven bands had fewer starts than this conditional prediction. The first-hit conjecture concerns whether a box is empty. The independent Poisson model predicts more, including the number of successes inside occupied boxes. The observed mismatch in that extra prediction does not directly refute the first-hit law. Nor does a close pooled coverage total establish that law, since discrepancies between bands can cancel and the predictions here use the finite adjustment. A [later test](../paired/README.md#3-additional-successes-after-the-first) recorded this diagnostic during a new scan, before examining its counts. The deficit did not repeat.

## Two numerical checks on the forecast

* **Grid.** For each individual step, count points at which all ten readings avoid divisibility by 2, 3, 5, 7, 13 and 19. The expected count from continuous area times the complete-period survival fraction is $2R^2(1/49)(1/3)(23/25)(25/169)(81/361)$. The largest observed relative discrepancy from that expression is below 0.034%. Rescaling each intensity by its own exact-to-continuous ratio adds 0.51 expected starts to the total. This checks rounding of the unweighted small-prime screen. It does not bound every error in the weighted integral. A reading equal to a sieving prime is excluded here because this diagnostic concerns divisibility only.
* **Orientation.** Within each band subtract the intensity-weighted mean from $u_i=(c_i^2-3d_i^2)/h_i$. Pool $\sum u_i(X_i-l_i)$ divided by $\sqrt{\sum l_i u_i^2}$. The resulting reference score is −1.18. This checks one specified directional dependence in the residuals.

There is also a small rigorous bound on truncating the intensity product. At $p>500000$, write $Q=p$ or $p^2$ as appropriate. Each omitted logarithm, including multiplicity, has absolute value at most $90/(p^2(1-10/p))$ by expanding $\log(1-10/Q)-10\log(1-1/Q)$. Indeed $(10^n-10)/n\le45\cdot10^{n-2}$ for $n\ge2$. Summing even over all integers above 500,000 bounds the log discrepancy by $90/499990$, less than 0.019%. Every omitted factor decreases the intensity. This truncation alone cannot explain a percentage-scale shortfall.

From the density directory run with a C++17 compiler, NumPy and SymPy.

~~~bash
g++ -std=c++17 -O3 wheel.cpp -o /tmp/prime-light-wheel
python3 -B calibration.py /tmp/prime-light-wheel | cmp calibration.txt -
~~~
