# Can the middle pair survive four fivefold stretches?

[The later extension](extension/README.md) uses this square as its starting point and raises the guaranteed smaller-parent cutoff to 22.5 quadrillion.

Take integer parameters $3\le d\le10^8$ and $1\le t\le10^8$. Keep combinations where the first value $p=(t^2+3(d-2)^2)/4$ is integral and 1 modulo 6. The other parent is $q=p+6d$. At each round stretch by five, require four prime values and keep the middle two for the next round. In round $r$ the values at offsets $k=-3,-1,1,3$ are

$$
F_{r,k}=\frac{(5^rt)^2+3(5^rd+2k)^2}{4}.
$$

At round zero use only $k=-1,1$. This gives 18 numbers. Every eligible pair with $p\le 2{,}500{,}000{,}000{,}000{,}000$ lies in the search box by the formula for $p$. Some larger pairs also lie inside it.

## Reproduce the search

From this directory use Python 3.12 with SymPy and a Linux 64-bit g++ toolchain with OpenMP and the GMP development library. Keep assertions enabled.

```sh
python -B audit.py
OMP_NUM_THREADS=4 python -B audit.py --full
```

* [audit.py](audit.py) directly counts the first screens by residue classes and checks all 449 cases with $p\le997$ separately for a proper divisor. This handles equality between a screened prime divisor and a value. Larger $p$ makes every number greater than 997. The short run also tests two strips against direct Python computations, including one covering the full range of $t$. The full run additionally repeats the 100-million square and compares the digest and histograms with [hunt.json](hunt.json).
* [search.cpp](search.cpp) uses the necessary $7\mid d,t$ condition, confirmed by the Python enumeration modulo 7. It constructs allowed residues modulo $4\cdot3\cdot7\cdot13\cdot19=20748$, then intersects bit masks for primes congruent to 1 modulo 3 from 31 through 199. Finally it rejects all additional small divisors through 997, including 5. At 5, the four interior offsets are all nonzero modulo 5, so only the two parents need checking. A multiple of 5 for $t$ can survive. The preliminary probable-prime score is diagnostic only. Every survivor goes to the independent grading stage.
* [check.cpp](check.cpp) independently generates each row from its current pair $p,q$ by $25p+5i(q-p-12)+12i^2$ at $i=1,2,3,4$. It uses all 12 prime bases through 37 for Miller–Rabin on numbers below $4\times 10^{21}$, within the deterministic [Sorenson–Webster bound, Theorem 1.1](https://arxiv.org/pdf/1509.00864#page=2). The two implementations use 128-bit intermediates and GMP.

The digest covers sorted triples of d, t and the bit mask, written as decimal integers with single spaces and one newline per triple. Bits 0 and 1 describe the parents. Bits 2 through 17 are the next values in round order. The prefix counts prime positions before the first composite. Histogram index i counts records with exactly i prime positions or exactly i prime prefix positions.

Only the complete 18-prime target is exhaustively tested. Histograms and records apply to candidates that pass all divisibility screens. A discarded pair might have 17 primes. The search gives no exclusion outside the specified box.
