# Follow the middle pair

[Interactive experiment](../../../center.html) · [Previous grid study](../expansion/GEOMETRY.md) · [Search protocol](HUNT.md) · [Lean file](../lean/Center.lean)

Start with neighbors on the triangular grid whose squared distances are prime. Stretch both points away from the origin. Test all the points between the new endpoints, skipping the endpoints themselves. If every interior number is prime, keep the middle two points and repeat. A path like `75` means stretch by 7 and then by 5.

**The switch works in one direction.** We found a complete `75`. After a 5, every later 7 must fail. We also found three successive complete fivefold stretches. This study concerns the middle pair on this particular grid. The primes may have many ordinary primes between them. We make no claim of historical priority, a next-prime prediction, a physical realization or a result on the Riemann hypothesis.

## Certified examples

| Path | Smaller starting prime | Larger starting prime | New primes per round | Distinct primes including parents |
|---|---:|---:|---:|---:|
| 555 | 78,066,127,929,919 | 78,066,144,330,121 | 4, 4, 4 | 14 |
| 75 | 6,544,978,065,889 | 6,544,989,116,383 | 6, 4 | 12 |
| [77](../expansion/verify_central.py) | 479,851,425,045,829 | 479,851,549,472,803 | 6, 6 | 14 |

For `555`, a fourth 5 gives four composites. For `77`, a third 7 gives six composites. [verify_paths.py](verify_paths.py) recovers both new examples from coordinates, checks the recurrence and proves primality using factorizations of $n-1$ and Lucas witnesses. Its leaf primes are checked by trial division. Each fourth-round failure of `555` fails the base-2 Fermat test. The search selected these examples deliberately. They carry no information about the fraction of starting pairs that work.

## Why order matters

Use $N(a,b)=a^2+3b^2$, start at $X=(a,b)$, and step by $W=(3u,v)$ with $N(W)=12$. Assume $p=N(X)$ and $q=N(X+W)$ are primes above 7, $d=(q-p)/6\ge3$, and $t=|av-3bu|$. Then $4p=t^2+3(d-2)^2$. The [scale bound](../expansion/GEOMETRY.md) leaves only 5 and 7 as possible integer stretches above one for a fully prime interior.

After a stretch by $m$, the new left point is $X'=mX+(m-1)W/2$. Thus $2X'+W=m(2X+W)$. The step stays fixed and the doubled midpoint scales by $m$. In particular, $d,t$ each scale by $m$. Write $M$ for the product of all stretches so far, including the current one. Each new number is

$$
F_{M,k}=\frac{(Mt)^2+3(Md+2k)^2}{4},\qquad k=2-m,4-m,\ldots,m-2.
$$

At the start take $M=1$ and $k=\pm1$. At each round the middle values at $k=\pm1$ are $6Md$ apart. Equivalently, given the current parents $p,q$, the next interior numbers are $m^2p+mi(q-p-12)+12i^2$ for $1\le i<m$.

If any previous step used 5, then $5\mid M$. A 7 now includes both $k=\pm5$, so both squares in each numerator are multiples of 25. The denominator is coprime to 25. Those two numbers are composite. **Every successful path consists of some sevens followed by some fives**, allowing either count to be zero. This argument uses the middle edge. The [later proof](../branches/README.md) covers any choice of adjacent interior dots, including the case with only one forced multiple of 25.

**A single starting pair cannot continue forever.** Any infinite permitted path would eventually repeat one scale $m$. Let $p_*$ be the left prime when this constant tail starts. By Fermat's little theorem, $m^{p_*-1}\equiv1\pmod{p_*}$. The left middle value that many rounds later is a multiple of $p_*$ and strictly larger. So the path must end by then.

## Can every permitted path coexist to finite depth?

There is a precise result about small divisors. Fix any depth $L\ge1$ and include **all** the permitted paths through that depth, sharing the same starting pair. At depth $r$ the all-seven path contributes six conditions. Each of the $r$ other paths ends in a 5 and contributes four. Including the parents, there are

$$
N_L=2+\sum_{r=1}^{L}(6+4r)=2+8L+2L^2
$$

distinct quadratic polynomials to make prime. The cumulative product $M=7^a5^b$ uniquely identifies a permitted path. Equal products with different offsets give different polynomials since $Md+2k>0$. To construct a family with **no fixed prime divisor of their product**, set

$$
d=\prod_{7\le\ell\le2N_L,\;\ell\ {\rm prime}}\ell,\qquad t=6x+1.
$$

These odd parameters give integer quadratics in $x$. They can be realized on the grid. Choose $s=\pm t$ with $s\equiv d-2\bmod4$ and take $X=((3(d-2)+s)/4,(d-2-s)/4)$, $W=(3,1)$. Reflection of either axis preserves all norms.

* At 2 and 3 every value is 1 modulo 6. This follows from odd squares modulo 8 and $3\nmid Mt$.
* At 5 choose $t\ne0\bmod5$. For $5\nmid M$ use that $-3$ is a nonsquare modulo 5. Otherwise the last scale is 5, so $k=\pm1,\pm3$ and $F_{M,k}\equiv3k^2\ne0\bmod5$.
* At each prime $7\le\ell\le2N_L$ choose $t=0\bmod\ell$. Now $F_{M,k}\equiv3k^2\bmod\ell$ and $0<|k|\le5$.
* At a larger prime each polynomial has nonzero leading coefficient $9M^2$ modulo that prime and excludes at most two residues of $x$. Fewer than all residues are excluded.

