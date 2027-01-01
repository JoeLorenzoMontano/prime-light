# Scattered primes along fivefold stretches

**A single prime in a row tells us very little about the other dots.** We can obtain as many isolated prime dots as we like, with one at a chosen level and all the others as far apart as we like. In the same construction, every other dot through any prescribed finite cutoff can be composite. These are statements about the formulas evaluated past a failed row. A run in the interactive game would stop at the first failure.

The argument below uses [Habibur Rahaman, *Primes in Tuples of Linear Forms in Number Fields and Function Fields*, Theorem 1.1](https://arxiv.org/pdf/2409.04705#page=2). We rely on that result as stated in the [2024 preprint](https://arxiv.org/abs/2409.04705). It requires no prime-tuple conjecture. The analytic input has not been independently verified here or formalized in Lean. We make no priority claim.

## The grid and its marked dots

Put $\delta=\sqrt{-3}$ and use the norm $N(A+B\delta)=A^2+3B^2$. Take the midpoint $Y=A+B\delta$ with $A\equiv1$ and $B\equiv3$ modulo 6. The ordered step $2\delta$ has squared length 12. At level zero the two parents are $Y-\delta,Y+\delta$. At each positive level $r$, the four interior dots are

$$
5^rY+k\delta,\qquad k\in\{-3,-1,1,3\}.
$$

A dot counts as prime if its norm is an ordinary prime. We **mark** the single dot $L_r(Y)=5^rY+\delta$ at each level, including level zero. The mark is always on the same side in this directed grid. If the two parents are sorted by size, the marked side depends on the sign of $B$. In the notation of the centered grid, $d=2|B|\ge6$ and $t=2|A|$. Both parents exceed 7. We allow them to be composite.

**Claim.** Fix any $m\ge2$, any designated level $a\ge0$ and any desired minimum separation $D\ge1$. There exists a fixed set $T$ of exactly $m$ levels with $\min T=a$ and all successive gaps at least $D$. For every integer cutoff $R\ge\max T$, infinitely many midpoints $Y$ have the same set of prime dots from level zero through $R$, given by

$$
\{5^rY+\delta \mid r\in T\}.
$$

In particular, $a=0$ forces exactly one prime parent. For $a>0$ both parents are composite. The same $T$ works for every finite cutoff, but the midpoints may depend on that cutoff. This existence argument does not specify the other $m-1$ levels.

## A small example

Take $A=-317$ and $B=213$. Among all 22 dots through level 5, exactly three are prime. They are the marked dots at levels 0, 2 and 4. Their norms are 237,877, 147,904,453 and 92,421,111,253. The other parent is 235,321, divisible by 31. This finite example can be checked by trial division in plain Python.

```python
from math import isqrt

hits = []
for r in range(6):
    scale = 5**r
    for k in ((-1, 1) if r == 0 else (-3, -1, 1, 3)):
        value = (-317*scale)**2 + 3*(213*scale+k)**2
        if all(value % j for j in range(2, isqrt(value)+1)):
            hits.append((r, k, value))
assert hits == [(0, 1, 237877), (2, 1, 147904453), (4, 1, 92421111253)]
```

## Why many marked dots can be prime

Work in the ring of Eisenstein integers $\mathcal O=\mathbb Z[(1+\delta)/2]$. We use progressions

$$
Y=Y_0+C\alpha,\qquad \alpha\in\mathcal O,\quad C\in\mathbb Z_{>0},\quad
12\mid C,\quad 5\nmid C,\quad Y_0\equiv1+3\delta\pmod{12\mathcal O}.
$$

The factor 12 ensures integral coordinates with the stated residues even when $\alpha$ has half-integer coordinates.

For a finite set of marked levels call the progression **admissible** if no prime ideal divides the product of the marks for every $\alpha$. At a prime ideal dividing $C$, each prescribed mark must be nonzero modulo that ideal. At every other prime ideal we can choose $Y=0$ in the residue field. All marks then reduce to $\delta$, which is nonzero because primes above 3 already divide $C$. The basic progression $Y_0=1+3\delta,\ C=12$ is admissible for every choice of levels. Its marked norms are 1 modulo 6.

Each mark is a linear form in $\alpha$ with leading coefficient $5^rC$ and constant $5^rY_0+\delta$. Admissibility implies that these coefficients are coprime as ideals. Distinct levels $r,s$ give a nonzero determinant $C\delta(5^r-5^s)$. Rahaman's Theorem 1.1 supplies a threshold depending only on $m$ and the field. For **any** set of at least that many distinct levels and **any** admissible progression of this kind, infinitely many $\alpha$ make at least $m$ marks prime elements.

Here a prime element really does give a prime norm. Its principal prime ideal lies over some rational prime $p$ and has index $p$ or $p^2$. In the latter case it equals $(p)$, since it contains $(p)$ and both indices are $p^2$. The element would be $p$ times a unit. Its odd norm rules out $p=2$. The two real units $\pm1$ would give zero imaginary coordinate, whereas $5^rB+1\ne0$. The four other units $(\pm1\pm\delta)/2$ would give half-integer coordinates for odd $p$. This rules out index $p^2$. The marked norms also increase strictly with $r$ since $|A|\ge1$ and $|B|\ge3$.

This proves the simpler result of at least $m$ distinct prime values at scattered levels. Our next steps force one particular mark to be prime and control all other dots in a finite window.

## Forcing the designated mark

Choose an even integer $P\ge D$. Restrict the available levels to $a,a+P,a+2P,\ldots$. Let $n$ be the **least** positive integer for which the following property holds.

> Every set of $n$ available levels, on every admissible progression as above for those levels, has infinitely many midpoints with at least $m$ prime marks among them.

Such an $n$ exists by the preceding argument, and $n\ge m$ since the basic progression always exists. By minimality, some $n-1$ levels $r_1,\ldots,r_{n-1}$ and some admissible progression $Y_0+C\mathcal O$ have only finitely many midpoints with $m$ or more prime marks among those levels.

Choose a large positive $h$ with

$$
h\equiv a-r_1\pmod{\operatorname{lcm}\big(P,\{\ell-1\mid\ell\text{ prime},\ \ell\mid C\}\big)} .
$$

Thus $P\mid h$, $h$ is even, and every shifted level $r_i+h$ is available and strictly above $a$. Take a new midpoint $Z$ in the class $5^{-h}Y_0$ modulo $C\mathcal O$. This inverse exists because $5\nmid C$. The required residue modulo $12\mathcal O$ is preserved because $5^2\equiv1\bmod12$.

The $n-1$ shifted marks still have only finitely many exceptions with at least $m$ prime hits. Indeed, $L_{r_i+h}(Z)=L_{r_i}(5^hZ)$ and $Z\mapsto5^hZ$ injects this progression into the old one.

Now include the mark at level $a$. At every prime ideal above a rational prime $\ell\mid C$, Fermat's little theorem gives $5^aZ+\delta\equiv5^{r_1}Y_0+\delta$ in its residue field. The latter is nonzero by old admissibility. The shifted marks also remain nonzero there, and the $Z=0$ residue still works at the other prime ideals. Thus all $n$ marks are admissible together. By definition of $n$, infinitely many midpoints give at least $m$ hits. Except for the finite exceptional set, there must be exactly $m$, including the mark at $a$. The same reasoning works on every further admissible subprogression of the specified kind.

## Making all other dots composite

Fix a cutoff $R$ at least as large as all $n$ candidate levels. For every dot $5^sZ+k\delta$ through $R$ outside those $n$ candidate marks, choose its own fresh rational prime $\ell>5$ not dividing $C$ or any of the integers

$$
5^s-k5^r\qquad (r\text{ among the }n\text{ candidates}).
$$

All these integers are nonzero since equality would require $k=1$ and $s=r$. Impose $Z\equiv-k5^{-s}\delta\bmod\ell\mathcal O$. The unwanted dot is now divisible by $\ell$ as an element, so its positive norm is divisible by $\ell^2$ and is composite. Every candidate mark reduces to $(1-k5^{r-s})\delta$, a unit modulo $\ell\mathcal O$ by construction.

The Chinese remainder theorem combines the new conditions with the old progression. Its new modulus is $C$ times the product of the fresh primes, still divisible by 12 and coprime to 5. All $n$ candidate marks remain admissible. The minimality argument therefore gives infinitely many midpoints with exactly $m$ prime dots through $R$, including the designated one.

For each cutoff, at least one $m$-element subset of the $n$ candidates occurs infinitely often. There are only finitely many possible subsets. One such $T$ therefore works for unbounded cutoffs, and truncating those windows proves the claim for every $R\ge\max T$. Each starting pair determines $|A|,|B|$, so infinitely many midpoints give infinitely many distinct starting pairs as well.

## What this result leaves open

The game needs **both** parents prime and **all four** interior dots prime in every successful fivefold row. The construction above deliberately makes at least one parent composite and leaves at most one prime in each row. Arbitrarily many individual prime hits can therefore coexist with **zero** successful rows. Whether full prime rows can persist for arbitrarily many rounds remains a separate question.

### Sources and scope

* [Rahaman, Theorem 1.1](https://arxiv.org/pdf/2409.04705#page=2) supplies the result for general leading coefficients. The earlier [Castillo, Hall, Lemke Oliver, Pollack and Thompson, Theorem 1.1](https://arxiv.org/pdf/1403.5808#page=2) treats translates with leading coefficient one. Here the coefficients differ by powers of 5.
* [Banks, Freiberg and Turnage-Butterbaugh, *Consecutive primes in tuples*](https://arxiv.org/abs/1311.7003) provides context for using congruences to eliminate unwanted positions. The claim here concerns selected grid dots. Ordinary primes may lie anywhere between their numerical values.
