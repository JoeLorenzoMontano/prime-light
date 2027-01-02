# How far must we search for two complete stretches?

For each of the 2,556 primes $h\le50000$ with $h\equiv1\pmod 6$, we fixed the positive representation $h=c^2+3d^2$ and searched integer midpoints $(a,b)$ with $a>0$. We measured radius by $\max(a,|b|)$. The ten values are

$$
(ma-3kd)^2+3(mb+kc)^2
$$

at $(m,k)=(1,\pm1)$ and $m=5,25$ with $k=\pm1,\pm3$. We require all ten to be distinct primes above 7 and different from $h$. Both stretches use the central pair. Increasing order along a row is optional. The choice of sign $a>0$ keeps one representative of $(a,b)$ and $(-a,-b)$, which give the same values in reversed order. At $a=0$ the parent norms are divisible by 3.

**Every eligible scale through 50,000 has a start within radius 390,866.** Lean 4.19.0 verified these 2,556 positive witnesses using `native_decide` in [RevisedTen.lean](../lean/RevisedTen.lean). This is a finite existence theorem. The reported first radii also rely on exhaustive searches of smaller boxes.

**Why the numbers changed.** Beyond radius 3,360 an earlier screen rejected some primes when the final allowed square reached $-1$ modulo the candidate. The corrected code tests the final value. For example, at $h=3343$ a start at $(21854,53116)$ lowers the earlier radius of 591,745 to 53,116. All earlier witnesses remain valid. The correction lowered 293 radii in the first table and 942 in the second.

| Scales | Count | Smallest first radius | Median | Largest first radius |
|---|---:|---:|---:|---:|
| [13 through 10,000](fives/revised/base.txt) | 610 | 70 | 60,389 | 390,866 |
| [Above 10,000 through 50,000](fives/revised/fresh.txt) | 1,945 | 28 | 61,250 | 367,997 |
| Combined, including 7 | 2,556 | 28 | 61,145 | 390,866 |

Each row in the linked data files gives $h,a,b,c,d$ and stores one witness in case of a tie. The first table also appears in [minima.txt](minima.txt). The separate scale-7 witness is $(a,b,c,d)=(1340,100,2,1)$. The largest first radius occurs at $h=6637$ with $(a,b)=(384944,-390866)$. Among the additional scales the largest occurs at $h=16633$ with $(a,b)=(194719,367997)$.

| Radius at most | 13 through 10,000 | Above 10,000 through 50,000 | All, including 7 |
|---:|---:|---:|---:|
| 3,360 | 23 | 63 | 87 |
| 6,720 | 36 | 113 | 150 |
| 13,440 | 79 | 227 | 307 |
| 26,880 | 146 | 462 | 609 |
| 53,760 | 270 | 857 | 1,128 |
| 107,520 | 457 | 1,479 | 1,937 |
| 215,040 | 585 | 1,884 | 2,470 |
| 367,997 | 608 | 1,945 | 2,554 |
| 375,718 | 609 | 1,945 | 2,555 |
| 390,866 | 610 | 1,945 | 2,556 |

## What establishes a minimum?

[verify.cpp](verify.cpp) independently checks the **positive witnesses** for $h>7$. It starts at the two parent norms and uses the recurrence $5(5-j)p+5jq-12hj(5-j)$ for positions $j=1,2,3,4$ in each stretch. It tests primality by trial division through the square root using sieved primes. The largest of the 25,550 readings is 379,080,066,772,399.

For $h=7$, [seven.py](fives/seven.py) uses the [separate residue test](../lean/SevenFilter.lean) and finds just the reported start through radius 1,340. For $h>7$ the search has two parts.

1. [scales.cpp](scales.cpp) reproduces the original two-round list through radius 3,360 in [scales.js](../../../scales.js). [seeds.py](seeds.py) takes the smallest radius when present. [seed.cpp](fives/seed.cpp) searches the same box for each additional scale.
2. For the remaining scales [minimum.cpp](minimum.cpp) grows square search regions, omitting the square already covered. After a provisional success it checks every smaller unexamined radius in the current region. A probable-prime test can let a composite survive. A spurious hit that survives to the final output would fail the separate exact check. Every reported witness passed that check.

Outside the initial box every norm exceeds 1,000. Indeed, in the complex plane let $Z=a+b\sqrt{-3}$ and $H=c+d\sqrt{-3}$. Then $|Z|>3360$ and $|H|\le\sqrt{50000}<224$, so $|mZ+k\sqrt{-3}H|>3360-672\sqrt3$. Consequently no sieving prime below 1,000 can itself be an intended prime value there.

An independent [tiled search](fives/check_radius.cpp) tests a specified scale above 7 and radius using direct residue tables, a separate small box for potential exceptions, a base-2 Fermat rejection and exact trial division for acceptance. For every one of the 2,555 scales above 7 the separate program found no start at any smaller radius. The [cross-check](fives/crosscheck.py) also reproduced the first hit at eight selected scales, including the largest in each range.

### How the search skips candidates

* Modulo 2 all ten values must be odd, so $a,b$ have the same parity. Modulo 3 we need $3\nmid a$.
* At 7 the two roots $t=\pm2$ of $t^2=-3$ split each norm into two linear factors. For $h>7$, $h$ is a unit modulo 7, and so is each $t(c+td)$. The first six offsets $k/m$ comprise every nonzero residue modulo 7. To keep all six factors nonzero we therefore need $a+tb=0$ for each root, forcing $7\mid a,b$.
* Write $(a,b)=(7x,7y)$. For each prime $13\le p<1000$ with $p\equiv1\pmod 6$ and each root $t^2=-3\pmod p$, a factor vanishes exactly when
  $x+ty=k(3d-tc)/(7m)\pmod p$.
  This uses no division by $h$, so it also works when $p=h$.
* The search groups the allowed residues of $x$ for each $y$ modulo $W=2\cdot3\cdot13\cdot19$. A 64-bit mask represents consecutive candidates spaced by $W$ horizontally. Bit intersections apply primes 31 through 151, then the larger sieving primes are tested on the survivors. The final filters compute the actual norms, reject ties, and test bases 2, 3 and 5. The search uses signed 64-bit norm arithmetic and unsigned 128-bit products for modular powers.

## Replay

Run from this directory with Python 3 and a C++17 compiler supporting OpenMP and unsigned 128-bit integers.

~~~sh
g++ -O3 -std=c++17 scales.cpp -o /tmp/scales
/tmp/scales < ../../../scales.js
python3 seeds.py < ../../../scales.js > /tmp/seeds
g++ -O3 -std=c++17 -fopenmp minimum.cpp -o /tmp/minimum
OMP_NUM_THREADS=5 /tmp/minimum < /tmp/seeds | sort -n > /tmp/minima
cmp /tmp/minima minima.txt
cmp minima.txt fives/revised/base.txt
g++ -O3 -std=c++17 fives/seed.cpp -o /tmp/fresh-seed
/tmp/fresh-seed > /tmp/fresh-seeds
OMP_NUM_THREADS=5 /tmp/minimum < /tmp/fresh-seeds | sort -n > /tmp/fresh-minima
cmp /tmp/fresh-minima fives/revised/fresh.txt
g++ -O3 -std=c++17 verify.cpp -o /tmp/verify-minima
/tmp/verify-minima < minima.txt
/tmp/verify-minima --fresh < fives/revised/fresh.txt
python3 fives/seven.py
g++ -O3 -std=c++17 fives/check_radius.cpp -o /tmp/check-radius
/tmp/check-radius 6637 390866
/tmp/check-radius 16633 367997
~~~
