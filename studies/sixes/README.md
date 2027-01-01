# When six equally spaced primes make a reading ambiguous

Consider the [two overlapping measurements](../groups/UNIQUE.md) **one reading short** of their worst-case guarantees. The 13 weights give 22 totals for 34 slots. The seven weights give 21 totals for 27 slots. Mark the primes in the progression $a,a+60,a+120,\ldots$ starting at any integer $a>7$.

An ambiguity requires **six primes in arithmetic progression in a specific place**, plus a completely composite class that can exchange roles with those primes. This exact criterion follows from the [period argument](../groups/PERIODS.md). It explains a failure of reconstruction. It does not locate such primes without arithmetic input.

## Exact criterion

Write $m=5$ for 13 weights and $m=4$ for seven. We have $7m-1$ slots indexed from 0 to $7m-2$. A *run* means that all six numbers

$$
a+60(m-1)+60mj,\qquad j=0,\ldots,5
$$

are prime. Other primes can lie between them. For each $c=0,\ldots,m-2$ call class $c$ empty if every number $a+60(c+mj)$ for $j=0,\ldots,6$ is composite. Let $e$ be the number of empty classes.

**The number of compatible binary words is $1+e$ for a run and exactly 1 otherwise.** Competing words need only fit the weighted totals. They do not have to respect the known divisibility constraints.

To prove this, the possible periods from the hand proof are 3 and 4 for $m=4$, with 5 added for $m=5$. Every class modulo a smaller listed period contains at least seven positions in this record. Each such class includes a multiple of 7 because its step is coprime to 7. The same is true of all classes modulo $m$ except the last, which has just six positions. Thus the only possible all-prime class is exactly the run above. It can exchange with any one empty class, giving the count claimed. Also, on a run the next slot $a+60(7m-1)$ must be divisible by 7, since seven consecutive terms in that class cover all residues. Equivalently $7\mid a+360$. The extra reading always resolves the ambiguity.

## A billion-start scan

The [segmented sieve](count.py) checked all 999,999,993 integer starts $8\le a\le10^9$ for each filter, including complete windows extending beyond the upper limit. These are checks using known prime labels. We did not simulate waves to a billion.

| m | Spacing | Six-prime runs | Ambiguous runs | 1 fit | 2 fits | 3 fits | 4 fits | 5 fits |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 4 | 240 | 2,503 | 1,499 | 1,004 | 1,105 | 363 | 31 | 0 |
| 5 | 300 | 2,517 | 1,763 | 754 | 1,080 | 553 | 120 | 10 |

The fit columns count runs only. Every start without the specified run is unique by the proof. The first four-way case starts at **13,938,803**. The first five-way case starts at **42,843,553**. Its six primes begin at 42,843,793 and continue in steps of 300. Starting at 347 gives a six-prime run with spacing 300 and just one fit, demonstrating why the empty-class condition matters.

[Counts at each power of ten](summary.csv) · [All 5,020 run records](runs.csv). In the latter file, bit $c$ of `empty_mask` is 1 for an empty class $c$, with class 0 the least significant bit. The first column identifies the filter. Starts refer to the record, not the first prime.

## Application of the upper-bound sieve

Let $R_m(X)$ count runs up to start $X$, and $A_m(X)$ count ambiguous starts. Then, unconditionally,

$$
0\le R_m(X)-A_m(X)\ll_m \frac{X}{(\log X)^{m+5}}.
$$

Here is the more general argument. Let $N_{m,k}(X)$ count runs where exactly $k$ of the other $m-1$ classes contain at least one prime. Those runs have $m-k$ compatible words. The event “at least $k$” is a union over sets $H$ of $6+k$ distinct shifts. Retain the six required shifts. Choose $k$ other classes, and one slot in each, omitting the slot with index 6 modulo 7 because it is forced composite. There are $\binom{m-1}{k}6^k$ sets in this family $\mathcal H_{m,k}$.

Each set is admissible, meaning there is no prime modulus for which the shifts occupy every residue. All shifts are multiples of 60, one residue is absent modulo 7, and every larger prime exceeds $6+k\le10$. Let $\pi_H(X)$ count the starts from 8 to $X$ where all $a+h$, $h\in H$, are prime. The standard upper-bound sieve gives $\pi_H(X)\ll_H X/(\log X)^{|H|}$ for each fixed admissible set. See Kevin Ford, [*Sieve Methods*, Theorem 2.5, p. 19](https://ford126.web.illinois.edu/sieve2023.pdf#page=19). If a set is inadmissible only finitely many starts are possible, since a prime term must equal the obstructing modulus.

Any intersection of two distinct events requires at least $7+k$ distinct primes. So does having more than $k$ other occupied classes. The finite union bound and the first two terms of inclusion-exclusion give

$$
N_{m,k}(X)=\sum_{H\in\mathcal H_{m,k}}\pi_H(X)
+O_m\left(\frac{X}{(\log X)^{7+k}}\right)
\ll_m \frac{X}{(\log X)^{6+k}}.
$$

In particular $R_m-A_m=N_{m,m-1}$. This is an **absolute** bound. It supplies no lower bound for $R_m$, so it cannot alone establish a limiting proportion of ambiguous runs.

## Conditional predictions

Assuming the Hardy–Littlewood prime tuples conjecture for these fixed sets, one would have

$$
N_{m,k}(X)\sim C_{m,k}\frac{X}{(\log X)^{6+k}},\qquad
C_{m,k}=\sum_{H\in\mathcal H_{m,k}}\prod_p
\frac{1-\nu_p(H)/p}{(1-1/p)^{6+k}},
$$

where $\nu_p(H)$ counts distinct residues of $H$ modulo $p$. See [Tao's discussion of tuple estimates](https://terrytao.wordpress.com/2013/11/22/polymath8b-ii-optimising-the-variational-problem-and-the-sieve/). The conjecture would imply that almost all runs eventually have the maximum number of fits. The finite scan gives only 31 of 2,503 and 10 of 2,517 at that maximum.

At fixed $k$, every local factor for $p>31$ is shared. Indeed differences of shifts are 60 times nonzero integers of magnitude at most 33. The common infinite tail cancels in ratios, so [constants.py](constants.py) computes the following exact ratios of the proposed leading constants using rational arithmetic.

| Other occupied classes $k$ | $C_{5,k}/C_{4,k}$ | Approximate |
|---:|---:|---:|
| 0 | 1 | 1.0000 |
| 1 | 620104 / 464343 | 1.3354 |
| 2 | 215207558 / 106216369 | 2.0261 |
| 3 | 1540487029 / 372725320 | 4.1330 |

For $k=0$ the two spacings have the same prime divisors, hence the same local factors even at small primes. None of these ratios asserts a proven asymptotic for primes. This study applies established sieve results and makes no claim of priority for the particular reconstruction criterion.

## Reproduction

Use Python 3.10 or later and NumPy from this directory. The quick audit checks selected examples and a small sieve. The default audit independently checks all run records by trial division, reconstructs every possible binary fit from the totals alone, and repeats that check with one more reading. It includes control starts outside the run list. The full audit also repeats the billion-start scan with different block boundaries.

```sh
python -B verify.py --quick
python -B verify.py
python -B verify.py --full
python -B count.py --limit 1000000000 --out out
python -B constants.py
```

The scan and the full audit each use a few million sieve entries at a time. The files in `out` can be compared directly with the archived CSVs. The finite scan and decoder tests are separate from the proof and the conditional predictions.
