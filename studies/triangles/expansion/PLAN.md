# Forward test · January 1, 2027

The [previous search](../occupancy/SCALE.md) started with six primes and shrank the line. Its sole prime pair was selected by the outcome. Here we reverse the sampling direction. This plan and numerical forecast go to GitHub before generating any new pairs. It is a time-ordered record, with no third-party preregistration.

## Inputs

Enumerate $d=3,\ldots,100$ and integers $20{,}000{,}000<t\le100{,}000{,}000$ with $p=(t^2+3(d-2)^2)/4$ integral and 1 modulo 6. Require $p$ and $q=p+6d$ prime. This starts above the old 100 trillion limit. The gap is bounded but intermediate primes are allowed. Count each $(d,t)$ once. For $m=7$ and $m=5$ test the interior positions in order

$$
R_i=m^2p+6mi(d-2)+12i^2,\quad i=1,\ldots,m-1.
$$

## Fixed forecasts and comparisons

* [model.py](model.py) and [forecast.json](forecast.json) contain the absolute predicted counts for both parent primes followed by at least k prime interiors from the left, starting with k=0. Primary endpoint is k=6 at 7×, secondary is k=4 at 5×. The model uses the [previous conjectural method](../occupancy/MATH.md) on the specified polynomials. There are no fitted parameters. The separate predictions for the 7× result group by $d\bmod13$. The classes 2, 6, 7 and 11 must yield zero. Full counts are small, so show the more frequent shorter prefixes too.
* Report the unconditional success fraction among parent pairs and the fraction after checking **all** interiors for divisors through 13, 31, 97, 997 and 9973. Screening only excludes known composites. These cuts are nested and selected from the same population. For comparison give a naive independent estimate using $3/\log R_i$ on each interior.
* To test the value of prime parents themselves, repeat the full-interior test for all permitted parameters including composite parents. At each cutoff compare pairs of primes with the other pairs passing the same divisor screen on both parents and interiors. Standardize the comparison by d using the prime-pair survivors as weights and show denominators. Control levels with few examples are descriptive only.
* Validate with a second implementation on small blocks and all full successes from prime parents. Show all such examples. Report joint successes as exploratory. Any separate existence search outside these 98 gap choices is exploratory and must never enter the forecast counts.

## Interpretation

We are forecasting frequencies of a special configuration. We will not infer any next-prime rule, physical mechanism, proof of Bateman–Horn or proof of novelty from close agreement.
