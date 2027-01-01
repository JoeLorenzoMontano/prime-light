# How often can an individual prime occupy a position in a row?

A fivefold stretch puts four new dots between two expanded endpoints. Suppose we do this $r$ times, keeping the middle pair between rounds. For each **fixed** $r \ge 1$, the fraction of primes $p\equiv1\pmod 6$ that fit a final position and pass the obstruction at 7 tends to

$$
\boxed{\frac{1}{72\cdot25^{r-1}}}.
$$

The fraction counts one prime at a time. No other dot has to be prime. A finite list of additional divisibility tests can also be counted exactly in the limit.

## Recovering the row

On the integer grid write $N(A,B)=A^2+3B^2$. Start with $X,X+W$, where $W$ is one of $(0,2),(3,1),(3,-1)$ or their negatives. Put $C=2X+W$. After a stretch by 5 the middle pair starts at $5X+2W$, so its doubled midpoint is $5C$. Thus all the positions to check are

$$
2Y_{j,k}=5^j C+kW,\qquad
K_0=\{-1,1\},\qquad K_j=\{-3,-1,1,3\}\quad(j\ge1),\qquad k\in K_j.
$$

At $j=0$ these are the original endpoints. At $j=1,\ldots,r$ they are the new interiors.

For the initial endpoints and all four first interiors to avoid 7, both factors of $N(A,B)=(A-2B)(A+2B)\bmod7$ on $5X+iW$ must avoid zero for $i=0,\ldots,5$. Each factor has nonzero slope since $7\nmid N(W)$. Both roots must be 6. This is equivalent to $5X+6W=0\bmod7$, or $C=0\bmod7$. Conversely that condition gives $N(Y_{j,k})=3k^2\bmod7$ at every stage. Even if the next adjacent pair could be chosen freely, its doubled midpoint would be $5C+(2i-4)W$ for a pair starting at interior index $i=1,2,3$. Only $i=2$ lets another complete fivefold row avoid 7.

Set $H=7\cdot5^r$. A dot $Y$ is a possible final interior under this test **if and only if**

$$
2Y\equiv kW\pmod H\quad\text{for some }k\in K_r\text{ and allowed }W.
$$

Necessity follows by substitution. Conversely $C=(2Y-kW)/5^r$ is integral, vanishes modulo 7 and equals $W$ modulo 2, so $X=(C-W)/2$ is integral. The three directions are distinct modulo 5 and the four $k$ are distinct and nonzero there. Hence $Y$ fixes $W,k$ up to simultaneous negation, which reverses the row. If $N(Y)$ is coprime to 6, the same holds throughout since every step preserves $A+B\bmod2$ and adds a multiple of 3 to $A$, and scaling by 5 preserves these coprimality conditions.

Taking norms gives just $p=N(Y)\equiv3,27\pmod H$. Here is what that loses when $r=1$. Each of these primes is 27 modulo 35.

| Prime | Dot | What happens |
|---:|---|---|
| 97 | $(7,4)$ | The vector test fails. |
| 937 | $(13,16)$ | The parents are 31 and 73. Another interior has norm $1333=31\cdot43$. |
| 218287 | $(118,261)$ | The parents are 8641 and 9103. All four interiors are prime, with the other three equal to 220573, 222883 and 225217. |

## Counting the primes

Let $\delta=\sqrt{-3}$, $\mathcal O=\mathbb Z[(1+\delta)/2]$ and identify $(A,B)$ with $A+B\delta$. This triangular lattice is norm Euclidean since every point lies within distance $1/\sqrt3$ of a lattice point. In particular every ideal is principal. The six steps are exactly $2\delta\varepsilon$ with $\varepsilon$ a unit. The integer grid has index 2 in $\mathcal O$, so reduction modulo the odd $H$ gives the same residue ring.

