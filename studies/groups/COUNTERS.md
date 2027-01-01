# How far can a counter roll over?

Each measurement in [the group experiment](UNIQUE.md) is a nonnegative integer. Suppose we store just the remainder of each reading on division by the same positive integer $M$. This is a counter with states $0,1,\ldots,M-1$. Which $M$ preserves the unique answer for every starting number?

| Weights | Slots | Totals | Largest possible binary total | Smallest sufficient modulus | Next modulus fails at start |
|---|---:|---:|---:|---:|---:|
| 13 | 35 | 23 | 240 | **17** | 18 at 13,489 |
| 7 | 28 | 22 | 24 | **7** | 8 at 3,121 |

Here a slot is the prime indicator at $a+60j$ for $a>7$ and $j$ starting at zero. We require uniqueness among **all binary words** of the same length. This is a minimum for these particular remainder measurements. It says nothing about the smallest possible data representation in general.

## Proof by finite calculation

The [verification program](counters.py) needs only Python and [the two original weight lists](unique.py). Run `python -B counters.py` here, with assertions enabled.

Let $x$ be the true prime word, $y$ any other binary word and $u=x-y$. If the remainders agree, and $d$ is the order of the filter, the last weight $w_d=1$ gives

$$
u_{i+d}\equiv -\sum_{j=0}^{d-1}w_j u_{i+j}\pmod M.
$$

For $M\ge3$ the three possible integer differences $-1,0,1$ have distinct residues. Each prefix therefore has at most one continuation. The all-zero prefix forces every difference to be zero. Try every other prefix of $d$ ternary digits, stopping on any impossible digit. There are 531,440 initial prefixes for 13 weights, and 728 for seven.

For the respective moduli 17 and 7, exactly 74 and 24 nonzero differences reach full length. The program checks that **each has a positive entry in every class of indices modulo 7**. A positive difference requires the true entry to be prime. But one entire class consists of multiples of 7 greater than 7. This rules out all survivors. The same upper bounds work for other positive step sizes coprime to 7.

A stronger fact falls out of the check. Every survivor has all its original integer weighted sums equal to zero. At these lengths reducing the totals modulo 17 or 7 introduces no new collisions even for *arbitrary* binary records. Some arbitrary records are already ambiguous before reduction.

## Why fewer states fail

For every row below, [the program](counters.py) includes a different binary word. It checks the actual primes by trial division, computes both vectors of totals, verifies they differ, and compares every remainder. Failure at a modulus implies failure at every divisor, which covers all smaller positive moduli.

| Weights | Failing modulus | Start |
|---|---:|---:|
| 13 | 10 and 15 | 7,733 |
| 13 | 11 | 111,569 |
| 13 | 12 | 107 |
| 13 | 13 | 29,419 |
| 13 | 14 | 29,239 |
| 13 | 16 | 2,591 |
| 13 | 18 | 13,489 |
| 7 | 5 | 38,657 |
| 7 | 6 | 2,813 |
| 7 | 8 | 3,121 |

Why can a larger counter perform worse? A difference of 18 vanishes modulo 18 and remains visible modulo 17. A larger modulus guarantees at least the previous information when it is a multiple of the smaller one. Adjacent moduli need not have this property.

These limits are a result of integer enumeration. The [Lean bit-vector checks](lean/README.md) separately establish sufficiency at 128 and 32. They do not establish minimality at 17 and 7. No historical priority is claimed.
