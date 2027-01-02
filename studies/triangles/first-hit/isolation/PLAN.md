# How many isolated candidates are real hits?

The previous [isolation check](../paired/norm.txt) started from verified hits. This study starts from the entire box, including candidates that later fail.

Use all 1,024 distinct scales in the draw from $4^{19}<h\le4^{20}$ with seed 20270101809, radius 252,000 and the ten original readings. Use the [generator](plan.py) in draw order. SHA-256 of its jobs output is `14c615c323fb63c17d7fad11a072a47668969d994e035fdbbf9982023e26a1fb`. The fifth field flags the first 64 scales. The [integrated forecast](forecast.txt) uses order 64 with order 32 for sensitivity.

1. At each cutoff 151 and 997 keep every start passing size, distinctness and step exclusion, rejecting readings divisible by primes through that cutoff unless the divisor equals the reading. Also run the more expensive cutoff 19 on the first 64 scales.
2. Count all surviving starts and those with no other surviving start of the same $a^2+3b^2$ in the full box. In each group count how many actually give ten primes. Use pooled counts for the conversion rates. Compare cutoffs on the common 64 as well.
3. Compare the number of genuine starts and scales with hits to the frozen forecast. Verify positive witnesses separately and cross-check candidate counts on a subset.

These are descriptive comparisons. No minimum conversion rate or advantage for isolated starts is assumed. A fixed cutoff and one band cannot test a limiting transition in slowly growing cutoffs.
