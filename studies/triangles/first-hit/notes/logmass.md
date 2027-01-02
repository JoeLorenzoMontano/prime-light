# Large prime divisors in every reading of the same row

**Analytic proof draft for review.** On the original prime steps, almost every scale has many rows at the conjectured radius for which **all ten readings** have a prime factor larger than the sixth root of that reading. A stronger threshold, the fourth root, holds for a positive fraction of scales. The requirement holds separately at every position of a qualifying row. The large factors may have nontrivial cofactors. The argument gives no positive frequency of genuine rows.

## 1. Results at the original radius

Use the [early list of the rank argument](clock.md#1-statements). Thus $h=N(H)$ is the usual prime step, $L=\log S^2$, $u\to\infty$, $\log u=o(\log L)$, $y=\exp(L/u)$, and $k=4q+2$ is fixed. In the unmodified box through $R(s)$, $s>0$ fixed, let $A$ count rows surviving the cutoff $y$ at every reading with the original distinctness and other tests. Put $m=L^k V(y)/C_k$. We have $A/(ms)\to1$ in mean square and $ms\to\infty$.

Let $B(w)$ count these rows in which **each** reading $n$ has a prime factor greater than $n^w$. For $k=10$ we obtain

| $w$ | Lower bound for $B(w)/(ms)$ in probability | Lower bound for $\liminf\mathbb E B(w)/(ms)$ |
|---|---:|---:|
| $1/8$ | $89/99$ | $89/99$ |
| $1/6$ | $131/2916$ | $131/2916$ |
| $1/4$ | — | $9/19$ |
| $27/100$ | — | $69/1280$ |

The middle column means the probability of falling below the displayed constant minus any fixed positive tolerance tends to zero. The last column also bounds $\liminf\Pr(B(w)>0)$ from below, since $B(w)\le A$ and $\mathbb E|A/(ms)-1|\to0$. More generally, if the last column gives $c>0$, for $0\le d<c$ the fraction of scales with $B(w)>d\,ms$ has limit inferior at least $(c-d)/(1-d)$.

## 2. A quadratic upper bound for readings without a large factor

Use $x_p=\log p/\log n$ for each prime factor of $n$, with multiplicity, so $\sum x_p=1$. Choose constants $0<t\le w<1/2$ and $0\le c<1$. Put

$$
 Y_t(n)=\sum_{x_p\le t}x_p,\qquad
 U(n)=\left(\frac{Y_t(n)-c}{1-c}\right)^2
     +\sum_{t<x_p\le w}\left(\frac{2x_p}{1-c}-\frac{x_p^2}{(1-c)^2}\right).
$$

Assume $w\le 1-c$. Then

$$
 \mathbf1_{\text{every prime factor of }n\text{ is at most }n^w}\le U(n). \tag{1}
$$

The expression is nonnegative. When the event occurs, write $J=1-Y_t$ for the mass in $(t,w]$. Expanding the square, the right side becomes $1+(J^2-\sum_{t<x_p\le w}x_p^2)/(1-c)^2\ge1$. This bound uses pair information only **below $t$** and singles in the extension from $t$ to $w$.

For $t\le1/4$ the mean over early rows of $U$, averaged over the $k$ positions, tends to

$$
 D(t,w,c)=\frac{t^2/2+(t-c)^2}{(1-c)^2}
   +\frac{2(w-t)}{1-c}-\frac{w^2-t^2}{2(1-c)^2}. \tag{2}
$$

More precisely the sum of $U$ divided by $k ms$ converges in expectation. For $t\le1/8$ and $w\le1/4$ it also converges in mean square. Proof follows in §3. By (1),

$$
 B(w)\ \ge\ A-\sum_{\text{early rows}}\sum_{\text{positions}}U(n).
$$

Thus the general lower bound is $1-kD$ with the respective modes of convergence. The four rows in §1 use $(t,c)=(1/8,13/112),(1/8,1/10),(1/4,5/24),(1/4,1/5)$ in order.

## 3. Why the required factor moments are available

For fixed $j=1,2$, sum over ordered $j$-tuples of distinct early rows. Normalize expectations by $(ms)^j$. At one chosen position of each row, request a fixed number of distinct prime divisors, in specified exponent intervals, with bounded piecewise continuous weights $g_\ell(x_p)$. We use only weights with $|g_\ell(x)|\ll x$ near zero. The requested prime factors within a row are ordered and counted without multiplicity. Suppose the sum of all upper interval endpoints is **strictly below $1/2$**. For the uniform four-representative experiment the normalized sum of the products of weights tends to

$$
 \prod_\ell\int_{I_\ell} g_\ell(x)\,\frac{dx}{x}. \tag{3}
$$

For the positive-representative experiment we only need (3) after averaging over positions independently in each row. This statistic is invariant under sign changes of $H$ and conjugation together with reflection of the rows.

Here are details of the mixed estimate. Tuples sharing centers contribute $o(1)$ after normalization by [clock §3](clock.md#3-mixed-moments-on-actual-prime-scales), since all the weighted divisor sums are bounded by constants using $\sum x_p=1$. A repeated large prime factor in one reading costs a vanishing amount by the [repeated-factor estimate](../prior/BOUNDED_FACTORS.md#4-keeping-the-number-of-factors-bounded) since $y$ exceeds any fixed power of $L$. On separated tuples the same rational prime $p>y$ cannot occur at two prescribed positions via the same ideal, since the cleared center differences have nonzero norm smaller than $y$. If it occurs via both conjugate ideals, the two prescribed congruences specify one step class modulo $p\mathcal O$. For $p\ll S$ this costs $O(L/p^2)$ per tuple by lattice counting on all steps and division by the number of prime steps. Summing over $p>y$ and all polynomial-in-$L$ tuples is negligible. Inert divisors are likewise negligible.

Use $\log p/L$ in the weights and cutoffs for the moment. Put $\sigma=\sum_\ell\sup I_\ell<1/2$. Multiply the upper and lower early block polynomials of [the weighted step comparison](../prior/BOUNDED_FACTORS.md#3-a-uniform-comparison-for-tuples) by the specified split ideal divisibilities, first with nonnegative weights. Use order parameter $\lfloor\sqrt u\rfloor$ in the blocks. The combined ideal norm is at most

$$
 C_0 y^{4\lfloor\sqrt u\rfloor+4}S^{2\sigma}=S^{2\sigma+o(1)}.
$$

The weighted distribution estimate of that note applies with any fixed level exponent between $2\sigma$ and 1. The additional prime ideals are uniquely distinguished from the early ones by their norms exceeding $y$. Their assignments cost only a fixed factorial for each modulus. All choices of starts are polynomial in $L$. The absolute transfer errors therefore vanish even after summing, and the relative early sieve error tends to zero. The omitted inert tests through the early cutoff are negligible even before multiplying by the bounded weighted sums, as in the clock proof.

The main term is the independent early residue weight times the product of the split-prime sums with summands $2g_\ell(\log p/L)/(p-1)$. Each tends to its integral in (3) by [Mertens in the split progression](https://people.math.carleton.ca/~williams/papers/pdf/057.pdf#page=4) and partial summation. Near zero the bound $O(x)$ controls the omitted integral and sum uniformly by $\sum_{p\le X}(\log p)/p\ll\log X$. Restricting to distinct rational primes changes this product by $o(1)$ from $\sum_{p>y}p^{-2}$ times at most logarithmic powers. The total early residue mass is $(ms)^j(1+o(1))$ by [clock §§2–3](clock.md#3-mixed-moments-on-actual-prime-scales). Separate signs to cover signed weights.

Replacing $\log p/L$ by $\log p/\log n$ changes the variables by a relative $O(1/L)$. For intervals bounded away from zero, bracket endpoints and discontinuities by fixed small neighborhoods within the strict support margin, then let their lengths decrease to zero. For the weights at zero use the preceding uniform small-interval estimate. This proves (3).

Now $\mathbb E Y_t$ in this normalized sense tends to $t$, and $\mathbb E Y_t^2$ to $t^2+t^2/2$ by separating unequal factors and the diagonal. For $U$ the remaining two singles give the displayed integral in (2). For two distinct rows, the normalized product of their position averages of $U$ thus tends to $D^2$ when $2\max(2t,w)<1/2$. Repeated rows in the square cost $O(\mathbb E A/(ms)^2)=o(1)$ by boundedness. This proves mean square convergence.

To include equality at the support boundary for either conclusion, first shrink the exponent cutoffs by a common factor $1-\eta$. The absolute change of $U$ is bounded by a fixed multiple of the log mass in the endpoint strips. Its normalized one-row expectation is $O(\eta)+o(1)$ by the first moment, since $t,w<1/2$. For convergence in probability Markov suffices. For mean square, use boundedness and the uniform fourth moment of $A/(ms)$ from the clock result to get uniform integrability of the squared error, then send $\eta\downarrow0$. This also justifies all claimed boundary values.

The elementary identity (1) is the reason that the larger threshold $w$ costs only a single-factor mean. The genuine prime event itself corresponds to a single factor of mass one. Estimate (3) does not reach that event.

The [finite checker](../checks/check_logmass.py) tests the four rational constants and the deterministic inequality on the 5,604 integer partitions of 30 scaled to unit mass for each choice. [Output](../checks/check_logmass.txt). This verifies the algebra only.
