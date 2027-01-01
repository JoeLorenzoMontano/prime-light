# One specified prime and simultaneous almost primes

We can guarantee infinitely many examples with one chosen prime and a bound on the **total** number of prime factors in other chosen positions, including positions in the same row. The price is that these other values may be composite. This is an application of established sieve results, with no claim of historical priority.

## Two useful versions

Consider any fixed finite depth of the centered grid, allowing sevens followed by fives, including either on its own. We evaluate the formulas even if an intermediate result is composite. Positions are labeled by the directed grid before sorting the two parents by size.

* **Two chosen positions.** Pick any two different positions, for instance the two parents, or the two central interiors of a single row. For infinitely many starts the first is prime and the second has at most **three prime factors**. The second can be taken squarefree. We may also require every position through the fixed depth to avoid any fixed finite list of prime divisors.
* **Whole rows.** Mark any one of the six positions of a fivefold row. Infinitely often that value is prime and the other five together have at most **29 prime factors**. Using a published numerical bound for the DHR sifting limit reduces 29 to **27**. We may require the product of the six values to be squarefree. This means that each is squarefree and no two share a prime factor.

These statements concern separate families. Neither implies two primes in fixed positions simultaneously. All counts of factors use multiplicity. There is no numerical prediction for the first example.

More generally, choose a prime position and $\kappa\ge1$ other distinct positions to control. For all sufficiently large $x$ there are

$$
\gg_{\text{fixed choices}} \frac{x}{(\log x)^{\kappa+1}}
$$

starts with the chosen prime in $(x/2,x]$, with the combined product of the $\kappa$ others having at most $R_\kappa$ prime factors and with the product of all $\kappa+1$ chosen values squarefree. All chosen values grow proportionally to $x$, with constants allowed to depend on the positions. The other positions, if any, only have the fixed divisibility restrictions. For $\kappa\ge2$ an explicit choice of $R_\kappa$ is given below. This applies to the whole finite centered tree at once.

| Selected pattern | Other positions $\kappa$ | Bound on their total factors from the general inequality |
|---|---:|---:|
| One five | 5 | 29 |
| One seven | 7 | 43 |
| Two fives | 9 | 57 |
| Seven then five | 11 | 72 |
| Three fives | 13 | 87 |
| Four fives | 17 | 118 |

Four fives need exactly 17 factors across the 17 other values to be fully prime. The gap from 118 to 17 is large.

## 1. Realizing all positions in one number field

Write $\delta=\sqrt{-3}$, $\mathcal O=\mathbb Z[(1+\delta)/2]$, and use the vertical step $2\delta$. With $Y=A+B\delta$ on the integer grid, the two starting points are $Y\pm\delta$. Every position is

$$
L_i(Y)=M_iY+k_i\delta,\qquad n_i=N(L_i(Y))=(M_i A)^2+3(M_iB+k_i)^2.
$$

The parents have $M_i=1,k_i=\pm1$. At a new row $M_i=7^a5^b$, $a+b>0$. The offsets are $\pm1,\pm3$ and also $\pm5$ if $b=0$. This follows because stretching multiplies the midpoint by the scale, and the central pair has offsets $\pm1$. Shared positions are counted once. The fractions $k_i/M_i$ are distinct since they are in lowest terms. Thus each determinant $M_i k_j-M_j k_i$ for $i\ne j$ is nonzero.

Let $C$ be a fixed multiple of 12, containing all prime factors of 210, all primes dividing the determinants or the coefficients $M_i$, all primes through $2\kappa+3$, and any additional fixed primes to avoid. Choose $Y_0$ by the Chinese remainder theorem with $Y_0=0$ modulo $4\mathcal O$ and every prime $\ell\mid C$ above 5, and $Y_0=1$ modulo $3\mathcal O$ and $5\mathcal O$. Every $n_i$ is then coprime to $C$. At 2 the offsets are odd. At 3 the leading coefficients are nonzero. At 5 the norm is anisotropic and $5\mid M_i$ implies $5\nmid k_i$. At $\ell\ge7$ use $3k_i^2\ne0\bmod\ell$. Resolve any higher powers by arbitrary lifts. In particular $Y\in Y_0+C\mathcal O$ has integer coordinates with even $A,B$.

