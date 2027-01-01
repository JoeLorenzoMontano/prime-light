# Third window · fixed forecast

After seeing the two smaller windows, extend the test to $10^{12}<p\le10^{14}$ with the same 99 gap choices. This is a local time-ordered forecast, not a third-party preregistration. The formulas and cutoffs in [model.py](model.py) are fixed before counting this window. No empirical calibration. Record the linked model and forecasts as a separate Git commit.

The new contrast is the absolute number of starts with at least k prime values along a line. These are counts of **starting pairs**. They allow intervening primes, they can overlap, and a six-point example contributes at each shorter length.

| k | Expected count |
|---|---:|
| 2 | 4,748,200.141 |
| 3 | 416,992.566 |
| 4 | 31,153.609 |
| 5 | 1,784.055 |
| 6 | 53.909 |

The conditional rate ratio for the third value at gap 18 versus gap 36 is predicted to be 3.00, before any screening. Compare with the ordinary linear model prediction of 1.25. Report both overall and screened log scores as in [PLAN.md](PLAN.md). Present deviations in small counts without an assumption of independent trials. Check all six-prime lines against the compulsory remainder sequence 19, 13, 31, 31, 13, 19 modulo 42 and require both adjacent outside values to be multiples of 49. Report separately how many sequential triples or longer runs remain after accounting for intervening primes in this subsequence.
