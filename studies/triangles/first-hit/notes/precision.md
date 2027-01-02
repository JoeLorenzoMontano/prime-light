# Keeping only the last few bits of the signed count

**Analytic draft for review.** Use the [coordinates, canonical signs and prime-scale experiment](alignment.md) of the exact comparison, with $L=\log S^2$.

The exact signed count can be replaced by a residue, still testing the canonical coordinate and primitivity. Fix $B>0$, and let $2\le Q\le (\log X)^B$. Test only

$$
 T(n)\equiv 2x \pmod{2Q}.
$$

For primitive canonical points of composite norm $n\equiv1\pmod6$ up to $X$, the number of matches is

$$
 O_B\left(X\log(2X)\,\frac{\tau(Q)}{Q}\right), \tag{1}
$$

where $\tau(Q)$ counts positive divisors. All prime points in the class pass. The bits here are exact residues of the triangular coefficient. This does not address ordinary Riemann frequencies, tolerance of measurement error, or the cost of computing those residues.

**Finding a large prime of multiplicity one.** Put $Y=Q^2$. The number of primitive canonical points at each norm $n$ is at most $\tau(n)$, since each full prime block has at most two orientations. Choose $\eta=\min(1/4,1/(4B))$. The contribution of norms supported on primes at most $Y$ is at most

$$
 X^{1-\eta}\prod_{p\le Y}(1-p^{-1+\eta})^{-2}
 \le X^{1-\eta}\exp(O_B(Y^\eta))\le X^{1-\eta/2}
$$

for sufficiently large $X$. The first inequality after the product follows by taking logarithms and summing $j^{-1+\eta}$ over all integers up to $Y$. The last uses $Y^\eta\le\sqrt{\log X}$. If a prime $p>Y$ divides the norm at least twice, the primitive point is divisible by one of two canonical squared factors of norm $p^2$. Each factor leaves $O(X/p^2)$ possibilities for the remaining lattice point. Summing costs $O(X/Y)$.

**Counting congruent directions.** Every remaining point can be written $z=(a+b\delta)(u+v\delta)$, with $\beta=a+b\delta$ the canonical primitive cofactor and $p=u^2+3v^2>Y$ prime in its canonical orientation. Write $m=N(\beta)$. Since the norm is composite, $m>1$ and $b\ne0$. Since $p$ occurs exactly once, multiplicativity and the split-prime formula turn the test into

$$
 (T(m)-a)u+3bv\equiv0\pmod Q.
$$

For fixed $\beta$ with $M\le m<2M$ and $M$ dyadic, put $H=\sqrt{X/M}$. We have $H\ge Q$ because $m\le X/Y$. For each $|u|\le H$ at most $\gcd(3b,Q)$ residue classes of $v\bmod Q$ satisfy the congruence. Each class has $O(H/Q)$ representatives in $|v|\le H$. We may include all pairs satisfying the congruence regardless of primality. This bounds the number of possibilities at that cofactor by

$$
 O\left(\frac{X}{MQ}\gcd(3b,Q)\right).
$$

Over the whole dyadic shell, using $b\ne0$,

$$
 \sum_\beta \gcd(3b,Q)
 \le 3 \sum_{d\mid Q} d\cdot
 \#\{(a,b): a^2+3b^2<2M,\ b\ne0,\ d\mid b\}
 \ll M\tau(Q).
$$

Indeed there are $O(\sqrt M)$ choices for $a$ and $O(\sqrt M/d)$ nonzero multiples of $d$ for $b$. Summing over $O(\log(2X))$ shells proves (1).

**Consequences for the first-hit law.** For fixed $t>0$, $R\le t L^{k/2}$ and $L=\log S^2$, use $Q=2^{\lfloor B\log_2 L\rfloor}$ on every position and every scale. Thus we use only $1+\lfloor B\log_2 L\rfloor$ low binary digits of each signed reading, with negative values taken modulo $2Q$. Apply (1) with $X=C_q S^2$, then count starts and divide by the number of eligible scales as in the exact transfer. Since $\tau(Q)=1+\lfloor B\log_2 L\rfloor$, the probability of any discrepancy anywhere in this box is

$$
 O_{q,t,B}(L^{k+2-B}\log L).
$$

In particular $B>k+2$ suffices for the distribution of the first radius. Each fixed factorial moment of order $j$ also transfers when $B>k(j+1)+2$, using the crude bound $O_{j,t}(L^{kj})$ for the moment on a bad scale. These are sufficient bounds. They do not say a fixed number of bits works at every scale, nor do they estimate how often the residues at ten positions pass together.