Index the designated prime by 0 and set $\alpha=L_0(Y)$. Restrict $\alpha$ to prime elements with $x/2<N\alpha\le x$ in the single reduced class

$$
\alpha\equiv L_0(Y_0)\pmod{\mathfrak b},\qquad \mathfrak b=M_0 C\mathcal O.
$$

The inverse map gives exactly the stipulated $Y$ progression. Associate to each such element the positive integer $H=\prod_{i=1}^{\kappa} n_i$ as a **sequence with multiplicity**. Each $n_i\asymp x$ follows by writing $L_i=(M_i\alpha+(M_0 k_i-M_i k_0)\delta)/M_0$. For large $x$ neither zero nor units occur. Inert prime elements, whose norms are prime squares, contribute at most $O(\sqrt x)$ elements, to be discarded at the end.

## 2. Local proportions and distribution

Write $\varphi(\mathfrak q)=|(\mathcal O/\mathfrak q)^\times|$. Use the prime-element count in the annulus, before the progression restriction, divided by $\varphi(\mathfrak b)$ as $X$. We have $X\asymp x/\log x$ by the prime ideal theorem since $\mathcal O$ has class number one and six units. For the distribution estimate use [Darbar, Mukhopadhyay and Viswanadham, Proposition 1 and Lemma 7](https://link.springer.com/article/10.1007/s40993-022-00421-x#Sec3). In this field Huxley's ray class estimate also gives the needed statement directly. Each class of ideals has $\varphi(\mathfrak q)/h(\mathfrak q)$ reduced generator classes and each has the same number of generators per ideal. The factor $h(\mathfrak q)/\varphi(\mathfrak q)$ in that estimate is at least $1/6$. Thus, writing $E(\mathfrak q)$ for the largest absolute count error in any reduced class relative to the unrestricted annulus count divided by $\varphi(\mathfrak q)$, for any $\theta<1/2$ and any $J>0$,

$$
\sum_{N\mathfrak q\le x^\theta} E(\mathfrak q)\ll_{\theta,J} x(\log x)^{-J}.
$$

The annulus follows by differencing two disks.

For $p\nmid C$ and each prime ideal $\mathfrak p$ above $p$, divisibility of any of the $\kappa$ other elements by $\mathfrak p$ excludes exactly $\kappa$ distinct nonzero residues of $\alpha$. This is the determinant condition. Consequently the main proportion with $p\mid H$ is

$$
g(p)=
\begin{cases}
1-(1-\kappa/(p-1))^2 & p\equiv1\bmod3,\\
\kappa/(p^2-1) & p\equiv2\bmod3 .
\end{cases}
$$

Use $g(p)=0$ for $p\mid C$ and extend multiplicatively to squarefree $d$. We have $0\le g(p)<1$. [Mertens' theorem in progressions](https://people.math.carleton.ca/~williams/papers/pdf/057.pdf#page=1) gives $\prod_{p<z}(1-g(p))\asymp(\log z)^{-\kappa}$ and the dimension condition for the weighted sieve. Indeed $\log(1-g(p))^{-1}=2\kappa/p+O_\kappa(p^{-2})$ at split primes and $O_\kappa(p^{-2})$ at inert primes outside the fixed list. The product over $w\le p<z$ is $(\log z/\log w)^\kappa(1+O(1/\log w))$ for the inverse factors.

### Retaining a level just below one half

Put $\tau=0.499$, $D=x^\tau$. Let $A_d$ count terms divisible by squarefree $d$. We claim for every $J$ that

$$
\sum_{d\le D}\mu^2(d)4^{\omega(d)}|A_d-Xg(d)|\ll_J x(\log x)^{-J}.
$$

Only $d$ coprime to $C$ matter. At a split $p\mid d$, expand the union of the two prime-ideal divisibility conditions as their sum minus their intersection. At an inert prime use the unique ideal. Multiplying over $p$ and applying CRT gives reduced classes modulo $\mathfrak b\mathfrak a$ with $\mathfrak a$ squarefree as an ideal. Its norm is $dc$, where $c\mid d$ collects inert primes and split intersections. The main terms multiply to $Xg(d)$. Each $\mathfrak a$ determines $d$, and the number of classes per ideal is at most $\max(1,\kappa)^{2\omega(d)}$.

For $N\mathfrak a\le x^{0.4995}$ apply the displayed distribution estimate, absorbing the fixed modulus by taking $\theta=0.49975$. It remains valid with any fixed weight $K^{\omega(d)}$ by Cauchy–Schwarz. Indeed the other squared-weight sum is bounded by
$$
\sum_{\mathfrak a} K^{2\omega(d)}E(\mathfrak b\mathfrak a)\ll x(\log x)^{O_K(1)}
$$
over this range. A residue class contains $O(x/N\mathfrak a+1)$ lattice points by spacing at least $\sqrt{N\mathfrak a}$. For the main term use $1/\varphi(\mathfrak a)\le 4^{\omega(d)}/N\mathfrak a$. Finally $\sum_{\mathfrak a}K_1^{\omega(d)}/N\mathfrak a$ over these ideals is bounded by $\prod_{p\le D}(1+2K_1/p+K_1/p^2)$.

For $N\mathfrak a>x^{0.4995}$ we have $c>x^{0.0005}$ and $N\mathfrak a\le D^2<x$. Bound both the actual and expected counts by the same elementary estimates. Including choices of ideal, signs, classes and weights, the total contribution is at most

$$
\ll x\sum_{c>x^{0.0005}}\frac{K_2^{\omega(c)}}{c^2}
\sum_{b\le D}\frac{K_2^{\omega(b)}}b
\ll x^{1-0.00025}(\log x)^{O(1)}
$$

for fixed $K_2$, writing $d=bc$ and using convergence of $\sum K_2^{\omega(c)}/c^{3/2}$. This proves the claim. Treating every condition directly as a residue class modulo $d\mathcal O$ without this expansion would lose half the exponent.

## 3. Squares and the weighted sieve

For $p\nmid C$, $p^2\mid H$ forces one of $O_\kappa(1)$ classes modulo ideals of norm $p^2$. For an inert prime, one element must vanish modulo $p\mathcal O$. For a split prime, either one element vanishes modulo a prime ideal squared, or the two conjugate prime ideals each divide a selected element. Distinct elements cannot share the same prime ideal by the determinant condition. Hence $A_{p^2}\ll x/p^2+1$, which gives $\sum_{z\le p<y}A_{p^2}\ll X\log X/z+y$. This is the square-divisor condition.

Apply [Johnston and Thomas, Lemmas 2.5–2.7](https://doi.org/10.1515/forum-2025-0172), stating the Diamond–Halberstam–Richert weighted sieve. The sequence is counted with multiplicity throughout. Sieve inequalities are summed over the index $\alpha$ and apply unchanged to repeated values of $H$. Our $g(p)$ corresponds to their $g(p)/p$. Use $\mu_0=2.01\kappa$ and the above $\tau$, since $\tau\mu_0>\kappa$ and $\max H\ll x^\kappa\le X^{\tau\mu_0}$ for sufficiently large $x$ after absorbing the constant. All prime factors are allowed in the sieve. The conditions on dimension, remainder, squares and size have now been checked.

For $\kappa\ge2$ use $\zeta=0.4$, $\xi=3.75\kappa$, $\tau v=\xi+\xi/\zeta-1$ and $\tau u=1+\zeta-\zeta/\xi$. Lemma 2.7 puts the sifting limit between $2\kappa$ and $3.75\kappa$. Dropping the nonpositive contribution of the lower sieve function ratio in Lemma 2.6, any integer strictly greater than

$$
(1+\zeta)\mu_0-1-\kappa-(\mu_0-\kappa)\zeta/\xi+
(\kappa+\zeta)\log(\xi/\zeta)
$$

suffices. For $\kappa=5$ this is below 28.74. If using the published DHR value $\beta_5\approx11.534$ in [Franze, Table 1](https://arxiv.org/pdf/1012.3809#page=2), take $\xi=12$ instead. This gives less than 26.27. The general 29 bound does not require that table.

For $\kappa=1$ take $\tau v=3$, $\tau u=3/2$. The [linear sieve functions](https://www.impan.pl/shop/publication/transaction/download/product/82961#page=6) give $F_1(t)=2e^\gamma/t$ for $1\le t\le2$ and $f_1(3)=2e^\gamma\log 2/3$. In Lemma 2.5, substituting $y=\tau s$ makes the normalized integral
$$
\frac{1}{\log 2}\int_{3/2}^3\frac{y-3/2}{y(y-1)}\,dy=\frac12.
$$
Thus the threshold is $1.5(2.01)-1+0.5=2.515$ and three suffices.

In each case the sieve leaves $\gg X/(\log X)^\kappa$ terms with $\Omega(H)\le R_\kappa$ and all prime factors of $H$ at least $Z=X^{1/v}$. This is the desired order of magnitude.

## 4. Removing degeneracies and repeated factors

Remove inert prime elements and the finitely many exceptional lines on which $2B=-k_i/M_i-k_j/M_j$ for two chosen positions, including the designated prime. Also omit $|B|<3$. These cost $O(\sqrt x)$ starts. The parent norms are distinct and exceed 7. Chosen values are distinct for large $x$ since unequal scales give different leading terms, and equal scales can coincide only on the excluded lines.

Any repeated prime factor in the product of the chosen values is now between $Z$ and $O(\sqrt x)$. A square within one value gives the upper bound immediately. If $p$ divides two distinct norms, divide each by $M_i^2$ modulo $p$ and subtract. The distinct offsets force $2B+k_i/M_i+k_j/M_j\equiv0\bmod p$. After clearing fixed denominators this is a nonzero integer of size $O(\sqrt x)$. The square-divisor argument above applies to all chosen values together, including the prime position, by simple lattice counting even when the imposed residue for $\alpha$ is zero. The excluded total is $O(x/Z+\sqrt x)$, negligible. Finally the two starting norms determine $|A|,|B|$, so the count of distinct numerical starts differs by at most a constant factor.

This proves the stated lower bounds for almost-prime configurations. Requiring two prescribed actual primes is a separate problem.

## Optional corollary. Exactly one prime in a chosen finite tree

Take all the positions through a fixed depth, select one designated prime and include every other position in the product to sieve. For each other position $i$, choose a different large prime $q_i$ congruent to 1 modulo 3 outside the fixed exceptional list. At $q_i$ the norm splits into two independent linear coordinates. In the first coordinate choose $Y$ so that $L_i$ vanishes modulo the first prime ideal but not its square. By distinctness no other element vanishes there. In the other coordinate avoid all the finitely many forbidden residues. Lifting to $q_i^2$ and combining by the Chinese remainder theorem gives one progression on which $q_i$ divides $n_i$ exactly once and divides no other value. The designated element is still in a reduced class.

In the preceding proof enlarge the fixed modulus by these squares and sieve $H'=H/\prod_i q_i$. At each newly imposed prime the sieve proportion for $H'$ is zero. Outside the enlarged modulus all divisibility conditions are unchanged. The size bound, square bounds, distribution and removal of repeated factors apply to $H'$ as before. Each forced prime is fixed, and its corresponding norm grows proportionally to $x$, so each such norm is eventually composite.

There are therefore infinitely many examples with **exactly one prime**, at the specified position, in the whole prescribed tree. All values can be squarefree and pairwise coprime. In one fivefold row the other five are now composite with at most $29+5=34$ prime factors in total, or $27+5=32$ using the numerical sifting limit. This corollary demonstrates why even excellent simultaneous control of factor counts cannot be read as a proof of a complete prime row.
