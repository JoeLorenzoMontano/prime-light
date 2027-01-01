# One prime, a complete row and the original Riemann tones

[Interactive lab](../../../frequencies.html) · [Predictions recorded before the sweeps](https://github.com/JoeLorenzoMontano/prime-light/commit/7d33217b6d500816f780872dc1115bd01a32b555) · [Earlier search](../branches/README.md) · [Lean](../lean/Channel.lean)

**The most useful result is geometric.** From one prime on this grid we can work backwards to the candidate row. We can count how often the position fits, and give an upper bound on how often multiple positions can be prime together. The frequency test addresses a different question. It measures which individual properties survive when we combine many dots into waves.

## 1. When does the rest of the row work?

A dot $(A,B)$ carries the squared length $A^2+3B^2$. Start from two neighboring dots. Stretch the pair by five and read the four interior values. A successful row needs six primes above 7, including distinct starting primes. A repeat uses the two middle interior dots. The [previous study](../branches/README.md) explains why only the middle can continue by five.

97, 937 and 218,287 all have remainder 27 modulo 35. The first cannot pass the geometric test that keeps all six values free of factors of 7. The second fits the position, but a sibling is $1,333=31\cdot43$. The last one gives the following complete row.

| Parents | Interior 1 | Interior 2 | Interior 3 | Interior 4 |
|---|---:|---:|---:|---:|
| 8,641 and 9,103 | 218,287 | 220,573 | 222,883 | 225,217 |

The [position proof](RAYS.md) counts one final dot at a time. For any fixed number $r\ge1$ of fivefold stretches, among primes congruent to 1 modulo 6, the limiting fraction with the right position to avoid divisibility by 7 throughout is

$$
\frac{1}{72\cdot25^{r-1}}.
$$

Every extra five divides the candidate fraction by 25. This follows from prime ideal equidistribution in ray classes. The weaker test using only the norm modulo $7\cdot5^r$ lets through $6\cdot5^{r-1}$ times as many in the limit.

**Check through one billion.** The cutoff applies to the selected final prime. Among the 25,422,712 primes $7<p\le10^9$ with $p\equiv1\bmod6$, the counts were

| Depth | Norm remainder | Position including 7 | Also avoid 5, 11, 13, 17, 19 | Entire path prime |
|---:|---:|---:|---:|---:|
| 1 | 2,119,097 | 353,429 | 54,490 | 228 |
| 2 | 424,028 | 14,063 | 541 | 0 |
| 3 | 84,769 | 546 | 12 | 0 |

[Data at four cutoffs](density.csv). The position test allows equal or composite parents. The next column applies divisibility checks to all dots, including the parents. The last column independently checks actual primality and distinct parents, allowing a prime equal to a sieve prime. The 228 dots form **57 rows**, with 218,287 the smallest participating interior prime. The zeros in the last column are specific to this cutoff. Complete paths at larger values are [already known](../center/README.md).

[density.py](density.py) generates prime dots from their positive coordinates and inverts the geometry. [forward.cpp](forward.cpp) enumerates starting parameters in the other direction and uses trial division. They agree on all 36 entries in the last three columns across four cutoffs. This is an exploratory follow-up to the planned row test.

**An upper bound for the harder question.** For any fixed path of fives and sevens, including off-center choices, requiring $k$ prime positions gives at most $O_{\rm path}(x/(\log x)^k)$ starting edges when a specified squared length is bounded by $x$. See the [sieve proof](BOUND.md). In particular, among primes passing the one-round position test, the proportion belonging to entirely prime rows tends to zero at least as fast as a constant times $1/(\log x)^5$. This has no explicit useful constant for a search at a billion. The proof does not require independent primality, RH or a prime-tuple conjecture.

**What remains.** The lower-bound problem is open here. Can we guarantee more prime values together in the same fixed row? A tractable intermediate target is to keep one specified prime and bound the number of prime factors of the remaining positions, counted with multiplicity. The [earlier scattered-prime argument](../branches/SCATTERED.md) relies on a preprint and allows composite parents. It does not guarantee any complete row. A larger search for four fives would address existence of a single example only. We make no historical priority claim for these applications of existing theory.

## 2. Where did the original frequencies go?

A tone is a zero height $t$. In a term $n^{-1/2-it}$ it sets the angular frequency in $\log n$. The whole rectangular grid contains the Riemann zeta function as a factor. Now mark each point that can occur inside *some* stretched edge. Both the parents and other dots can be composite. Give a marked dot weight $-1$, an unmarked dot $+1$, and skip multiples of the stretch in squared length. The contrast replaces the zeta factor with other Dirichlet L-functions.

[Algebraic derivation](PROOF.md). At 5 and 7 only, among prime scales at least five, the three inherited step directions cover precisely the nonsquare norm residues. This is why weighting by position works. The two signed factors are $L_5L_{-15}$ and $L_{-7}L_{21}$. The full grid has $\zeta L_{-3}$. All three also have the elementary factor $1+2\cdot4^{-s}$. On the critical line, after scaling squared lengths by the reciprocal cell area, the rectangle is the corresponding triangular transform multiplied by $2\sqrt2\cos(t\log2)/3$. The signed transform also uses the conductor multiplier $m^s$ for scale $m$. Indeed the completed pair of primitive quadratic L-functions of opposite parity has gamma factor proportional to $\Gamma(s)$ by duplication and scale $m\sqrt3/(2\pi)$. The rectangle adds the elementary cosine and doubles the length normalization.

[Coordinate sweep](sweep.py) builds signed counts directly from the three step vectors. It calls the [existing transform](../../lattice/spectra/geometry.py) with both numerical grids and reads no prime or zero tables. The transform evaluates the continued series through a differentiated theta kernel. That differentiation gives a common factor $s(s-1)$, which does not vanish on the sampled line. We match crossings one to one at tolerance $10^{-5}$ in $10<t<1420$.

| Grid | Crossings | Regular cosine crossings | Earlier comparison set recovered | Matches to 1,000 Riemann heights |
|---|---:|---:|---:|---:|
| Whole | 2,557 | 311 | 2,246 triangular | 1,000 |
| 5× signed | 3,279 | 311 | 1,360 earlier $L_5$ | 0 |
| 7× signed | 3,431 | 311 | 1,437 earlier $L_{-7}$ | 0 |

The Riemann matches are included in the triangular count. The two settings agreed to within $1.1\times10^{-9}$ in height and $5.5\times10^{-10}$ in the scores. An independent [high-precision check](precision.py) evaluated the unsigned transform at three Riemann heights and four additional cosine roots. The maximum absolute zero residual was below $2.31\times10^{-71}$. Agreement between grids does not certify completeness, rule out coincidences outside the window, identify a physical resonator or resolve RH.

## 3. What can be read from the signed tones?

After removing only the cosine crossings, use the earlier Hann score at each known grid prime $p>7$. A negative sign predicts that a dot fits a stretch. With $T=1420$ and positive measured heights $t$ the score is

$$
-\frac{2\pi\sqrt p}{T\log p}\sum_t(1-\cos(2\pi t/T))\cos(t\log p).
$$

[All results](results.json) report **errors**. The table below gives correct decisions. The two signed channels used 2,968 and 3,120 heights respectively.

| Largest prime allowed | Trials | 5× signed | 7× signed | Original tones for 5× | Original tones for 7× |
|---:|---:|---:|---:|---:|---:|
| 1,000 | 79 | 79 | 79 | 36 | 37 |
| 5,000 | 329 | 327 | 324 | 166 | 157 |
| 10,000 | 610 | 558 | 548 | 310 | 288 |

The first misses are 3,511 at 5× and 3,301 at 7×. Through 10,000, reversing the channels got 292 and 300 right. Always choosing the majority gave 308 and 312. In exploratory equal-count checks, the first 1,000 measured non-cosine heights per signed channel still got 79/79 at the small cutoff, falling to 465/610 and 475/610. Conversely, using as many ordinary zeta heights as the longer signed lists gave 299/610 and 307/610. These extra tests put $T$ at the last included height, so they match count but change bandwidth.

The rule was deliberately encoded in the grid weights. Recovering it demonstrates transmission of information. Eligibility can be checked more directly with remainders. The slider starts from known primes, and the result says nothing about identifying the next prime.

[Row checks](rows.py) confirmed the four residues $97,73,73,97\bmod210$ in successful 5× rows. In successful 7× rows exactly two or three of the six interiors can individually fit a 5× stretch. The checks included all local residue combinations, 141 earlier example rows and seven rounds of three longer examples. [Lean](../lean/Channel.lean) verifies the finite arithmetic behind those checks. The analytic and numerical results have separate arguments.

## 4. Why the peak at 1,225 disappears

The [scale-only control](CONTROLS.md) uses a different smooth filter. Both orders of the two stretches have identical phase at the product scale. The peak near $5^2\cdot7^2=1225$ was 2.280588443. Eight neighboring primes explain 2.280588078. The central number contributes zero. This statistic revealed no extra signal about order.

## Reproduction

Use Python 3.12 with the [project dependencies](../../../requirements.txt), C++17, Node and Lean 4.19.0. Run from this folder with assertions enabled.

```sh
python -B rows.py
python -B analyze.py
python -B controls.py
python -B precision.py
python -B density.py
python -B kernel.py
c++ -O3 -std=c++17 forward.cpp -o /tmp/prime-light-forward
/tmp/prime-light-forward < density.csv
node check.js
lean -DwarningAsError=true ../lean/Channel.lean
```

The full density run uses about 500 MB for its odd sieve. Use `python -B density.py --limit 1000000` for a small check. To export the six raw lists use `python -B sweep.py --output /tmp/prime-light-crossings`. The analysis recomputes them in memory. Use `--write` with analyze.py, controls.py or the full density.py only to regenerate their published outputs.
