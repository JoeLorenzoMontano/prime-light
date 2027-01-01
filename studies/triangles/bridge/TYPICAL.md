# Choosing the scale first

This is an argument for review using [Wataru Kai, *Linear patterns of prime elements in number fields*, v5, Theorem 12.1 and Remarks 12.2–12.3, pp. 54–55](https://arxiv.org/pdf/2306.16983v5#page=54). Everything below depends on that preprint's estimate, including its arbitrary logarithmic saving. The deduction is not formally verified. We make no claim of priority.

## Statement

Use $\delta=\sqrt{-3}$, $R=\mathbb Z[\delta]$, $\mathcal O=\mathbb Z[(1+\delta)/2]$, and $N(z)=|z|^2$. Fix a list of $k\ge 2$ positions

$$
L_i(Z,H)=M_i Z+k_i\delta H,\qquad M_i>0,\quad M_i,k_i\in\mathbb Z
$$

with distinct fractions $k_i/M_i$. Assume that for each prime $p$ some $Z\in R/pR$ makes **all** $N(L_i(Z,1))$ nonzero modulo $p$. The [earlier argument](../paths/DILATION.md) explains the coordinates and verifies this condition for the centered tree at every fixed finite depth. For four rounds of fives the list consists of $(1,\pm1)$ and $(5^j,\pm1),(5^j,\pm3)$ for $1\le j\le4$.

Fix $B>0$, let $S$ tend to infinity and put $T=S(\log S)^B$. Fix a box $U$ of positive area in the real $(a,b)$ coordinates, bounded away from the origin. Write $Z=a+b\delta$, with $(a,b)\in TU$. For **every** $A>0$, with at most

$$
 O_{A,B,U,\mathrm{list}}(S^2/(\log S)^A)
$$

exceptions among primes $S^2<h\le4S^2$ with $h\equiv1\bmod 6$, the following holds. For **every** $H=c+d\delta\in R$ of norm $h$, the number of such integer midpoints $Z$ making the $k$ norms and $h$ distinct rational primes is

$$
 C\,\mathrm{area}(U)\frac{T^2}{(2\log T)^k}
 \left(1+O\left(\frac1{\log T}\right)\right)
$$

for the same positive $C$ independent of $H,S,U$. The area refers to coordinate area. This counts grid starts, with signs and orientation included according to the box. In a route the two parent values for fixed $H$ determine a midpoint up to reflection about the step axis. Thus there are also many numerically different starting pairs.

The prime number theorem in progressions gives order $S^2/\log S$ eligible primes. Each has four signed representations by $c^2+3d^2$ by [Hirschhorn, equation (1)](https://www.mat.univie.ac.at/~slc/wpapers/s42hirsch.pdf). The earlier existence result permits a few scales to supply all its examples. The assertion here rules out such concentration. Neither the exceptional set nor a starting threshold is identified.

## Why two copies give a stronger result

For a fixed step, let $F(H)$ be the sum over midpoints in $TU$ of $\prod_i\Lambda(L_i(Z,H))$, where $\Lambda$ is Kai's ideal von Mangoldt weight applied to the generated ideal in $\mathcal O$. In particular a prime ideal of norm $p$ contributes $\log p$. Write $V=\mathrm{area}(U)T^2$. Sum $H$ over the shell $S<|H|\le2S$ in integer coordinates, with coordinate area $W=3\pi S^2/\sqrt3$.

For $j=1,2$ apply Kai's formula to the $1+jk$ maps consisting of **one** shared $H$ and $j$ copies of all positions, with independent midpoint variables $Z_1,\ldots,Z_j$. The domain has $2+2j$ integer coordinates and is a difference of convex products of disks and boxes in a cube of side $O(T)$. Use the integral basis of $\mathcal O$. The maps have bounded fixed coefficients.

* Within one copy, on the kernel of position $i$, vary $(Z,H)=(-k_i\delta v,M_i v)$ over $v\in R$. Another position has image containing a nonzero multiple of $\delta R$, and $H$ has image containing $M_iR$.
* Across copies, vary just the other midpoint to get $M_\ell R$. The same variation works on the kernel of $H$.

These subgroups have finite index in $\mathcal O$, checking the rank hypothesis in both directions. The count with $j=0$ uses a single map, outside the theorem's stated range. Instead apply the theorem to two independent maps $H,H'$ on the product of two shells, using inclusion-exclusion on disks and ambient parameter of order $S$. The weights sum to a square. Take the positive square root of its asymptotic, with any requested logarithmic saving.

### The same local density for each midpoint

At a rational prime $p$ write

$$
 u_p=\Pr_{H\in R/pR}(p\nmid N(H)),\quad
 v_p=\Pr_{Z\in R/pR}(p\nmid\prod_i N(L_i(Z,1))),\quad
 t_p=\frac{p^2}{|(\mathcal O/p\mathcal O)^\times|}.
$$

If $N(H)$ is a unit modulo $p$, then $H^{-1}=\overline H/N(H)$ in $R/pR$. Thus replacing each $Z_l$ by $Z_l/H$ is a permutation and leaves all the relevant nonvanishing tests equal to those for the step 1. The test modulo prime ideals above $p$ in $\mathcal O$ is exactly the rational norm test. This works even at 2, where $R/2R$ has two units out of four, while $\mathcal O/2\mathcal O$ has three. In particular the full factor is

$$
 \beta_p=(t_p u_p)(t_p^k v_p)^j.
$$

Let $\rho=\mathrm{res}_{s=1}\zeta_{\mathbb Q(\delta)}(s)$, $C_0=\rho^{-1}\prod_p t_p u_p$, $C=\rho^{-k}\prod_p t_p^k v_p$. Positivity and absolute convergence follow from Kai's remark for two independent $H$ maps and for one copy with $H$, taking a square root and quotient. Local admissibility is essential.

### Cancellation

For every $D>1$ and $j=0,1,2$ we have

$$
 \sum_H\Lambda(H)F(H)^j=C_0 W(CV)^j+O_D(T^{2+2j}(\log T)^{-D}).
$$

For $j=0$ take the summand to be just $\Lambda(H)$. Expanding a square cancels all three main terms:

$$
 \sum_H\Lambda(H)(F(H)-CV)^2\ll_D T^6(\log T)^{-D}.
$$

For a prime norm $h$, $\Lambda(H)=\log h$. The number of such $H$ with deviation greater than $V/\log T$ is $O_D(T^2(\log T)^{1-D})$. Take $D>A+2B+3$. Discarding a rational prime if any representation fails gives the claimed exception bound.

### From weights to prime counts

For each remaining $H$, every $|L_i|\asymp T$ since $T/S\to\infty$. Only $O(T\log T)$ possible images of a single position contribute a nonzero weight with norm other than a rational prime. Indeed their norms are $p^e\ll T^2$, $e\ge2$, including inert primes. There are at most two prime ideals above each prime and six units. Each position is injective in $Z$. Ties of norms remove $O(T)$ midpoints per comparison by the elementary polynomial root bound. Unequal $M_i$ give a nonzero quadratic part and equal $M_i$ give a nonzero linear part because $H\ne0$. Ties with $h$ are eventually impossible. The total weight lost is $O(T(\log T)^{k+1})$. Every remaining contributing start has weight $(2\log T)^k(1+O(1/\log T))$, proving the formula.

## Consequences and limits

* A finite collection of boxes can be used together by a union bound. Choose one of four small boxes about the signed axes so that $\langle Z,\delta H\rangle$ is positive and comparable to $|Z||H|$. Then values increase along each fixed row for large $S$ by differentiating the norm in its offset. The step is primitive because $h$ is prime. Its relative length is of order $(\log S)^{-B}$.
* We can even require the direction to approach vertical. For fixed $E>0$ take $1.2S<c<1.4S$, $S/(\log S)^E<d<2S/(\log S)^E$. This box lies in the shell eventually. The two-independent-map argument there, discarding higher powers as above, gives order $S^2/(\log S)^{E+1}$ prime-norm steps. Choose $A>E+2$. Almost all of these directions support the whole prescribed pattern. This does not fix $d=1$.
* For any fixed $B,U$, one exceptional set can serve all finite admissible lists, with list-dependent thresholds. Use dyadic $S=2^n$. Each list's exceptional set has finite sum of $(\log h)^m/h$ for every fixed nonnegative integer $m$, by choosing $A>m+1$. Enumerate lists by $j\ge1$. For each discard a finite initial segment of its exceptional set so that the remaining sum with $m=j$ is below $2^{-j}$. The union of these tails has all those sums finite, hence relative density zero in the eligible primes. Outside it each fixed list works eventually. This gives no explicit rate for increasing depth.
* A single prescribed scale can remain exceptional at its own size. This proof does not supply infinitely many starts for any one fixed $H$, does not settle $h=1$, and gives no numerical prediction for the small scales in [the experiment](README.md).