The Chinese remainder theorem combines any finite collection of these tests. This proves local admissibility at every fixed finite depth, including simultaneous branches. [verify_tree.py](verify_tree.py) checks the construction through depth 10.

**Conditional consequence.** Each polynomial has positive leading coefficient and negative discriminant. It is primitive by the no-fixed-divisor result and irreducible over the rationals. [Schinzel’s Hypothesis H](https://t5k.org/glossary/page.php?sort=HypothesisH) would therefore imply simultaneous prime values for every finite depth, with infinitely many choices of starting pair at each depth. For infinitude one can first restrict $x$ to a progression avoiding any finite list of small prime divisors, then apply the conjecture again. Hypothesis H is unproved. We have no proof of arbitrarily long prime paths.

## A finite exclusion for three sevens

For `777` we need 20 primes. We searched $3\le d\le10^8$ and $1\le t\le10^8$ with $p$ integral and $p\equiv1\bmod6$. Every eligible starting pair with $p\le2{,}500{,}000{,}000{,}000{,}000$ is inside this box, by the formula for $4p$. **No complete path occurred.** This is a reproducible computational exclusion within the bound. Larger starts are open.

| Screen | Parameter pairs left |
|---|---:|
| Integrality and remainder 1 modulo 6 | 2,499,999,950,000,000 |
| Both parameters divisible by 13 | 14,792,899,309,665 |
| Combined small-prime screen through 7 plus 13 and 19 | 819,551,186,472 |
| Additional split primes through 199 | 32,030,084 |
| All primes through 997 | 176,091 |
| Both parents prime among these survivors | 21,550 |
| All 20 prime | 0 |

The early counts include composite parents. All 449 small cases with $p\le997$ were checked separately for proper divisors to avoid rejecting a prime equal to a screen divisor. The complete run was repeated with identical sorted results. See [protocol](HUNT.md) and [stored histograms and digest](hunt.json).

## Lower bounds on the starting gap for sevens alone

For depth $L$, there are $2+6L$ positions. At a prime $\ell>7$ with $\ell\equiv1\bmod3$, take $c^2=-1/3\bmod\ell$ and $z_\pm=(d\pm ct)/2$. Then

$$
F_{M,k}\equiv3(Mz_++k)(Mz_-+k)\pmod\ell .
$$

Delete each $-k/M$ from the residues to get $S$. Some $t$ avoids this divisor exactly when $d\in S+S$, since the two projections sum to $d$ and any such pair determines $t$. At 13, using only the interiors for three successive sevens, the sets shrink from $\{0,\pm1,\pm4,\pm5\}$ to $\{0,\pm5\}$ to $\{0\}$. Each interior exceeds 13. Thus **13 divides both parameters**, the gap is divisible by 78 and the parents are both 55 modulo 78. The sumsets for 19, 31 and 37 impose no further restriction at depth three.

At primes congruent to 2 modulo 3 above 3, nonzero $t$ works for these powers of 7. At 7 all interiors survive and the parents remove at most four residues. At 2 and 3 use $3\nmid t$, odd $t$ for odd $d$ and $t\equiv d\bmod4$ otherwise. Above $2(2+6L)$ the two-root bound suffices. These checks determine exactly which gaps are locally admissible.

| Sevenfold rounds | 1–2 | 3–5 | 6 | 7 | 8 | 9 |
|---|---:|---:|---:|---:|---:|---:|
| Smallest locally admissible gap | 18 | 78 | 390 | 2,028 | 19,344 | 89,466 |

[verify_gaps.py](verify_gaps.py) checks the projected tests by direct enumeration through depth 9 and computes the minima through depth 30. It also treats possible small-prime equality exceptions separately through 30. These are lower bounds for actual chains. We do not claim that prime examples attain the minima.

## Reproduction

From this directory, with Python 3.9+ and Node 18+ for the basic checks, run

```sh
python -B verify_paths.py
python -B verify_tree.py
python -B verify_gaps.py
node check.js
lean -DwarningAsError=true ../lean/Center.lean
```

Lean 4.19 with Std checks the central identities and selected divisibility implications. The certificates, search and general local construction are separate. Use [HUNT.md](HUNT.md) to reproduce the complete `777` exclusion.

The optional [guided search](hunt.cpp) ranks selected odd $d$ by their small-prime survival fractions, screens selected odd $t$, and uses GMP probable-prime tests for leads. For paths starting in 7 we restricted $d$ to multiples of 13 as a search choice. This is not required for `75`. A partial `755` search gave no example and supports no exclusion. Search order and first result can vary with thread scheduling. Use the fixed certificates above for deterministic replication.

```sh
g++ -O3 -std=c++17 -march=native -fopenmp hunt.cpp -lgmp -o hunt
OMP_NUM_THREADS=3 ./hunt 555
OMP_NUM_THREADS=2 ./hunt 75
```
