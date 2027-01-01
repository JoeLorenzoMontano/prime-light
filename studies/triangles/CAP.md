# Mixing a power of three with any one extra odd prime

**Result.** On the residue sphere of [the 81-mode proof](PERIODIC.md), a modulus $3^a\ell$ with $a\ge0$ and **any** odd prime $\ell\ne3$ gives variance at most $567176/59049$. At $a\ge4$ this bound is attained by the period-81 rule alone. For $\ell\equiv3\bmod4$ and $\ell\ge11$ we can even replace $\ell$ by any positive power of $\ell$. In the wave model, this gives the same limiting bound under the fixed-period and reflection assumptions of that proof. We make no claim of uniqueness for this extension.

For $\ell=5,7$ use the [direct mixed certificate](MIXED.md). To treat the rest we give two sufficient tests. They also apply to a general odd auxiliary modulus $q$ prime to 3 whenever the numerical hypotheses are met.

## 1. Two ways to control the extra factor

Use the probability law of $(Y,Y')$, the first two coordinates on the residue sphere modulo $q$, with common marginal $\pi$. Write $\lambda$ for an upper bound on the absolute values of the nonconstant eigenvalues of the conditional operator, acting on $L^2(\pi)$. Suppose also that
$$
\Pr(Y=y,Y'=z)\le c\,\pi(y)\pi(z)
$$
for all $y,z$. The check below works when $(\lambda,c)$ is bounded componentwise by $(1/7,2)$ or $(1/5,4/3)$.

Here is why these tests cover the stated primes. Use the [prime-power bounds and notation](periods/README.md). For $q=\ell^j$, the pair-to-product ratio is
$$
\frac{(1-1/\ell^2)w_j(4-y^2-z^2)}
{g_j(4-y^2)g_j(4-z^2)}.
$$
When $\ell\equiv3\bmod4$, $w_j\le1+1/\ell$ and $g_j\ge1-1/\ell$. Hence $c=(\ell+1)^2/(\ell(\ell-1))$ suffices. At $\ell\ge11$ this is at most $4/3$ and $\lambda\le2/(\ell-1)\le1/5$.

For $\ell\equiv1\bmod4$, $\ell\ge13$, use only $j=1$. When $4-y^2-z^2\ne0$ in the field, $w_1=1-1/\ell$, giving a ratio at most $1+1/\ell$. Otherwise $w_1=2-1/\ell$. The two arguments of $g_1$ are then squares, at least one nonzero, giving product at least $1+1/\ell$. The ratio is at most $(2-1/\ell)(1-1/\ell)<2$. Also $\lambda\le2/(\ell+1)\le1/7$.

## 2. A seven-variable bound

Begin with the seven-cell reduction in [MIXED.md](MIXED.md). Write $h_i(y)$ for the flip fraction in 81-cell $i$ conditional on the extra coordinate $y$. It lies in $[0,1]$. Let $x_i=\mathbb E h_i(Y)$ and $U_i=x_i(1-x_i)$. Let $A$ be the probability-normalized seven-by-seven matrix $J$ from that reduction at auxiliary modulus 1. Let $P_{ij}$ be the pair mass of the two 81-cells alone, $C_{ij}=12v_i v_j P_{ij}$, and $D=A1$.

In the lower bound for one quarter of the variance loss, replacing $h_i(y)$ by $x_i$ leaves all linear and global rank-one terms unchanged. The positive diagonal quadratic from the cell residual cost can only decrease, by Jensen. The pair term contributes an additional negative covariance. Thus a sufficient lower bound is
$$
x\cdot D-x^{\mathsf T}Ax-\sum_{i,j}C_{ij}\operatorname{Cov}\big(h_i(Y),h_j(Y')\big).
$$

For each ordered pair the quantity subtracted is at most
$$
|C_{ij}|\min\left\{
\lambda\sqrt{U_iU_j},\quad
\kappa_{ij}x_ix_j,\quad
\kappa_{ij}(1-x_i)(1-x_j)\right\},
\qquad
\kappa_{ij}=
\begin{cases}c-1&C_{ij}>0,\\1&C_{ij}\le0.\end{cases}
$$
The first bound uses the spectral norm on centered functions and $\operatorname{Var}h_i\le U_i$. The second uses the density cap for positive $C_{ij}$ and nonnegativity of both functions for negative $C_{ij}$. The third uses the same reasoning on $1-h_i$ and $1-h_j$, which preserves covariance.

## 3. Finite rational verification

Run **cap_check.py** with **mixed_check.py** in the same directory using Python 3.10+ without optimization flags. It recovers the positive scaling of $A$ by the known seventh row sum $(40/729)(4/81)$. Simultaneously complementing every flip preserves the bound, so $0\le x_0\le1/2$ suffices.

In each dyadic box choose one of the three valid covariance bounds for every pair. The choice uses the box center solely to select a convenient bound. In the first bound replace the radical for $i\ne j$ by $(tU_i+U_j/t)/2$ for a positive dyadic $t$. This is valid everywhere by the arithmetic–geometric mean inequality. On the diagonal use $U_i$ itself. The resulting lower bound is a quadratic on the whole box.

The program checks that quadratic with the center, width and endpoint tests of [the direct certificate](MIXED.md). A box with an inconclusive bound is subdivided in its **original** coordinates, since endpoint replacements hold only for the temporary quadratic. All comparisons and evaluations use rational arithmetic.

| Spectral bound | Density bound | Boxes checked | Maximum depth |
|---:|---:|---:|---:|
| 1/7 | 2 | 477 | 29 |
| 1/5 | 4/3 | 299 | 28 |

The checks show that the extra prime cannot lower the limiting failure angle below the period-81 limit. This statement concerns an asymptotic class of detector perturbations. It does not imply that every finite input behaves in the same order.
