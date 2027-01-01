# Mixed periods with a small extra factor

**Result.** Let $q\in\{1,5,7,11,13\}$ and $a\ge0$. On the four-square residue model [defined here](PERIODIC.md), the variance of the sum of four copies of any real function bounded by 1 in absolute value at modulus $3^a q$ is at most $567176/59049$. For $a\ge4$ the 81-pattern attains the bound by ignoring $q$. In the prime-square experiment this upper bound transfers under the same assumptions of a fixed period and reflection symmetry. The result is a bound on detector sensitivity.

The argument uses the Chinese remainder theorem, the lifting estimates of [the original proof](PERIODIC.md) and a finite box check. The positive semidefinite certificate used for pure powers of three need not hold unchanged after mixing. The proof below uses extra information from signs.

## 1. Lift the comparison

Assume $a\ge4$, since lifting to $81q$ preserves the quadratic-shell distribution for smaller $a$. The residue system factors into independent shells modulo $3^a$ and $q$. Let $x$ and $y$ denote coordinates in these factors, respectively. All inner products are normalized uniform sums unless a weight is given. Let $\rho_A,\rho_B$ be pair densities relative to uniform measure, with corresponding single-coordinate densities $d_A,d_B$. Then the joint pair density is their product and $d=d_A d_B$. For $q=1$, use $\rho_B=d_B=1$.

Put $K=12\rho_A\rho_B-16d\otimes d$, where the product of pair densities means multiplication on independent factors. The objective is a variance of a linear function, so it is convex and some maximum on the cube occurs at a sign vector. Write $v=v(x)$ for the 81-pattern, $f=v(1-2z)$ with flips $z\in\{0,1\}$. Define
$$
D=v(Kv),\qquad L=\operatorname{diag}(D)-\operatorname{diag}(v)K\operatorname{diag}(v).
$$
One quarter of the variance loss from $v$ to $f$ is $\langle z,Lz\rangle$, because $z^2=z$. Also $L1=0$.

Subscript 0 replaces $3^a$ by 81, keeping $q$ fixed. With $B,S,T$ as in the original proof, set $e=1_B+(5/4)1_S+(1/3)1_T$, $b=v d_{A,0}d_B$. The same lift bounds give
$$
L\succeq L_0-R,\qquad
R=\operatorname{diag}(e d_B)+\tfrac1{10} b\otimes b.
$$