The [ray class exact sequence, Theorem 21.8](https://math.mit.edu/classes/18.785/2021fa/LectureNotes21.pdf#page=5) identifies the ray class group of modulus $H\mathcal O$ with

$$
G=(\mathcal O/H\mathcal O)^\times/\mathcal O^\times.
$$

Here the quotient is by the image of the units. The primes 5 and 7 are inert and split respectively, as seen by reducing $z^2+3$ at these odd primes. The unit group has six distinct images already modulo 5. Therefore

$$
|G|=\frac{24\cdot25^{r-1}\cdot6^2}{6}=144\cdot25^{r-1}.
$$

The test selects exactly two classes $[\delta]$ and $[3\delta]$, distinct by their norms. Both are fixed by conjugation because $-1$ is a unit. Thus there are twelve vector residues before dividing by the units.

[Hecke's equidistribution of prime ideals in ray classes (Proposition 28.10 and Remark 28.12)](https://math.mit.edu/classes/18.785/2021fa/LectureNotes28.pdf#page=7) gives natural density $1/|G|$ for each class among prime ideals by norm. Inert prime ideals have norm a prime square and contribute negligibly. For $p>3$ the rational primes that split are exactly $p\equiv1\pmod6$, since splitting means that a nontrivial cube root of unity exists modulo $p$. Each contributes two conjugate prime ideals, both passing or both failing. Each ideal of odd norm has exactly two generators on the integer grid. Indeed modulo 2 the six units map twice onto the three nonzero elements of $\mathbb F_4$, and an odd-norm generator lies on the grid precisely when it reduces to 1. The test is independent of the generator. This proves the stated fraction $2/|G|$ for split rational primes.

By prime equidistribution in arithmetic progressions the two norm residues alone select $2/\varphi(H)=1/(12\cdot 5^{r-1})$ of split primes, since $3\nmid H$. Thus **only one in $6\cdot5^{r-1}$** of these prime hits passes the vector test in the limit.

If the original endpoints must be ordered with $d=(N(X+W)-N(X))/6\ge3$, reverse the row if necessary. The difference is $C_A W_A+3C_B W_B$, so $7\mid d$. The exceptional case $d=0$ lies on finitely many lines and contributes $O(\sqrt x)$ dots of norm at most $x$. For fixed $r$ requiring all values to exceed 7 also removes only finitely many dots. Neither changes the density.

## Adding any fixed finite set of divisibility tests

We can now require **every** position, including both original parents, to avoid divisibility by 5 and by the primes in a fixed finite set $S$ above 7. For $\ell\in S$ let

$$
h_\ell=\#\{k/5^j\bmod\ell: 0\le j\le r,\ k\in K_j\}.
$$

The density among the same split primes is

$$
\frac{1}{72\cdot25^{r-1}}\cdot\frac{23}{25}
\prod_{\substack{\ell\in S\\\ell\equiv2\pmod3}}
\frac{\ell^2-h_\ell}{\ell^2-1}
\prod_{\substack{\ell\in S\\\ell\equiv1\pmod3}}
\left(\frac{\ell-h_\ell}{\ell-1}\right)^2.
$$

To prove this, enlarge the modulus to $5H\prod_{\ell\in S}\ell$. Fix one representative of each of the two classes modulo $H$. Each lift to a ray class at the enlarged modulus has a unique representative reducing to the fixed one, because the units are distinct modulo $H$. Thus equidistribution and the Chinese remainder theorem allow independent counting of the lifts. The tests below are unchanged by simultaneous unit multiplication or conjugation.

* The 25 lifts from $H$ to $5H$ let $C$ run once through all vectors modulo 5. All new interiors automatically avoid 5. The two choices $C=\pm W$ each spoil one original endpoint since 5 is inert.
* At $\ell\in S$ write $z=C/W$ in $\mathcal O/\ell\mathcal O$. The step is invertible. The selected prime $p$ itself excludes divisibility at its own position, apart from the single exception $p=\ell$. The affine relation $2Y/W=5^r z+k$ makes $z$ uniform over the choices satisfying that one condition. If $\ell$ is inert, $z$ lies in a field with $\ell^2$ elements. Avoiding divisibility at every position excludes $h_\ell$ elements instead of one. If $\ell$ splits, each of two field components must avoid the same $h_\ell$ residues instead of one. This gives the two factors above.

For example, at $r=1$ the test at 13 has $h_{13}=6$, so it retains $49/144$ of candidates already passing the tests at 5 and 7. All these factors apply to a fixed finite set of tests.

## Complete prime rows have zero relative density

For fixed $r$ the primes occupying a final position in an **entirely prime** row have density zero among split primes. For each fixed finite $S$ the product above bounds their upper density. A row passing primality but failing the sieve would have a value equal to a sieve prime, leaving only finitely many possible rows for each $S$.

The $4r+2$ rational offsets $k/5^j$ are distinct since they are in lowest terms. Thus $h_\ell=4r+2$ for all sufficiently large primes. The product of the split factors can be made arbitrarily small because $\sum_{\ell\equiv1\bmod3}1/\ell$ over primes diverges. Indeed the logarithm of the Euler product $\zeta(s)L(s,\chi_{-3})$ is $2\sum_{\ell\equiv1\bmod3}\ell^{-s}+O(1)$ as real $s$ decreases to 1, and $L(1,\chi_{-3})=\sum_{a\ge0}((3a+1)^{-1}-(3a+2)^{-1})>0$. Taking finite sieves of increasing size proves the density bound without a uniform error estimate. Infinitely many successes would be compatible with this conclusion.

## What this counts in the frequency picture

Let $D_r(s)$ sum $N(Y)^{-s}$ over integer dots passing the original test modulo $H$, with $\gcd(N(Y),6)=1$. This sum includes composites. For $\Re(s)>1$ character orthogonality gives

$$
D_r(s)=\frac{2}{|G|}\sum_{\psi\in\widehat G}
\big(\overline{\psi([\delta])}+\overline{\psi([3\delta])}\big)
L^{(6)}(s,\psi).
$$

Here $L^{(6)}$ sums $\psi([I])N(I)^{-s}$ over integral ideals $I$ coprime to $6H$. The factor 2 counts the two grid generators per ideal. The trivial character contributes the Dedekind zeta function of $\mathbb Q(\sqrt{-3})$ with the indicated Euler factors removed, containing $\zeta(s)L(s,\chi_{-3})$. Other characters enter as well. A zero of $\zeta$ alone therefore does not force the selected sum to vanish.
