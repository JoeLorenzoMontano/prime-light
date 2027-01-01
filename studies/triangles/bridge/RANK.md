# Two prescribed primes when the direction has one free coordinate

Here is a partial way to remove a degree of freedom from the step. It uses a theorem on binary quadratic forms rather than the four-variable linear-pattern theorem.

**Claim.** Fix a finite centered tree of sevens followed by fives. Count shared nodes only once. Pick **any two different positions**, including positions in different rows, and any finite set of rational primes to avoid everywhere. Write $\delta=\sqrt{-3}$, $Z=A+B\delta$, $H=c+\delta$, with $A,B,c$ integers. The step is

$$
W=2\delta H=-6+2c\delta .
$$

For every fixed $b>0$, infinitely many such integer starts have both selected norms prime, all norms distinct and coprime to the prescribed primes, and $|c|\asymp N/(\log N)^b$ at parent radius $\asymp N$. The step is primitive along its line in the original fixed residue and parity lattice. Its direction approaches vertical. The absolute length grows, and there is no claim that $N(H)=c^2+3$ is prime.

This result allows other positions to be composite. With both parents selected, it gives a genuine prime starting pair whose potential descendants all pass any fixed finite screens. It does not ensure a complete prime row. The construction puts the parent and interior values in increasing order within each row.

## Why the four-variable theorem stops here

