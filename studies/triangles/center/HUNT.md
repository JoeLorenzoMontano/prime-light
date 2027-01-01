# Three central sevenfold expansions

The finite search covers integer parameters 3 ≤ d ≤ 100,000,000 and 1 ≤ t ≤ 100,000,000. Keep combinations for which the starting norm p is integral and 1 modulo 6. The first row contains two numbers, then each of three rounds contributes six. In round r let m = 7^r. Four times each number is

$$
(mt)^2+3(md+2k)^2
$$

in increasing order for k = −1, 1 at r = 0 and k = −5, −3, −1, 1, 3, 5 at r = 1, 2, 3. This follows by keeping the middle pair after each expansion. The midpoint multiplies by 7 each time while the difference vector of the middle edge stays fixed.

The search box covers every such starting pair with p ≤ 2,500,000,000,000,000 since 4p = t² + 3(d−2)². The range for p is a consequence of the box, not an additional selection criterion. Counts of admissible parameters include possible composite parents.

## Reproduction

Use Python 3.12 with SymPy and a 64-bit Linux g++ toolchain with OpenMP and the GMP development library. Run from this directory with assertions enabled.

```sh
python -B audit.py
OMP_NUM_THREADS=4 python -B audit.py --full
```

The short test enumerates congruence counts, checks all 449 admissible parameters with p ≤ 997 for proper divisors and compares a narrow strip of the sieve directly against independent Python calculations. The full test also regenerates the complete search and compares the digest and histograms in [hunt.json](hunt.json).

* [search.cpp](search.cpp) forces d and t to be 0 modulo 13, applies congruences modulo 2, 3, 5, 7, 13 and 19 together, then intersects bit masks for split primes from 31 through 199. A final pass covers all primes through 997. The sieve may remove prime values equal to a tested divisor. Those tiny cases are covered by the separate proper-divisor check. Every survivor goes to the next program regardless of its preliminary probable-prime score.
* [check.cpp](check.cpp) reconstructs the twenty values using the middle-edge recurrence. It grades them by the first twelve prime bases of Miller–Rabin below 1.2 × 10²¹, inside the [Sorenson–Webster bound, Theorem 1.1](https://arxiv.org/pdf/1509.00864#page=2). Exact integer arithmetic uses 128-bit intermediates and GMP.
* [audit.py](audit.py) sorts the resulting (d, t, mask) triples. The digest uses their decimal spellings, one space between fields and one newline after each triple. Bit zero of the mask refers to the first parent. Bits 1 through 19 follow in row order. The prefix is the number of slots before the first composite. The two histograms count exact totals, including zero, and exact prefix lengths.

The only exhaustive primality target here is a complete twenty-prime chain. Histogram maxima apply just to rows surviving every small-prime test through 997. A parameter discarded by one test could still have nineteen prime slots. Even a complete negative search in this box says nothing definitive about larger parameters.
