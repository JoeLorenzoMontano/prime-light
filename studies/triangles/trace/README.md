# How a prime and its square are related in the four-wave count

[Interactive experiment](../../../residues.html) · [Test plan](PLAN.md) · [Summary table](summary.csv) · [Code](trace.py) · [Matched targets](../controls/README.md)

A strong phase response is common to many primes and composites in the same residue class. A smaller signed count carries a different kind of information. Once a prime is given, its count determines those of all its powers. A point on a circle gives the same prime reading. These are applications of classical number theory. We have no evidence of a new law for the locations of the primes.

## What is being counted?

Generate $T_k=k(k+1)/2$ for $k\ge0$ and mark $k$ if $3\mid 2k+1$. For $m=6r+1$, take all ordered quartets of these tones summing to $(m-1)/2=3r$. Exactly zero or three entries are marked, because each $T_k$ is its mark indicator modulo three. Denote those two counts by $N_0$ and $N_3$. Their sum is the divisor sum. Define the signed reading

$$
a(m)=N_0-2N_3 .
$$

For $m=5\bmod6$ every quartet has two marks. No quartet contributes to $N_0$ or $N_3$, so the reading is zero. Extend it by zero off the class $1\bmod 6$ to describe the modular form. The [Lean check](../lean/CANCELLATION.md) verifies the mark counts and the cancellation statement for the two phase rules. The following modular-form argument is separate.

| Prime $p$ | $N_0$ | $N_3$ | $a(p)$ | $p^2$ | Measured $a(p^2)$ |
|---:|---:|---:|---:|---:|---:|
| 7 | 4 | 4 | −4 | 49 | 9 |
| 13 | 10 | 4 | 2 | 169 | −9 |
| 19 | 16 | 4 | 8 | 361 | 45 |
| 37 | 22 | 16 | −10 | 1,369 | 63 |

## Why the square rule holds

The reflection argument in [PHASE.md, section 3](../PHASE.md) gives $a(6r+1)=[x^r]\prod_{j\ge1}(1-x^j)^4$. Hence, with $q=e^{2\pi i z}$,

$$
\sum_{m\ge1}a(m)q^m=q\prod_{j\ge1}(1-q^{6j})^4=\eta(6z)^4.
$$

This is the classical normalized weight-two newform of level 36 with trivial character and complex multiplication by $\mathbb Q(\sqrt{-3})$. See [Folsom and Ono](https://afolsom.people.amherst.edu/FolsomOnoSPTFinal.pdf#page=4). The [Hecke relations for eigenforms](https://wstein.org/msri06/stein/main.pdf#page=180) give, for $p\ge5$ prime and $j\ge2$,

$$
a(p^j)=a(p)a(p^{j-1})-p\,a(p^{j-2}),\qquad a(1)=1.
$$

Thus $a(p^2)=a(p)^2-p$. For 13 this means $2^2-13=-9$. For 5 the first reading is zero and the square reading is $-5$. This predicts a signed coefficient at a known prime power. It does not generate the next prime.

## A geometric interpretation

For $p=1\bmod6$ prime, write $p=A^2+3B^2$ with $B>0$ and $A=1\bmod3$. Then $a(p)=2A$. In the plane the point $(A,\sqrt3 B)$ lies on the upper semicircle of radius $\sqrt p$. After scaling to radius one, its horizontal coordinate is $a(p)/(2\sqrt p)$.

Here is a derivation of the sign. In the Eisenstein integers the rational prime $p\equiv1\bmod3$ splits into two conjugate prime factors. Unique factorization and the six units give twelve elements of norm $p$. In each orbit of six, exactly two opposite associates have integral coefficients in the basis $1,\sqrt{-3}$. Indeed the quotient modulo 2 is the field with four elements, the units map two-to-one to its nonzero elements and the integral-coordinate associates reduce to 1. Conjugation and negation now give the unique stated choice of $A,B$. They have opposite parities.

Euler's pentagonal series times Jacobi's cubic series in [PHASE.md](../PHASE.md) expresses the coefficient as the sum of
$(-1)^{(u-1)/6+(v-1)/2}v$ over $u^2+3v^2=4p$ with $u=1\bmod6$ and $v$ positive odd. These are the remaining half-integral associates $(u+v\sqrt{-3})/2$. Multiplication by $(1+\sqrt{-3})/2$ of the two conjugates $A\pm B\sqrt{-3}$ gives
$(u,v)=(A-3B,A+B),(A+3B,A-B)$. These two and their conjugates account for all odd pairs with the required sign of $u$ modulo 3. Negating $v$ leaves the weighted term unchanged. With the displayed signed values the exponent is $2(A-1)/3$ in both cases. Hence their sum is $2A$.

## Why the histogram has two high edges

Restrict to primes $p=1\bmod6$. The complex multiplication case of [Sato–Tate equidistribution](https://people.math.harvard.edu/~pspark/linnik.pdf) gives uniform limiting angles on $[0,\pi]$ on this split class. Their cosines have cumulative distribution $F(t)=1/2+\arcsin(t)/\pi$ for $-1\le t\le1$. Including all good primes would introduce a point mass at zero from the other class.

The fixed three-mode rule makes each marked tone positive and the others negative. Its four-sign sum is $-4$ or $2$. With $r_3=N_3/(p+1)$ and $h=a(p)/(p+1)$ the variance satisfies

$$
V_p=36 r_3(1-r_3)=8-4h-4h^2,\qquad
\frac{\sqrt p(8-V_p)}{8}=\frac{a(p)}{2\sqrt p}+O(p^{-1/2}).
$$

The error follows from $|a(p)|<2\sqrt p$. The scaled variance deviation therefore has the same limiting distribution. At finite size it can fall outside the unit interval in magnitude. This variance uses the fixed three-mode sign pattern. The separate 81-mode experiment uses a different rule.

## Numerical checks

| Interval | Primes $1\bmod6$ | Max CDF gap for scaled trace | Max CDF gap for scaled variance deviation | Same-class composites passing size check |
|---|---:|---:|---:|---:|
| 2–6,000,000 | 206,345 | 0.001319379 | 0.017281737 | 183,241 of 793,654 |
| 6,000,001–12,000,001 | 187,563 | 0.000879836 | 0.011601435 | 180,352 of 812,438 |
| Combined | 393,908 | 0.000902332 | 0.014577008 | 363,593 of 1,606,092 |

The final column checks $0<a(m)^2<4m$. Every prime in this class passes. Many composites do too. The CDF gap is the largest absolute difference over all thresholds, including both sides of jumps. The table shows fractions. The interactive chart multiplies them by 100 to give percentage points. The 20 histogram bins are for display. These deterministic comparisons carry no independent-sampling assumption or statistical significance claim.

The code computes the two counts using zero-padded Fourier convolution of length 8,388,608 before attaching prime labels. It checks rounding residuals and compares **all 2,000,001 signed scores** to a second calculation by integer convolution of Euler and Jacobi coefficients. This independently checks their difference. It checks the sum against the expected divisor sum at the split primes and at prime squares. It also checks every split-prime lattice reading, all 483 square recurrences with prime roots from 5 through 3,463, and 561 prime-power recurrences including those squares. Values outside $1\bmod6$ are zero by the support rule. The browser directly counts complementary pairs for both targets at each of 148 selectable primes.

Run `python -B trace.py` in this directory to reproduce [summary.csv](summary.csv). Add `--quick` for a smaller consistency check. From the repository root, `node studies/triangles/check_residues.js` tests the browser counters and the exported data.
