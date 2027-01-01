# How far must we search for two complete stretches?

For each of the 610 primes $7<h\le10000$ that are $1\bmod 6$, we fixed the positive representation $h=c^2+3d^2$ and searched integer midpoints $(a,b)$ with $a>0$. We measured radius by $\max(a,|b|)$. The ten values are

$$
(ma-3kd)^2+3(mb+kc)^2
$$

at $(m,k)=(1,\pm1)$ and $m=5,25$ with $k=\pm1,\pm3$. We require all ten to be distinct primes above 7 and different from $h$. Both stretches use the central pair. Increasing order along a row is optional. The choice of sign $a>0$ keeps one representative of $(a,b)$ and $(-a,-b)$, which give the same values in reversed order. At $a=0$ the parent norms are divisible by 3.

All 610 scales succeeded. The computed first radii range from **70** for $h=2467$ to **591,745** for $h=3343$. The median is **110,166**. These are finite search results. They do not determine whether every larger eligible prime works.

| Radius at most | Scales with a hit |
|---:|---:|
| 3,360 | 23 |
| 6,720 | 31 |
| 13,440 | 52 |
| 26,880 | 94 |
| 53,760 | 168 |
| 107,520 | 297 |
| 215,040 | 507 |
| 430,080 | 600 |
| 591,745 | 610 |

For $h=613$ the first radius was 119,714, with $(a,b)=(119714,119378)$ and $(c,d)=(5,14)$. For $h=3343$ we found $(591745,336007)$ with $(34,27)$. Each line of [minima.txt](minima.txt) gives $h,a,b,c,d$. Ties need only one representative.

## What establishes a minimum?

[verify.cpp](verify.cpp) independently recomputes every scale and checks the **positive witnesses**. It starts at the two parent norms and uses the recurrence $5(5-j)p+5jq-12hj(5-j)$ for positions $j=1,2,3,4$ in each stretch. It tests primality by trial division through the square root using sieved primes. The largest of the 6,100 norms is 492,378,110,411,023.

The claim that no smaller radius works also relies on the search code. It has two parts.

1. [scales.cpp](scales.cpp) reproduces the full two-round list through radius 3,360 in [scales.js](../../../scales.js). [seeds.py](seeds.py) takes the smallest recorded radius when present.
2. For the remaining scales [minimum.cpp](minimum.cpp) grows square search regions, omitting the square already covered. After any provisional success it continues at **every smaller unexamined radius** in the current region, reducing the upper bound each time. Its negative tests are one-sided. A strong probable-prime test can let a composite survive, but a genuine prime always passes. A false positive could spoil the result only by becoming the reported witness or being superseded by a closer one. Every final witness passed the separate exact check.

For the second part every norm exceeds 1,000. Indeed, in the complex plane let $Z=a+b\sqrt{-3}$ and $H=c+d\sqrt{-3}$. Then $|Z|>3360$ and $|H|\le100$, so $|mZ+k\sqrt{-3}H|>3360-300\sqrt3$. Consequently a sieving prime below 1,000 cannot be an intended prime value in that part.

### How the search skips candidates

* Modulo 2 all ten values must be odd, so $a,b$ have the same parity. Modulo 3 we need $3\nmid a$.
* At 7 the two roots $t=\pm2$ of $t^2=-3$ split each norm into two linear factors. Since $h$ is a unit, so is each $t(c+td)$. The first six offsets $k/m$ comprise every nonzero residue modulo 7. To keep all six factors nonzero we therefore need $a+tb=0$ for each root, forcing $7\mid a,b$.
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
g++ -O3 -std=c++17 verify.cpp -o /tmp/verify-minima
/tmp/verify-minima < minima.txt
~~~
