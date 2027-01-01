# Which individual grid dots can come from a stretch?

## A test using only the dot's number

Write $N(A,B)=A^2+3B^2$. For a fixed $A\bmod3$ and fixed parity of $A+B$, a shortest step has squared length 12. Up to reversing its sign there are three choices

$$
W=(0,2),\quad(3,1),\quad(3,-1).
$$

For a prime scale $m\ge5$ call a dot $Y$ **eligible** if it can occupy an interior position $Y=mX+iW$ for some $X\in\mathbb Z^2$ and $1\le i<m$. This definition is geometric. It allows composite endpoints and imposes no condition on the rest of the row. Let $\lambda_m(n)=(n/m)$ denote the Legendre symbol, equal to $1$ on nonzero squares, $-1$ on nonsquares and $0$ on multiples of $m$.

**Claim.** At scales 5 and 7, $Y$ is eligible exactly when $\lambda_m(N(Y))=-1$. At either scale an eligible dot determines its two candidate parents up to their order.

| Scale | Eligible remainders | Corresponding interior indices |
|---|---|---|
| 5 | 2, 3 | 1 or 4 for 2, 2 or 3 for 3 |
| 7 | 5, 6, 3 | 1 or 6 for 5, 2 or 5 for 6, 3 or 4 for 3 |

**Proof.** Modulo $m$, the three step directions give distinct lines through zero since their pairwise determinants are $\pm6$. Eligibility is membership in one of these lines with the origin excluded. Each such point has $N(Y)=12i^2\bmod m$. Conversely a nonzero point on one of the lines fixes the direction, fixes $i$ for that choice of sign, and gives an integral $X=(Y-iW)/m$. Reversing $W$ sends $i$ to $m-i$ and swaps $X$ and $X+W$. This uniqueness holds for every prime scale $m\ge5$.

To see why the norm test suffices only at 5 and 7, classify *all* lines by the sign of their nonzero points' norms. Use representatives $(u,1)$ and $(1,0)$. Counting $(v-u)(v+u)=3$ over the field gives $m-1$ pairs, so $\sum_u\lambda_m(u^2+3)=-1$. The last representative contributes $+1$. Exactly $1+\lambda_m(-3)$ lines have zero norm, and the other lines split equally between signs. Thus $(m-\lambda_m(-3))/2$ lines have the sign of 12. This equals three exactly at 5 and 7, and 12 is a nonsquare in both cases. At every larger prime there are additional directions whose vectors can even be rescaled to have norm 12 modulo $m$. No test using only the residue of the norm can then distinguish the three step directions.

If $N(Y)=p$ is a prime congruent to 1 modulo 6, there are exactly four integral representations, related by coordinate sign changes, by the representation count below. These reflections preserve the allowed steps. Thus $p$ itself determines the unordered candidate parent **values** at each eligible scale. Whether those values are distinct primes and whether every other dot is prime require separate checks.

## The spectral identity

Sum over all nonzero integer vectors with multiplicity, using unscaled squared lengths. For $\Re(s)>1$, define

$$
E(s)=\sum (x^2+xy+y^2)^{-s},\qquad R(s)=\sum (A^2+3B^2)^{-s}.
$$