Indeed, in the edge bound on the change of the pair kernel, multiply the nonnegative bound by $\rho_B(y,y')$. Integrating the other endpoint gives $d_B(y)$. The diagonal changes acquire exactly this same factor since $v$ depends only on $x$. In the rank-one estimate, the change of $d$ is $\delta_A d_B$ and the Cauchy–Schwarz bound uses measure $d_B(y)$ in the extra coordinate, of total mass one. Multiplication by $v$ leaves the diagonal costs unchanged and replaces $d_0$ by $b$ in the rank-one cost. Thus all three estimates retain their constants.

Apply the inequality to $z-\alpha$ and optimize the arbitrary scalar $\alpha$. Since $L1=L_0 1=0$, with $r=R1$ we obtain
$$
\langle z,Lz\rangle\ \ge\
\left\langle z,\left(L_0-R+\frac{r\otimes r}{\langle1,r\rangle}\right)z\right\rangle .
$$

## 2. Reduce to seven cells times the extra coordinate

Use the following cells for $x\bmod81$, where $s=4-x^2$. Sizes are unweighted.

| Cell | Condition | Size | $v$ | $e$ | $c$ |
|---|---|---:|---:|---:|---:|
| 0 | $9\mid x$ | 9 | + | 1 | 0 |
| 1 | $3\mid x,\ 9\nmid x$ | 18 | + | 1 | 1 |
| 2 | $3\nmid x,\ 9\nmid s$ | 36 | − | 0 | 0 |
| 3 | $s=18\bmod27$ | 6 | + | 0 | 0 |
| 4 | $s=9\bmod27$ | 6 | − | 1/3 | 1/3 |
| 5 | $s=0\bmod81$ | 2 | + | 5/4 | 0 |
| 6 | $s=27,54\bmod81$ | 4 | − | 0 | 0 |

Group $y\bmod q$ into pairs $\{y,-y\}$, with 0 alone. Denote each product cell by $i$ and average $z$ uniformly in that cell to obtain $h_i\in[0,1]$.

In the 81-coordinate pair kernel every cell block is constant except the block between cells 1 and 4 and its transpose. This follows from the two-square counts in the original proof. For two units or two multiples of three the remaining target is a unit. For a multiple of three $x$ and a unit $x'$, the target is $s'-x^2$. The possible $x^2$ are 0 in cell 0 and $9,36,63\bmod81$ in cell 1. In cell 4 the values $s'$ are exactly $9,36,63\bmod81$. Thus in the exceptional block the pair density is $9/8$ when $s'=x^2\bmod81$ and zero otherwise. Each cell-1 row has two matches in cell 4, and each cell-4 row has six in cell 1. In all other blocks a fixed target valuation, or the zero residue, determines the common density. In particular all block row sums are constant within each cell. The $q$-kernel is constant on each sign-pair block.

Consequently $d_0,D_0,r$ are cell-constant, and the pair operator preserves cell-constant functions. Write $z=h+u$. In the pair term the cross terms vanish, and only the exceptional block can contribute to the quadratic term in $u$. With $2|u_1u_4|\le3u_1^2+u_4^2/3$ on its edges, the absolute cost in $12\rho_{A,0}\rho_B$ is bounded by $\langle c d_B,u^2\rangle$. The two coefficients are $(12\cdot9/8)(2/81)\cdot3=1$ and $(12\cdot9/8)(6/81)/3=1/3$. The cell average of $u^2$ is $h_i(1-h_i)$ since $z$ is binary.

Let $P_{ij}$ be the coarse pair probability mass, $m_i=\sum_jP_{ij}$ the marginal, and $t_i$ the unweighted cell fraction in $x$ times the marginal probability of the $y$ pair. In the following finite matrix formulas use cell masses $\beta_i=v_i m_i$, $r_i=e_i t_i+\beta_i\sum_j\beta_j/10$, with ordinary sums. Define
$$
J_{ij}=12v_i v_jP_{ij}-\tfrac{159}{10}\beta_i\beta_j
-\frac{r_i r_j}{\sum_k r_k}-1_{i=j}c_i t_i.
$$
Substitution in the previous bound gives
$$
\langle z,Lz\rangle\ \ge\ F(h)=
\sum_i (J1)_i h_i-h^{\mathsf T}Jh .
$$
Here all diagonal terms in $z^2$ used its cell mean $h_i$. The residual cost $-c_i t_i h_i(1-h_i)$ produces precisely the last diagonal change to $J$. We need only prove $F\ge0$ on the full real box.

## 3. Exact interval certificate

Run **mixed_check.py** with Python 3.10+ and no optimization flag. Passing a list of $q$ values checks only those cases. The matrices are computed from residue counts, then scaled to integer matrices by positive common denominators. All interval operations use integers with dyadic scale.

For a box with center $m$ and half-widths $w_i$, write $g=J1-2Jm$ and $a_i=\sum_{j\ne i}|J_{ij}|w_j$. Expanding the quadratic gives the lower bound
$$
F(m)-\sum_i w_i\big(|g_i|+a_i+\max(J_{ii},0)w_i\big).
$$
If this is nonnegative the box is certified. If $|g_i|\ge2a_i+2\max(0,-J_{ii})w_i$, the lower endpoint for $g_i\ge0$ or the upper endpoint otherwise minimizes in that coordinate for every fixed choice of all the others. For $J_{ii}<0$ this is monotonicity. For $J_{ii}\ge0$ compare the endpoints of a concave quadratic. Such replacements are valid sequentially because each holds over the entire original box. When neither check resolves a box, split a coordinate at its midpoint, or check just both endpoints if the coordinate is concave. The split selection affects runtime only.

| $q$ | Variables | Boxes | Maximum depth |
|---:|---:|---:|---:|
| 1 | 7 | 23 | 6 |
| 5 | 21 | 363 | 20 |
| 7 | 28 | 827 | 24 |
| 11 | 42 | 11,611 | 34 |
| 13 | 49 | 85,431 | 41 |

All checks returned nonnegative lower bounds on the terminal boxes. This is a computer-assisted mathematical argument. It does not establish uniqueness in the mixed family, historical priority or a rule forecasting primes.
