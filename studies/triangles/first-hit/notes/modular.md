# A fixed modulus can follow the entire first-hit search

**Analytic draft for review.** A sufficiently large prime modulus, chosen *before* the shell grows, suffices to approximate all genuine hits on an early list to any prescribed accuracy. The same modulus is used at every position and scale. This gives an alternate target for the first-hit law involving only one scalar polynomial evaluation per scale. We have no estimate for the average needed to finish the law.

## 1. The test

Use the [original experiment](../README.md#definition-and-conjecture) at fixed depth $q$, $k=4q+2$, $L=2\log S$ and radius at most $R=\lfloor tL^{k/2}\rfloor$ for fixed $t>0$. Take $u\ge 3$ with $\log u=o(\log L)$, including the option of a fixed constant, and let $y=\exp(L/u)$. In $A_H$ retain the starts in this box passing the original size, distinctness and step exclusions, with all readings free of prime divisors through $y$. Every true hit belongs to $A_H$ eventually, since the readings are $\asymp_q S^2$.

Write $\delta=\sqrt{-3}$, $E=mZ+r\delta H=x+\delta z$, $n=N(E)$ and $\epsilon(x)\in\{1,-1\}$ chosen so $\epsilon(x)x\equiv1\bmod3$. The screen ensures $n\equiv1\bmod6$. With the [signed four-wave coefficient](../tones/spacing.md) define the residual

$$
 D(E)=T(n)-2\epsilon(x)x.
$$

It vanishes at each prime reading. Fix **any** prime $\ell>3$ with $\log\ell=o(\log y)$. Count an error for each nonprime position of each start in $A_H$ with $D(E)\equiv0\bmod\ell$. Then

$$
 \mathbb E\,\#\{\text{errors}\}\ll_{q,t}
 \frac{u^{k+2}}{\ell}+\frac{L^{k+1}}{y}. \tag{1}
$$

In particular, with probability tending to one as $S\to\infty$ then $\ell\to\infty$ at fixed $u$, the modular labels recover **every** prime label on this list. This controls all radii through $R$ simultaneously. Alternatively take $u\to\infty$ arbitrarily slowly and $\ell$ of order $u^{k+3}$. In this case even the early screen has exponent tending to zero.

## 2. A line condition from a composite reading

We first discard readings with repeated prime factors. A squared factor $p^2$ here has $y<p\ll S$. In the Eisenstein ring the element $E$ lies in one of at most three ideals of norm $p^2$, using the split and inert cases separately. Each is a similarity of the lattice with length factor $p$. For a fixed start and position, $E$ determines $H$ and has size $O_q(S)$. Thus $O_q(S^2/p^2)$ steps are possible. Summing, multiplying by $O_{q,t}(L^k)$ starts and dividing by $\asymp S^2/L$ prime scales costs the second term of (1).

Now a squarefree composite $n$ has only split factors, since inert primes in a norm have even exponent. Choose one prime $p\mid n$. Factor

$$
 E=\pi V,\quad \pi=X+\delta Y,\quad N(\pi)=p,
 \quad X\equiv1\bmod3,\quad V=U+\delta v.
$$

Choose the generator dividing $E$ in the maximal order. It can be taken with integral coordinates by the [unit choice at 2](../prior/RADIUS.md#1-counts-and-normalizations), then negated to fix $X\bmod3$. Both $E$ and $\pi$ reduce to one in the field modulo 2, hence $V$ also has integral coordinates. We have $p>y$, $N(V)>y$, $pN(V)\ll_q S^2$, and $N(V)$ is free of prime divisors through $y$.

The [canonical representation sums](../coordination/proof.md#2-why-the-parity-isolates-prime-powers) give multiplicativity at coprime arguments, so $T(n)=2X T(N(V))$. Since $x=XU-3Yv$ and $\epsilon(x)=\epsilon(U)$,

$$
 D(E)/2=\big(T(N(V))-\epsilon(U)U\big)X+3\epsilon(U)vY.
$$

For fixed $V$ with $\ell\nmid v$, zero residual modulo $\ell$ therefore confines $(X,Y)$ to one line over $\mathbb F_\ell$. In the exceptional case it is $V$ itself which has a line restriction, $v\equiv0\bmod\ell$. We will count that case without any restriction on the residual. There is no need for a distribution conjecture for $T(N(V))$.

## 3. A uniform upper bound with a line restriction

Use a square of side $O(B)$ with $B\gg\sqrt y$. Suppose for each regular split prime $p\le d_0=\lfloor y^{1/100}\rfloor$ away from $\ell$ and the exceptional product $\Delta$ there are $j$ forbidden residues in each split coordinate. Here $j$ is fixed. With no line restriction put $b=1$, and for a line modulo $\ell$ put $b=\ell$. The upper bound for survivors is

$$
 \ll_j \frac{B^2 W(\Delta)}{b(\log y)^j}. \tag{2}
$$

Indeed the [sieve square](../prior/RADIUS.md#4-step-counts-for-a-fixed-tuple) has $G\gg_j(\log y)^j/W(\Delta)$ by the same split-prime product. Omitting one more prime costs a bounded factor. The product of the two centered sieve terms indexed by $d,e\le d_0$ and the line indicator has period $b[d,e]$ in each coordinate. By the Chinese remainder theorem its mean is zero for $d\ne e$ and $w_d/b$ on the diagonal. The total unnormalized square is $O(B^2G/b+Bb d_0^4)$ by completing blocks. The error is absorbed because $b^2 d_0^4=o(B)$, and division by $G^2$ gives (2).

For each $V$ as above use $B=S/\sqrt{N(V)}\gg_q\sqrt y$ for $\pi$. The step is determined by $H=(\pi V-mZ)/(r\delta)$. At the sieving primes $V$ is a unit, and outside the fixed exceptions this is an invertible affine change of each split coordinate. Primality of the step and roughness of the $k$ readings forbid $j=k+1$ roots there. They are distinct away from the cleared differences $\Delta$ for the single row including center zero. We may discard all other restrictions. Thus the count per $V$ is at most

$$
 \ll_q \frac{S^2 W(\Delta)}{N(V)(\log y)^{k+1}}
 \left(\frac1\ell+\mathbf1_{\ell\mid v}\right).
$$

For $V$ with $y<N(V)\ll_q S^2/y$, apply (2) in dyadic norm blocks to $V$ itself with $j=1$, excluding zero at the split primes by roughness and taking $\Delta=1$. The reciprocal norm sum is $O_q(L/\log y)=O_q(u)$ without the line, and $O_q(u/\ell)$ with the line. Summing over starts uses $\sum_Z W(\Delta)\ll_{q,t} L^k$ by the [exceptional product bound](../prior/RADIUS.md#3-uniform-bounds-on-exceptional-prime-factors). After division by the prime scale count this gives $O_{q,t}(u^{k+2}/\ell)$ as claimed.

## 4. One scalar question about frequency

Order the $k$ readings of each start in the same way. Write their residuals as $D_{Z,i}$ for $0\le i<k$. Form the polynomial over $\mathbb F_\ell$

$$
 P_H(X)=\prod_{Z\in A_H}\left(\sum_{i=0}^{k-1} D_{Z,i}X^i\right)
$$

with empty product one. Use a **single** uniform $x\in\mathbb F_\ell$ independent of the scale. A hit forces $P_H(x)=0$. When there is no hit and no error in (1), every factor is nonzero as a polynomial. Thus there are at most $(k-1)|A_H|$ roots. The same step sieve with $B=S,b=1,j=k+1$ gives $\mathbb E|A_H|\ll_{q,t}u^{k+1}$. Consequently

$$
 0\le \Pr_{H,x}(P_H(x)=0)-\Pr_H(R_*\le R)
 \ll_{q,t}u^{k+2}/\ell+L^{k+1}/y. \tag{3}
$$

A union bound over individual nonzero row factors gives the same bound on the probability of any difference in the entire list of hits using this one shared $x$. Under the diagonal choices in §1, the conjecture is therefore equivalent to

$$
 \mathbb E_{H,x,b}\exp(2\pi i bP_H(x)/\ell)\to1-\exp(-2C_k t^2)
$$

for every fixed $t>0$, where $b$ is a second independent uniform field element. This uses elementary finite Fourier orthogonality. The change from $L$ to $\log h=L+O(1)$ follows by monotonicity and continuity. At fixed $u$ the equivalent criterion is that the limsup in $S$ of the absolute discrepancy tends to zero as $\ell\to\infty$ through primes.

This avoids requiring every factorial moment separately. The polynomial still depends on all the retained readings together, and (3) does not estimate the resulting oscillatory average. Congruence of a signed coefficient is also different from computing that coefficient from the coordinates modulo $\ell$ alone.

[Finite checks](../checks/check_modular.py) evaluate 4,786 coprime product identities directly from the triangular coefficients, check the line formula for four moduli, then test scalar root counting on 132 rows over 19 small prime scales. These small boxes use the size, distinctness and step conditions with only the exclusions at 2 and 3, plus multiples of seven in both start coordinates. [Results](../checks/check_modular.txt). They test algebraic identities, without approximating the asymptotic estimates.
