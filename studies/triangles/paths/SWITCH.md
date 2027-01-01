# Can a second prescribed position have at most two prime factors?

**Proposed strengthening for independent review.** This argument uses a Chen-style switch. It is separate from the simpler three-factor proof in [LOWER.md](LOWER.md). It is a mathematical derivation, without a formal Lean verification or a priority claim.

Keep the original shortest vertical edge and any fixed finite centered tree from that note. Designate two distinct directed positions. The proposed conclusion is that for $\gg x/(\log x)^2$ starts, the first value is prime in $(x/2,x]$ and the second is either prime or a product of two distinct primes, both at least $x^{1/8}$. We can require all positions to avoid any fixed finite list of primes. We cannot conclude that the second position itself is prime infinitely often.

The precedent for the switch in a related ring is [Iwaniec and Jiménez Urroz, Sections 2–5](https://www.numdam.org/item/ASNSP_2010_5_9_4_815_0.pdf). Their result concerns Gaussian integers. There is also closely related work in this very field. [Jiménez Urroz, ANTS VIII (2008)](https://doi.org/10.1007/978-3-540-79456-1_4) studies normalized orders of elliptic curves with complex multiplication. The [slides, pp. 29–34](https://antsmath.org/ANTSVIII/files/jimenez2.pdf#page=29) include discriminant $-3$ and a switch for a normalized shift by 1. Here the relation is
$\beta=(M_1/M_0)(\alpha+(M_0k_1-M_1k_0)\delta/M_1)$.
The shift inside the parentheses has norm three times a nonzero rational square, hence cannot be a unit. We give a separate argument for these two positions and the required progressions. The method itself has clear precedent.

## 1. Notation and the switch

Use the notation and progression from [LOWER.md](LOWER.md) with $\kappa=1$. Set
$$
\alpha=M_0Y+k_0\delta,\quad \beta=M_1Y+k_1\delta,\quad
n_i=N(L_i(Y)),\quad \lambda=(M_1/M_0)^2,
\quad\mathfrak b_i=M_i C\mathcal O.
$$
Thus $n_1=\lambda n_0+O(\sqrt{x})$ on the given annulus. Restricting either element to its fixed reduced class modulo $\mathfrak b_i$ is equivalent to $Y\in Y_0+C\mathcal O$. The support of the two moduli is identical and $\varphi(\mathfrak b_1)=\lambda\varphi(\mathfrak b_0)$. Let
$$
X\sim \frac{6x}{2\varphi(\mathfrak b_0)\log x}
$$
be the main term defined there for prime elements $\alpha$. Use $g$ and $V(z)=\prod_{p<z}(1-g(p))\sim c/\log z$ from that proof. The one-dimensional Mertens estimate here uses the product constant from the split primes in the progression 1 modulo 3 and the convergent second-order factors. The same $g$ applies with the roles exchanged because the determinant is nonzero and its prime factors were included in $C$.

Put $\theta=0.499$, $D=x^\theta$, $z=x^{1/8}$ and $y=2(\lambda x)^{1/3}$. Let $S$ count prime elements $\alpha$ as above for which $n_1$ has no prime factor below $z$. Let $S_p$ additionally require $p\mid n_1$. Remove $O(x/z+\sqrt x)$ terms with a squared prime divisor in $n_1$ using the square-divisor bound in LOWER. Remove $O(\sqrt x)$ inert prime elements $\alpha$.

For the rest, a lower bound for the desired count, before excluding coincident values, is
$$
 S-\tfrac12\sum_{z\le p<y} S_p-\tfrac12 T-O(x/z+\sqrt x).
$$
Indeed $n_1<y^3$. Four or more factors with at most one below $y$ would give $n_1\ge y^3$. Thus a bad squarefree value with at least three factors has either at least two in $[z,y)$, or exactly three factors with the first in $[z,y)$ and the other two at least $y$. Let $T$ bound the latter case. Since the value is a squarefree norm, each such factor is the norm of a prime ideal of degree one. The ring is a PID with six units. The element $\beta$ therefore has exactly $2\cdot6^2$ ordered factorizations into three prime elements with the small factor first. The factor 2 permutes the last two and the units on the first two determine the last unit.

## 2. Linear sieve constants

We use the two-sided linear sieve as stated in [J. Wu, Lemma 2.2](https://www.impan.pl/shop/publication/transaction/download/product/82961#page=6). For each fixed sieve accuracy, the finitely many error sums are bounded by a constant times the absolute remainder sum through the level. Then send the accuracy to zero. The dimension condition is the Mertens estimate in LOWER. Let $b=2e^\gamma/(8\theta)$. From $f(s)=2e^\gamma\log(s-1)/s$ for $2<s\le4$,
$$
 S\ge XV(z)b\,[\log(8\theta-1)+o(1)].
$$

For $S_p$ use level $D/p$ and cutoff $\min(z,\sqrt{D/p})$, relaxing the sifting if needed. Primes dividing $C$ play no role. The remainders are those at $pd$ because all sieving primes are smaller than $p$. After summing over $p$ each index occurs at most $\omega(pd)$ times, absorbed by the weighted estimate in LOWER. The upper function is $F(s)=2e^\gamma/s$ throughout $2\le s\le3$. If the cutoff was reduced, use the asymptotic for the ratio of the two $V$ factors. The resulting bound is
$$
 S_p\le Xg(p)V(z)\frac{2e^\gamma}{8(\theta-\log p/\log x)}(1+o(1))+\text{remainder}.
$$
All cutoffs here are bounded below by a fixed positive power of $x$. Partial summation over $p$ using $g(p)=2/p+O(1/p^2)$ at split primes and $O(1/p^2)$ at inert primes gives
$$
 \sum S_p\le XV(z)b\left[\int_{1/8}^{1/3}\frac{\theta\,du}{u(\theta-u)}+o(1)\right]
 =XV(z)b\left[\log\frac{8\theta-1}{3\theta-1}+o(1)\right].
$$

## 3. Sifting the switched product

Count ordered products of three degree-one prime elements, with weight $1/72$ each. Start from the three norm restrictions defining $T$, together with the annulus for $n_1$ implied by $n_0$. Cover in the three individual norm variables by the disjoint cells of a multiplicative mesh of ratio $1.0001$, retaining every cell that meets this region. For sufficiently large $x$ the enlarged product interval is contained in $[0.499\lambda x,1.001\lambda x]$. In particular all individual norms are $\gg x^{1/8}$. Let $B$ be the total weight before imposing the $\beta$ progression. The main term for the progression is $X'=B/\varphi(\mathfrak b_1)$.

The prime ideal theorem gives
$$
 \frac{X'}{X}\le (1.004+o(1))I,\qquad
 I=\int_{1/8}^{1/3}\frac{\log(2-3u)}{u(1-u)}\,du <0.364.
$$
Here are the factors. Each prime element count contributes six times the usual prime density. After division by $72$ this gives 3, versus 6 for $\alpha$. The product interval has length $0.502\lambda x$, versus $0.5x$, and $\lambda$ cancels in the ratio of the totients. With $u,v$ the first two log norms divided by $\log x$, and $s$ the product norm, the transformed density of the three ordinary prime variables is
$$
 \frac{ds\,du\,dv}{(\log x)uv(1-u-v)}(1+o(1)).
$$
The limiting domain has $1/8\le u\le1/3$, $v\ge1/3$, $1-u-v\ge1/3$. Integrating in $v$ gives twice the integrand of $I$. This passage to integrals is justified by the uniform prime ideal theorem on the fixed-ratio mesh intervals with lower endpoints tending to infinity. All log fractions stay bounded away from zero. Enlarging the norm limits by fixed factors changes the log domain by $O(1/\log x)$. The corresponding inner region also shows $B\asymp x/\log x$. A rational upper-sum check is included in [switch.py](switch.py).

Now require the fixed class of $\beta$, solve for $Y$, and sieve $n_0$ through $\sqrt D$. Every desired prime $n_0$ survives. Section 4 below gives the distribution bound required to apply exactly the ideal inclusion-exclusion in LOWER with $\alpha,\beta$ swapped. Indeed each product element has bounded multiplicity by unique factorization, so both the lattice error bound and the large-ideal tail in LOWER still hold. The main proportion for squarefree divisibility of $n_0$ is $g(d)$, with the same excluded primes. With $F(2)=e^\gamma$ and $V(\sqrt D)/V(z)\sim1/(4\theta)$, the upper sieve gives
$$
 T\le X'V(z)b(1+o(1))\le XV(z)b(0.37+o(1)).
$$
Thus the final normalized lower bound exceeds
$$
 \log(8\theta-1)-\tfrac12\log\frac{8\theta-1}{3\theta-1}-0.185>0.013
$$
in the limit. The exceptional lines and common factors are removed as in LOWER. In particular $n_0$ is prime of order $x$ and any common factor would divide a nonzero integer of size $O(\sqrt{x})$ after excluding those lines.

## 4. Distribution for the ordered products

For every $\eta<1/2$ and $J>0$ we need the sum of the maximum absolute progression errors over ideals $N\mathfrak q\le x^\eta$ to be $O_J(x/(\log x)^J)$, with main term equal to unrestricted weight divided by $\varphi(\mathfrak q)$. We can work one mesh cell at a time because there are $O((\log x)^3)$ of them. Ignore the constant weight for this proof.

Let $a$ count the first prime factor with norm in its mesh interval and let $b'$ count ordered products of the other two from theirs. Their norm bounds $U,V$ satisfy $UV\asymp x$, $\min(U,V)\gg x^{1/8}$. Their coefficients are bounded by an absolute constant by unique factorization. Character orthogonality on reduced classes bounds the discrepancy from the nonprincipal characters by
$$
 \frac1{\varphi(\mathfrak q)}
 \sum_{\chi\ne1}|A(\chi)B'(\chi)|,
$$
where the transforms are the character sums with those coefficients. For the principal character, the omitted products divisible by some prime ideal $\mathfrak p\mid\mathfrak q$ are $O(x/N\mathfrak p)$ by lattice counting and bounded multiplicity. Such $\mathfrak p$ have norm $\gg x^{1/8}$. There are $O(\log x)$ prime ideal divisors per modulus and $\sum_{N\mathfrak q\le x}1/\varphi(\mathfrak q)\ll\log x$ by the Euler product and Mertens in this field. The total principal error is negligible.

Write $\mathfrak q=\mathfrak c\mathfrak d$ with $\mathfrak c$ the conductor. For fixed $\mathfrak d$, impose coprimality to $\mathfrak d$ on both coefficient sequences and then use primitive characters of conductor $\mathfrak c$. This reproduces the imprimitive sums even when the ideals share prime factors. Also $\varphi(\mathfrak q)\ge\varphi(\mathfrak c)\varphi(\mathfrak d)$.

* For $N\mathfrak c\le(\log x)^L$ the Huxley estimate in LOWER applied to the first prime interval gives $A(\chi)\ll U(\log x)^{-H}$ for every fixed $H,L$ and nonprincipal $\chi$. Summing over the reduced classes costs at most $(\log x)^L$, absorbed by choosing sufficient log savings. Deleting degree-two primes costs $O(\sqrt U)$, and primes dividing $\mathfrak d$ cost $O(\log x)$. Use $B'(\chi)\ll V$, sum the $\ll(\log x)^L$ conductors and then sum $1/\varphi(\mathfrak d)$.
* In a block $R<N\mathfrak c\le2R$ above that threshold use Cauchy–Schwarz and the large sieve below, with weights $1/\varphi(\mathfrak c)$. This costs at most
$$
 \ll \frac{\sqrt{UV(U+R^2)(V+R^2)}}R
 \ll x/R + x^{1/2}R + x^{1/2}\sqrt{U+V}.
$$
The last two terms save fixed powers because $R\le x^\eta$ and $\max(U,V)\ll x^{7/8}$. Summing the blocks and $1/\varphi(\mathfrak d)$ costs only powers of $\log x$. Take $L$ sufficiently large in terms of $J$.

**Large sieve detail.** For coefficients $a_\nu$ supported on $N\nu\le U$, the inequality used above is
$$
 \sum_{N\mathfrak c\le 2R}\frac{N\mathfrak c}{\varphi(\mathfrak c)}
 \sum_{\chi\bmod\mathfrak c}^{*}
 \left|\sum_\nu a_\nu\chi(\nu)\right|^2
 \ll (U+R^2)\sum_\nu |a_\nu|^2.
$$
To see it, choose one generator $c$ per ideal. The pairing $e^{2\pi i\,{\rm Tr}(\nu r/(c\delta))}$ is perfect modulo $c$ because the trace dual of $\mathcal O$ is $\delta^{-1}\mathcal O$. The additive transform of a primitive character is supported on unit residues, where its absolute value is $\sqrt{N\mathfrak c}$. Indeed, a nonunit frequency factors through a proper quotient, and multiplication by a unit trivial on that quotient but nontrivial under the character makes the sum vanish. At unit frequencies use substitution and finite Parseval. Expanding characters via these Gauss sums and using orthogonality over all multiplicative characters thus bounds the left side by the additive square sum over reduced fractions $r/c$ modulo $\mathcal O$.

These distinct frequencies have separation $\gg1/R$ on the two-dimensional torus. Differences modulo the lattice have a nonzero numerator over $cc'$ and $|cc'|\le2R$, and passage to dual coordinates is a fixed invertible real linear map. For completeness, by duality bound the squared norm of the linear combination of exponentials in the lattice variable. Majorize the disk indicator by a constant times a Gaussian of radius $\sqrt U$ in integer basis coordinates. Poisson summation gives Gram entries bounded by $O(U)\sum_{m\in\mathbb Z^2}\exp(-c_0 U|\xi-\xi'-m|^2)$ for a fixed $c_0>0$. Separation and disk packing give each row absolute sum $O(U(1+R^2/U))$. This proves the stated inequality and completes the distribution argument.
