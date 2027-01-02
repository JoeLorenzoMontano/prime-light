# A first-radius law with a prime step and sifted readings

This extends the congruence result in [RADIUS.md](../RADIUS.md) to the **actual prime scales**. It keeps a weaker test on each reading. The strength of that test grows with the size of the scale. This is a proof draft for review. It uses Mitsui's theorem as stated in [W. Kai, Theorem 1.2.1, arXiv:2209.11816v3](https://arxiv.org/pdf/2209.11816v3#page=2). It does not rely on Hypothesis H of the radius note.

### Statement

Use the notation of the radius note. Let $S$ tend to infinity and choose a prime $h$ uniformly from $S^2<h\le 4S^2$, $h\equiv1\pmod 6$. Use the usual positive $H=c+d\delta$, $N(H)=h$. Fix $0<\eta<1$ and put

$$
y=\exp((\log\log S)^\eta),\qquad
L_y=\rho^{-1}\prod_{p\le y}t_p,\qquad R=tL_y^{k/2}.
$$

Here $t>0$ and the list of $k$ readings are fixed. Count starts $Z\in B_R$ for which **none** of the readings has a rational prime divisor at most $y$. Then this count tends in distribution to a Poisson variable of mean $2C_{\mathcal P}t^2$. In particular, the probability of no such start inside $R$ tends to $\exp(-2C_{\mathcal P}t^2)$. This holds also if the readings must be distinct and different from $h$. The probability statements are limits over prime scales in a growing shell.

### 1. Which residues do prime steps see?

Throughout the proof, including estimates for individual tuples, choose uniformly among all four step points above each prime $h$. Negation and conjugation preserve the whole count, including any distinctness requirement, so this leaves its distribution unchanged. We claim that for every squarefree integer $D\le\log S$, every set $E$ of unit residues in $\mathcal R/D\mathcal R$ has

$$
\Pr(H\bmod D\mathcal R\in E)=
\frac{|E|}{|(\mathcal R/D\mathcal R)^\times|}\left(1+O(1/\log S)\right).
\tag{1}
$$

The error is uniform. The case $D=1$ is immediate. For $D>1$ work first in the maximal order $\mathcal O$ at modulus $2D\mathcal O$ of norm $4D^2$. Its norm is below $(\log(3S))^4$ for large $S$. Use Mitsui's weighted prime-element estimate with $X=3S$ and subtract the two open disks of radii $2S$ and $S$. Boundary points contribute at most $O(S\log S)$ for each residue by counting lattice points on each circle. The area of the shell is $3\pi S^2$. For every unit residue the main term is the same positive constant times $S^2/|(\mathcal O/2D\mathcal O)^\times|$ and the error is $O(S^2\exp(-c\sqrt{\log S}))$ for a fixed $c>0$, plus the boundary error. Prime elements with norm a rational prime squared number $O(S)$ in the entire shell, since only inert rational primes contribute and the unit group is finite. Removing these leaves prime-norm points. The main term is at least a constant times $S^2/(\log S)^2$. Dividing weights by $2\log S$ incurs a uniform relative error $O(1/\log S)$ since all log norms lie between $2\log S$ and $2\log S+\log4$.

Now $2D\mathcal O\subset D\mathcal R\subset\mathcal R$, and $[D\mathcal R:2D\mathcal O]=2$. A unit residue in $\mathcal R/D\mathcal R$ lifts to two classes in $\mathcal O/2D\mathcal O$ lying in $\mathcal R$. Both have norm coprime to $D$, by the norm criterion for invertibility (inverse via conjugation). If $D$ is even both are units modulo $2D\mathcal O$. If $D$ is odd exactly one is a unit there. Indeed the two classes differ by $D$, which toggles between 0 and 1 in the image $\mathbb F_2$ of $\mathcal R$ in $\mathcal O/2\mathcal O$. Every prime-norm point of the shell in $\mathcal R$ belongs to one of the unit classes counted. The equal number of allowed lifts proves (1) by normalization.

### 2. Only small products of primes are needed

Fix any ordered tuple of $j$ starts, where $j$ is fixed. For each $p\le y$ let $b_p$ be the probability over a uniform unit step modulo $p\mathcal R$ that **some** reading at those starts vanishes modulo $p$. Uniformly in the tuple, $0\le b_p\le1$ and $b_p\ll_{j,k}1/p$. Indeed at $p>3$ the coefficient $r\delta$ of $H$ is a unit. Each of the $kj$ readings excludes at most one value in each split field coordinate, or one field value at an inert prime. Thus

$$
B=\sum_{p\le y} b_p\ll_{j,k}1+\log\log y.
$$

Write $w=\log\log S$ and $m=\lfloor w^{(1-\eta)/2}\rfloor$. Any product $D$ of at most $m+1$ distinct primes up to $y$ is at most $\exp((m+1)w^\eta)\le\log S$ eventually. By (1) and the Chinese remainder theorem each such intersection of bad events has probability $(1+O(1/\log S))\prod_{p\mid D}b_p$ for real prime steps. Compare the two successive inclusion-exclusion bounds of orders $m$ and $m+1$ to those in the independent unit-residue experiment. The sum of all errors in either truncation is at most $O(\exp(B)/\log S)$. The gap of the independent bounds is at most $B^{m+1}/(m+1)!$. Consequently

$$
\left|\Pr_{\rm prime\ steps}(\text{tuple survives})
-\prod_{p\le y}(1-b_p)\right|
\ll_{j,k}\frac{e^B}{\log S}+\frac{B^{m+1}}{(m+1)!}
=o(w^{-A})
$$

for every fixed $A>0$. The last step uses $B=O_{j,k}(1+\log w)$ and $m$ growing as a positive power of $w$. This comparison is absolute, even for tuples with a local obstruction. No independence between different starts has been assumed.

### 3. Passing to counts

Using $t_p\le (1-1/p)^{-2}$ and Mertens' product bound gives $L_y\ll(\log y)^2$. In particular $|B_R|^j=O_{j,k,t}(w^{2\eta kj})$ and $L_y$ tends to infinity as in the radius note. Sum the uniform comparison over ordered distinct starts with $A>2\eta kj$. Each fixed factorial moment differs by $o(1)$ from the congruence experiment at the same $y,R$. Section 5 of the radius note now gives the asserted limit. Equalities within a start may be deleted as well. The argument of Section 6 bounds the total probability of any such equality by $O_k(|B_R|\log S/S)=o(1)$, and every reading exceeds $h$ for sufficiently large $S$.

### What remains open

For large $S$, a prime reading here necessarily passes the small-divisor test. A composite can also pass. The new limit is for sifted readings, at a radius governed by $L_y$. At the size of the prime-valued problem one needs a much stronger estimate for simultaneous primality. In particular $L_y=o(\log S)$ and this transfer cannot be used to substitute $\log h$ into the prime survival law. The local model with a growing sieve and the finite numerical forecasts address different questions.

Reference for the classical prime products used here and in the radius note is [K. S. Williams, Mertens’ theorem for arithmetic progressions](https://people.math.carleton.ca/~williams/papers/pdf/057.pdf). The unrestricted upper bound also follows by combining the two reduced residue classes modulo 6 and the factors at 2 and 3.
