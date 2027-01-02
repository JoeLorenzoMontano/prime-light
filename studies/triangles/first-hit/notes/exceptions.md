# Two ten-prime starts can share seven primes

**Result.** The exceptional case in [the adjacent-start identity](correction.md#7-what-survives-for-genuine-primes) occurs. The examples below use genuine primes throughout. Each pair has 20 readings but only **13 distinct primes**. The proof of the finite examples uses a self-contained integer certificate. The density estimate in §3 is a mathematical draft for review.

## 1. The examples

Write $h=c^2+3d^2$ and take the starts $(a,0)$ and $(5a,0)$ at that scale. Each start gives ten distinct primes greater than seven, all different from $h$.

| $h$ | $c$ | $d$ | $a$ | Extra repeated prime |
|---:|---:|---:|---:|---:|
| 140,073,125,250,958,909 | 340,915,991 | 89,161,674 | 4,245,794 | 417,966,029,916,572,227 |
| 155,001,143,267,659,693 | 366,385,409 | 83,192,298 | 3,961,538 | 463,041,706,887,298,579 |

Six positions normally coincide between adjacent windows. In the combined list based at $(a,0)$, the first window also has the position $(m,r)=(1,1)$ and the second has $(125,1)$. The corresponding first coordinates are $a-3d$ and $125a-3d$. Here $d=21a$, so these are opposite numbers, $-62a$ and $62a$. The other coordinate in both cases is $c$. Thus the shared value is

$$
 (62a)^2+3c^2.
$$

The other twelve values are different from it and each other. This verifies a genuine exception to counting an adjacent pair as a fourteen-prime start. The earlier proof that $h\ge259{,}309$ is necessary stands unchanged. Neither example is claimed to be the smallest.

**Neither pair is the first hit.** In table order the starts $(442015,830795)$ and $(1315405,-1422897)$ also give ten primes. Their radii are 830,795 and 1,422,897 respectively, strictly below the corresponding $a$. These are upper bounds on first radii. The targeted search gives no estimate of the frequency of exceptions in a random sample.

## 2. How to verify

From the first-hit directory, with Python 3.10 or newer, run

~~~bash
python3 -I -B checks/check_exceptions.py
~~~

[Coordinates](../checks/exception_cases.csv) · [Integer certificate](../checks/prime_certificate.txt) · [Verifier](../checks/check_exceptions.py) · [Recorded output](../checks/check_exceptions.txt)

The search substituted $b=0$, $d=21a$ and examined multiples of 14 for $a$, discarding candidates by small prime congruences. The certificate suffices regardless of how the candidates were located. It covers both scale primes, both sets of thirteen and the twenty other primes from earlier starts.

Each certificate row supplies $n$, a witness $w$, and the full list of prime factors of $n-1$ with multiplicities. Start with the known prime 2. Require every listed factor to have been certified earlier, check the product, and check $w^{n-1}=1\bmod n$ and $w^{(n-1)/p}\ne1\bmod n$ for every distinct listed $p$. The first congruence makes $w$ a unit. Its order divides $n-1$, and every proper divisor divides $(n-1)/p$ for some such $p$. Hence the order is $n-1$. This gives $n-1$ different units modulo $n$, proving $n$ prime. The verifier also checks both formulas for every reading and counts the intersection and union of the two ten-element sets. No third-party primality library or search code is needed to verify these examples. This is separate from the archived Lean results.

## 3. An upper bound valid even without a radius cutoff

Choose $h$ uniformly among prime scales $h\equiv1\bmod6$ in $S^2<h\le4S^2$. Let $E_h(R)$ indicate that an exceptional adjacent pair occurs with **both** starts in $B_R$. For every $R\ge1$, including $R=\infty$, we obtain

$$
 \boxed{\Pr(E_h(R)=1)\ll
       \frac{\min(1,R/S)}{(\log S)^{13}}.} \tag{1}
$$

In particular the adjacent-start identity with no correction holds **simultaneously at every radius** on a fraction tending to one of prime scales. This does not bound accidental equalities between unrelated starts. The estimate concerns large $S$, with no useful finite threshold or lower bound on how often an exception occurs.

**Reduction to fourteen forms in one variable.** By the [sign and position proof](correction.md#7-what-survives-for-genuine-primes), only $b=0,d=21a$ is possible. For a fixed $a$, the step and the thirteen different readings must be prime values at the same integer $c$ of

$$
 h=c^2+1323a^2,\qquad
 F_{m,r}=(m-63r)^2a^2+3r^2 c^2,\quad (m,r)\in\mathcal P_3,
$$

omitting $(125,1)$. Each is comparable to $S^2$ on the shell because all displayed coefficients of $a^2$ and $c^2$ are strictly positive constants. We have $1\le c\le2S$, $1\le a\le A=\min(R/5,2S/\sqrt{1323})$. Up to nonzero constants every form has the shape $c^2+3(u/9)^2a^2$, with the distinct positive numerators

$$
 u\in\{189,186,192,174,204,114,264,564,184,194,164,214,64,314\}.
$$

Indeed the step contributes 189 and the readings contribute $3|m-63r|/|r|$. For every prime $p>1200$ congruent to 1 modulo 6 and not dividing $a$, there are exactly 28 forbidden residues of $c$. The two square roots of $-3$ are distinct and none of the numerators agree up to sign modulo $p$. These congruences suffice for an upper bound.

**One-dimensional upper sieve.** Let $D=S^{1/10}$, $z=D^{1/112}$ and use just those primes through $z$. Let $I_p$ indicate a forbidden residue, $\alpha_p=28/p$, $f_p=(\alpha_p-I_p)/(1-\alpha_p)$ and $w_p=\alpha_p/(1-\alpha_p)$. Extend $f,w$ by products to squarefree integers supported on the selected primes, including the unit term. Write $G=\sum_{n\le D} w_n$.

At each surviving $c$, $\sum_{n\le D}f_n=G$. Over a complete period the mean of $f_nf_m$ is zero for $n\ne m$ and $w_n$ for $n=m$ by CRT. Each summand has absolute value at most 1. The incomplete period costs $O([m,n])$ per pair, where $[m,n]$ is the least common multiple. Thus the number of survivors at fixed $a$ is

$$
 \le G^{-2}\sum_{1\le c\le2S}\left(\sum_{n\le D} f_n(c)\right)^2
 \ll S/G+D^4.
$$

For the unrestricted products, give a divisor probability proportional to $w_n$. The mean of $\log n$ is at most $28\sum_{p\le z}\log p/p\le56\log z=\tfrac12\log D$ for large $S$ by the elementary factorial bound. Thus at least half of the product mass lies below or at $D$. By [Williams, Theorem 1](https://people.math.carleton.ca/~williams/papers/pdf/057.pdf), the product of $(1-28/p)^{-1}$ over all $1200<p\le z$ in this progression is comparable to $(\log z)^{14}$. This follows by comparison with $(1-1/p)^{-28}$ at each prime, with convergent relative errors. Consequently

$$
 G\gg(\log S)^{14}/W(a),\qquad
 W(a)=\prod_{p\mid a,\ p>1200}(1+29/p).
$$

We used $(1-28/p)^{-1}\le1+29/p$ for $p>1200$. Expanding the product and counting multiples gives $\sum_{a\le A}W(a)\le A\prod_{p>1200}(1+29/p^2)\ll A$. The $D^4$ term is smaller than $S/(\log S)^{14}$ eventually. Summation gives $O(AS/(\log S)^{14})$ possible pairs $(a,c)$. Each determines one scale. Dividing by the number of eligible primes, of order $S^2/\log S$ by the prime number theorem in progressions, proves (1).

## 4. Local admissibility

For each small prime $p$ the two-variable system allows a pair $(a,c)$ with no divisibility by $p$. For $p>3$ take $a=0,c=1$ modulo $p$. The same pair works at 2. At 3 take $a=c=1$ and use $3\nmid m$. By CRT these choices can be imposed simultaneously at any finite collection of primes. This removes a simple local obstruction to more examples. It does not prove infinitely many.
