# How rare can a complete path be?

There is a useful difference between finding one prime anywhere in a row and requiring several specific positions to be prime together. We can quantify it even for mixed stretches with off-center choices.

**Upper bound.** Fix a finite sequence of stretches by 5 or 7, fixing which adjacent interior pair to keep between steps. Count integer starting edges with a specified endpoint of squared length at most $x$. If any $k$ specified positions among the two parents and all new interior dots must have prime squared lengths, the count is

$$
O_{\text{path}}\!\left(\frac{x}{(\log x)^k}\right)\qquad (x\to\infty).
$$

This also bounds the count with **at least** $k$ prime positions, by summing over the finitely many subsets. Either endpoint or any one fixed interior may be used to impose the cutoff. Taking the union over all allowed paths of a **fixed** depth is valid. The constant can depend on the depth. Counting numerical examples up to reflections only decreases the bound.

| Required positions | $k$ | Upper bound up to a constant |
|---|---:|---|
| One specified dot | 1 | $x/\log x$ |
| Two parents and a complete 5× row | 6 | $x/(\log x)^6$ |
| Two parents, then 7× and 5× | 12 | $x/(\log x)^{12}$ |
| Two parents and three rounds of 5× | 14 | $x/(\log x)^{14}$ |
| Two parents and four rounds of 5× | 18 | $x/(\log x)^{18}$ |

These are upper bounds, without a matching lower bound or a numerical forecast. No independence of primality is assumed. This is an application of standard upper-bound sieve ideas to this grid. We make no claim of priority.

## A proof with an explicit sieve weight

Fix a direction $W$ of squared length 12. Start with $X,X+W$, where $X=(A,B)$ and $N(A,B)=A^2+3B^2$. Each required position has the form

$$
Y_i=M_iX+a_iW,\qquad M_i\ge1,\quad a_i\in\mathbb Z.
$$

The ratios $a_i/M_i$ are all distinct. Initially they are 0 and 1. A step takes the interval between the current neighbors and inserts equally spaced interior fractions. The next step uses a single subinterval with no earlier fraction in its interior. This proves distinctness by induction, including when an edge is reversed. The cutoff implies $|A|,|B|\le B_0$ for an integer $B_0\asymp_{\rm path}\sqrt{x}$ by the triangle inequality. Work on this entire square, of side length $L=2B_0+1$ in grid points.

**Local calculation.** Use only sufficiently large primes $p\equiv1\bmod3$. Exclude primes dividing any $M_i$, any nonzero $a_i M_j-a_j M_i$ for $i\ne j$, or 12. Since $-3$ is a square modulo these primes, the norm factors into two independent linear coordinates. In either coordinate the vector $W$ is nonzero. The $k$ required values exclude exactly $k$ residues of that coordinate. Therefore the bad event $I_p(X)=1$, meaning at least one required norm is divisible by $p$, has fraction

$$
q_p=1-(1-k/p)^2.
$$

Discard a further fixed initial range so $q_p<1/2$. Call the retained primes $\mathcal P$. Set

$$
u_p(X)=\frac{q_p-I_p(X)}{1-q_p},\qquad g(p)=\frac{q_p}{1-q_p}.
$$

The mean of $u_p$ modulo $p$ is zero, its mean square is $g(p)$ and $|u_p|\le1$. For squarefree $d$ supported on $\mathcal P$, use the products $u_d,g(d)$, both 1 at $d=1$. All sums over $d,e$ below use only these integers.

**Counting survivors.** Put $D=\lfloor L^{1/8}\rfloor$, $K(X)=\sum_{d\le D}u_d(X)$ and $G=\sum_{d\le D}g(d)$. If the $k$ norms avoid all retained primes through $D$, then $K(X)=G$. In a complete residue square modulo $h=\operatorname{lcm}(d,e)$, the mean of $u_du_e$ is zero unless $d=e$, when it is $g(d)$. This follows by the Chinese remainder theorem, since any prime dividing just one index contributes a mean-zero factor.

In our square the difference between the sum of $u_du_e$ and $L^2$ times that mean is $O(Lh+h^2)$ by tiling with full residue squares and bounding the boundary. Since $h\le D^2$,

$$
\#\{\text{survivors}\}\,G^2\le\sum_X K(X)^2
=L^2G+O(LD^4+D^6).
$$

If one of the prime norms equals an excluded small divisor $p\in\mathcal P$, $p\le D$, the point $Y_i$ lies in $N(Y_i)\le D$. There are $O(D)$ such points for each fixed position and the map $X\mapsto Y_i$ is injective. Adding these possible exceptions costs $O_k(D)$.

**Size of the denominator.** For $y=D^c$ and a small fixed $c>0$, the sum of $g(d)$ over *all* squarefree products of retained primes up to $y$, without the restriction $d\le D$, is

$$
P(y)=\prod_{\substack{p\le y\\p\in\mathcal P}}(1+g(p))
=\prod_{\substack{p\le y\\p\in\mathcal P}}(1-k/p)^{-2}
\asymp_{\rm path}(\log y)^k.
$$

The last step follows from [Williams, Mertens’ theorem for arithmetic progressions, Theorem 1](https://people.math.carleton.ca/~williams/papers/pdf/057.pdf#page=1) for the progression 1 modulo 3. Replacing $(1-k/p)^{-2}$ by $(1-1/p)^{-2k}$ changes the product by a bounded factor since the logarithmic errors are $O_k(p^{-2})$.

Normalize these weights to a probability distribution by dividing by $P(y)$. Each prime is present with probability $g(p)/(1+g(p))=q_p$. Thus

$$
\mathbb E[\log d]=\sum_{p\le y,\,p\in\mathcal P}q_p\log p
\le 2k\sum_{p\le y}\frac{\log p}{p}=O_k(\log y).
$$

For the elementary last bound use $\sum_{p\le n}\lfloor n/p\rfloor\log p\le\log(n!)$ and $\lfloor n/p\rfloor\ge n/(2p)$. For example $c=1/(10k)$ makes the expectation at most $0.4\log D$. Markov's inequality leaves at least half of $P(y)$ at $d\le D$, giving $G\gg_{\rm path}(\log D)^k$. Substitution proves the bound since the error and small-value terms are smaller for fixed $k$ as $L$ grows.

## What follows

For $r$ rounds of fives, complete paths use $k=4r+2$. Among primes that pass the [position and 7 test](RAYS.md) at fixed depth $r$, the proportion belonging to complete paths is at most $O_r((\log x)^{-(4r+1)})$. Indeed the position test gives a positive constant times $x/\log x$ candidates asymptotically. Each path contributes at most four final prime values. Even at one round this gives a quantitative refinement of the zero-density argument.

This does **not** prove that two fixed positions are prime together infinitely often. Even for a path that always fails, the upper bound remains true. The next research question is how much simultaneous primality can be guaranteed from below. [The scattered-dot construction](../branches/SCATTERED.md) allows composite parents and supplies no complete row.