For $H=c+\delta$ or $H=c$, each linear part $M_i Z+k_i\delta c$ maps three integer variables to a rank-two lattice. The kernel has rank one. Its image under any other map has rank at most one, so the finite-cokernel condition of [Kai, Theorem 12.1 and Remark 12.4](https://arxiv.org/pdf/2306.16983#page=54) fails. The [earlier constellations theorem](https://arxiv.org/abs/2012.15669) gives translates of a fixed pattern with integer dilation. A whole tree has different coefficients of $Z$ at different levels. A translate of one shape need not have these required centers. Restricting only to $H=c$ also makes a step with $|c|>1$ nonprimitive.

## Two independent vertical columns

Each position has coordinates

$$
M_iZ+k_i\delta H=\ell_i+y_i\delta,\qquad
\ell_i=M_i A-3k_i,\quad y_i=M_i B+k_i c .
$$

Here $M_i=7^{a_i}5^{b_i}$ and $k_i$ belongs to $\{\pm1,\pm3,\pm5\}$, with $\pm5$ used only if $5\nmid M_i$. Parent labels are $(1,\pm1)$. The fractions $k_i/M_i$ are distinct by reduction to lowest terms. Number the chosen labels 1 and 2 and let $\Delta=M_1k_2-M_2k_1\ne0$. Given $A$, the two heights $y_1,y_2$ are independent up to a fixed congruence. The inverse is

$$
B=(k_2y_1-k_1y_2)/\Delta,\qquad
c=(M_1y_2-M_2y_1)/\Delta.
$$

Put $h=v_5(\Delta)$. Let $S$ contain 7, all requested primes at least 7 and every prime at least 7 dividing $\Delta$. Set

$$
D=4|\Delta|\prod_{p\in S}p,\qquad Q=5^{2h+2}.
$$

Choose $A$ in a fixed arithmetic progression, even, 1 modulo 3, zero modulo all primes in $S$ and fixed modulo $Q$ so both $\ell_i$ are nonzero modulo 5. This last requirement excludes at most two of five residues. If $5\mid M_i$ the offset is automatically nonzero modulo 5. Both selected $\ell_i$ are coprime to $15D$. In the two columns seek primes

$$
F(\ell_i,m_i)=\ell_i^2+3D^2m_i^2\equiv \ell_i^2+3D^2 e_i^2\pmod Q,\qquad e_1=1,\quad e_2=0.
$$

The right side specifies a fixed reduced residue since $\ell_i$ is nonzero modulo 5 and $-3$ is a nonsquare there. Since $v_5(D)=h$, this forces $5\nmid m_1$ and $5\mid m_2$. Take $y_i=D|m_i|$.

Both inverse coordinates are then integers divisible by $4\prod_{p\in S}p$. At 2 all real coordinates are odd and all imaginary coefficients even. At 3 the real coordinates are units. At $p\in S$ they are $-3k_i\ne0\bmod p$ with imaginary coefficients zero. At 5 we have

$$
3B+A c\equiv-(D/\Delta)\ell_2|m_1|\ne0\pmod5.
$$

In particular a label $M,k$ with $5\nmid M$ cannot have both coordinates zero there, because $3(MB+kc)+c(MA-3k)=M(3B+A c)$. For $5\mid M$ its real coordinate is nonzero since $5\nmid k$. Anisotropy modulo 5 now protects every position in the tree.

The step vector $(-6,2c)$ is primitive in the lattice of differences $(u,v)$ with $3\mid u$ and $u+v$ even. Any nontrivial integer division preserving $3\mid u$ would have to divide by 2, leaving $(-3,c)$ with odd coordinate sum. Thus there is no closer lattice point on the segment.

## Obtaining both primes together

Use [Lam, Schindler and Xiao, Theorem 1.1, p. 2](https://arxiv.org/pdf/1809.10755#page=2) ([journal version](https://doi.org/10.1112/jlms.12336)). For our fixed primitive positive definite $F(\ell,m)=\ell^2+3D^2 m^2$, fixed reduced progression modulo $Q$, and any indicator weight $\lambda(\ell)$ supported on positive integers, the sum of $\lambda(\ell)\Lambda(F(\ell,m))$ up to $F\le X$ in this progression is a positive constant times the corresponding weighted lattice count with

$$
\gcd(\ell,3D^2m)=1,\qquad \gcd(F(\ell,m),P_F)=1,
$$

plus $O_J(X/(\log X)^J)$ for every fixed $J$. Here $P_F$ is the fixed product of small primes in that theorem. The constant is positive since $F(1,\nu)$ has no roots modulo 2. The uniformity in the bounded weight is essential.

Let $Y=N/(\log N)^b$. Use $A$ in the progression above within $[N,N+N/(\log N)^{2b+2}]$. Take $r_i=4M_i+k_i>0$. For sufficiently small fixed $\eta>0$ the ranges

$$
(r_i-\eta)Y\le |Dm_i|\le(r_i+\eta)Y
$$

give $|B-4Y|,|c-Y|<Y/10$ by continuity of the inverse linear map. To apply the theorem, put $u_i=M_i N-3k_i$ and difference two cutoffs at
$X_-=u_i^2+3(r_i-\eta/2)^2Y^2$ and $X_+=u_i^2+3(r_i+\eta/2)^2Y^2$. Since $\ell_i^2-u_i^2=O(Y^2/(\log N)^2)$, the resulting shell lies inside the prescribed range and has an interval of eligible positive $m_i$ of length $\gg Y$ in each column.

For each eligible $\ell_i$ the main-term lattice count in that shell is $\gg Y/\log N$. To see this, prescribe $m\equiv e_i\bmod Q$. At each prime $p\mid P_F$ other than 5, choose $m\equiv1\bmod p$ when $p\mid\ell_i$, and zero otherwise. These compatible restrictions give a single progression of fixed modulus. Sieve out the remaining prime divisors of $\ell_i$ by inclusion-exclusion. The density loss is at worst a factor $O(\log N)$, since for $s$ distinct prime divisors their product of factors $(1-1/p)$ is at least $1/(s+1)$. The counting error is $O(2^s)=O(\sqrt N)$, negligible.

For each $i$ use the indicator weight of those $\ell_i$ for which this shell contains **no prime** in the required progression. The weighted sum on the prime side contains only higher prime powers. It is $O_\epsilon(N^{1+\epsilon})$ for every fixed $\epsilon>0$. Indeed there are $O(N\log N)$ such powers through $O(N^2)$, each with $O_\epsilon(N^\epsilon)$ representations, absorbing logarithms by decreasing $\epsilon$ first. The latter follows by bounding the number of elements of norm $n$ in the Eisenstein integers by six times the divisor count, using unique ideal factorization and six units.

Consequently the number of bad columns for either label is

$$
\ll \frac{\log N}{Y}\left(\frac{N^2}{(\log N)^J}+N^{1+\epsilon}\right)
=o\!\left(\frac{N}{(\log N)^{2b+2}}\right)
$$

by taking $J>3b+3$ and $\epsilon<1$. The maps $A\mapsto\ell_i$ are injective, so both choices can be made for the same $A$.

All norms at different scales $M_i$ are distinct for large $N$ because their leading sizes are $M_i^2 N^2(1+o(1))$. For the same scale $M$, the derivative with respect to the offset $k$ is

$$
6\big[c(MB+kc)-(MA-3k)\big].
$$

This is positive throughout $|k|\le M$ for large $N$, since $c(MB+kc)\ge 0.9(3.9-1.1)MY^2$ and $Y^2/N\to\infty$. All offsets lie there. This proves distinctness and increasing order.

A third prescribed position would impose a new primality condition on a specific linear combination of the two heights. The two-column argument does not provide it.
