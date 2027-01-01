# Four fivefold stretches through a smaller parent of 22.5 quadrillion

**Computational result.** With two distinct prime parents above 7, no run of four complete fivefold stretches occurs with smaller parent at most **22,500,000,000,000,000**. This is nine times the [previous guaranteed cutoff](../HUNT.md). The bound concerns four successive fives. It says nothing about the existence of longer paths starting above this bound or about mixed stretches.

A separate result from this search is a 14-prime path starting at **9,509,457,761,628,793** and **9,509,458,410,315,013**. Its first three stretches succeed. All four values at the fourth stretch avoid every prime divisor through 997, yet all four are composite.

| Fourth interior | Proper divisor |
|---:|---:|
| 3,714,632,064,224,630,106,277 | 121,908,931 |
| 3,714,632,064,630,058,993,753 | 275,449 |
| 3,714,632,065,035,487,881,253 | 2,017 |
| 3,714,632,065,440,916,768,777 | 9,811 |

[certificate.py](certificate.py) checks the coordinates, the recurrence, the proper divisors and the 14 primality certificates. For each large prime candidate $n$, it recursively verifies a complete factorization of $n-1$ and a Lucas witness of order $n-1$ modulo every prime divisor of $n$. Such a divisor must be at least $n$. Small leaves use trial division. This path is distinct from the [earlier minimum](../../README.md). No claim about its rank is made.

## Coverage

The [edge rules](../../README.md) reduce four successive fives to keeping the middle pair. In the [same parameterization as before](../HUNT.md), take $d\ge3$, $t\ge1$ and $p=(t^2+3(d-2)^2)/4$ integral with $p\equiv1\bmod6$. The other parent is $p+6d$. For $p\le x$, necessarily $d\le2+\lfloor\sqrt{4x/3}\rfloor$ and $t\le\lfloor\sqrt{4x-3(d-2)^2}\rfloor$. We used these limits and omitted the entire previous square $d,t\le10^8$. The old result covers that square, including the exceptional very small inputs.

For the extension, $p>2.5\times10^{15}$, so every value is larger than every sieving prime. After applying the necessary conditions at 2, 3 and 7, [extend.cpp](extend.cpp) uses the previous wheel at 13 and 19 and bit masks for all split primes from 31 through 199. The remaining primes through 997 are checked separately. The code uses integer-corrected square roots and clips both ends of every interval. The two rows of the table count only pairs outside the previous square.

| Smaller parent $p$ | Maximum $d$ | After wheel and masks | After all primes through 997 | Still possible after Fermat |
|---|---:|---:|---:|---:|
| $p\le10^{16}$ | 115,470,055 | 107,668,482 | 911,654 | 0 |
| $10^{16}<p\le2.25\times10^{16}$ | 173,205,082 | 299,949,714 | 2,536,102 | 0 |

For each of the **3,447,756** survivors, the C++ program outputs $d,t$ and the zero-based index of the first value $n$ failing $2^{n-1}\equiv1\bmod n$. This is a sufficient proof of compositeness. No assumption about numbers passing this test enters the exclusion. All values are below $10^{22}$ and fit in 128-bit arithmetic. Modular powers use GMP. The calculation never relies on a deterministic Miller–Rabin threshold.

[audit_extension.py](audit_extension.py) rechecked **every** retained triple in Python using exact integers. The C++ witness calculation uses the parent recurrence. The Python replay independently computes each number as $((mt)^2+3(md+2k)^2)/4$ for the appropriate $m,k$. It checks the domain, uniqueness and first failed power. This verifies the witnesses independently. Coverage still depends on the compiled sieve. Direct gcd-based scans across six complete strips of $t$ independently check samples of its coverage.

[Part 1](part1.json) and [Part 2](part2.json) give the SHA-256 digest of sorted triples written as space-separated decimal integers, one triple per line with an LF terminator. The list `failed_at` counts the first failure in order, starting with the parents and then reading four interiors per round from smaller to larger. The list `longest` contains the triples with the most initial Fermat passes. The lists describe only the pairs passing all small-divisor checks. They cannot give an exhaustive count of shorter successful paths.

## Reproduce

Use a 64-bit Linux environment with Python 3.10+, g++ supporting C++17, OpenMP and the GMP development library. Run from this directory with assertions enabled. The full extension takes several minutes and the Python sort benefits from at least 1 GB of available RAM. The script extracts the unchanged precomputation routines from the sibling `../search.cpp` into a temporary header.

```sh
python -B certificate.py
python -B audit_extension.py
OMP_NUM_THREADS=6 python -B audit_extension.py --full
# Also replay the previous square with the dependencies in ../HUNT.md
OMP_NUM_THREADS=6 python -B ../audit.py --full
```