The second sum corresponds to $y=2B$, $x=A-B$ in the first. Let $\chi_D$ denote the quadratic Dirichlet character of fundamental discriminant $D$ and write $L_D(s)=L(s,\chi_D)$. Put $b(n)=\sum_{d\mid n}\chi_{-3}(d)$ and read $b(n/4)$ as zero unless $4\mid n$. The [classical representation formulas, equations (1) and (3) in Hirschhorn](https://www.mat.univie.ac.at/~slc/wpapers/s42hirsch.pdf#page=1) give the coefficients of $E$ and $R$ as $6b(n)$ and $2b(n)+4b(n/4)$ respectively. Hence

$$
E=6\zeta L_{-3},\qquad R=2(1+2\cdot4^{-s})\zeta L_{-3}.
$$

On $s=1/2+it$ the extra factor $1+2\cdot4^{-s}$ vanishes at $t=(2j+1)\pi/(2\log 2)$. These equally spaced zeros come from selecting that subgrid. They disappear when we count only norms coprime to 6, since this removes the even-norm contribution.

Let $F(s)$ count dots of $R$ with $n=N(A,B)\equiv1\bmod6$. These are precisely the dots with $\gcd(n,6)=1$ because $n$ is a square modulo 3. For a quadratic character $\chi$ of conductor coprime to 6, or the constant character 1, denote the corresponding weighted sum by $F_\chi(s)$, weighting each dot by $\chi(n)$. The [Dirichlet series and Euler products](https://dlmf.nist.gov/25.15#i) give

$$
F_\chi(s)=2(1-4^{-s})(1-\chi(3)3^{-s})L(s,\chi)L(s,\chi\chi_{-3}).
$$

Indeed $b(n)\chi(n)$ is the convolution of $\chi$ and $\chi\chi_{-3}$. Removing the factors at 2 and 3 gives the two elementary multipliers. In particular $F=F_1$ contains $\zeta(s)$. All these identities extend by meromorphic continuation. On the critical line an ordinary finite cut of the defining series is not the continued value.

For $m=5,7$ let $F_m^-$ sum eligible dots and $F_m^+$ sum dots with nonzero square norm modulo $m$, both restricted to $n\equiv1\bmod6$. Set aside multiples of $m$. Then

$$
F_m^\pm=\frac{P_m F\ \pm F_{\lambda_m}}2,\qquad
P_5=1-5^{-2s},\qquad P_7=(1-7^{-s})^2.
$$

The $P_m$ delete the Euler factor at $m$ using $\chi_{-3}(5)=-1$ and $\chi_{-3}(7)=1$. By quadratic reciprocity $\lambda_5=\chi_5$ and $\lambda_7=\chi_{-7}$. The two signed differences consequently involve $L_5 L_{-15}$ and $L_{-7} L_{21}$, respectively.

**Prediction.** At each nontrivial Riemann zero $\rho$, $F_m^+(\rho)=-F_m^-(\rho)$. When nonzero, the two values have equal magnitude and opposite phase. The same cancellation occurs at zeros of $L_{-3}$. The combined transform contains both factors. This identifies a way the original zeros survive reassembly of the dots. The derivation does not predict any individual Riemann zero from the stretch rule.

For unrestricted $R$ the same formulas hold with $F_\chi$ replaced throughout by $2(1+2\cdot4^{-s})L(s,\chi)L(s,\chi\chi_{-3})$. For the full triangular grid they hold with $6L(s,\chi)L(s,\chi\chi_{-3})$ for the **norm-sign partition**, with eligibility interpreted in the integer grid above.

## Combining both scales

For signs $a,b\in\{-1,1\}$, the dots of $F$ with $\lambda_5(n)=a,\lambda_7(n)=b$ have series

$$
\frac14\left[
P_5P_7F+a(1+7^{-s})^2F_{\chi_5}
+bP_5 F_{\chi_{-7}}+ab F_{\chi_{-35}}
\right].
$$

The mixed term involves $L_{-35}L_{105}$. Each first-order term must omit multiples of the other prime, explaining the extra factors. Summing the four classes cancels the three signed terms. All sums include composites. Restricting to prime-valued dots or to complete rows changes the coefficients and removes this justification for cancellation.

## What changes for an entire prime row?

Require both old endpoints and all new interiors to give primes above 7. A complete fivefold row forces $2X+W=0\bmod7$. Indeed $N$ factors as $(A-2B)(A+2B)$ modulo 7. Each factor on $5X+iW$ has nonzero slope, and neither vanishes for $i=0,\ldots,5$. Both must vanish at 6. Thus $5X+6W=0\bmod7$ as claimed. The four interior norms are $12i^2\bmod5$ and $3(2i-5)^2\bmod7$. Together with $n\equiv1\bmod6$ they give

$$
97,\quad73,\quad73,\quad97\pmod{210}.
$$

All four dots are individually eligible at both scales. Nonetheless, a following 7 from any pair produces a multiple of 25 because some $j=1,\dots,6$ makes $7i+j=0\bmod5$ in $35X+(7i+j)W$.

For a complete sevenfold row put $t=\det(X,W)$, $d=(N(X+W)-N(X))/6$ and $u=7(d-2)+4i$. The case $5\mid t$ would make $X$ parallel to $W$ modulo 5 and force a multiple of 25. Otherwise $4N(7X+iW)=(7t)^2+3u^2$ gives $N(7X+iW)/t^2=1+2(u/t)^2\bmod5$. As $i$ runs from 1 through 5 this has residues $1,3,3,4,4$ in some order. The sixth repeats the first. Exactly two or three of the six dots are individually eligible at both scales. These local deductions establish necessary restrictions only.
