# How close can any fixed periodic pattern get?

Take the centered unit-gain model of [PHASE.md](../PHASE.md). At each prime square $p^2$ let $T_M(p)$ be the smallest per-mode phase budget that allows the detector to mistake that square for a prime, when offsets repeat every $M$ triangular modes. Use infinity if no such offsets exist. Real offsets can have **any** values in the interval and can depend on $p$. There is no reflection assumption in this note.

**Result.** Put $V_*=567176/59049$. For every fixed positive integer $M$,

$$
\liminf_{p\to\infty}\sqrt p\,T_M(p)
\ \ge\ \sqrt{\frac{2}{V_*+293/4050}}
=0.454603668\ldots
$$

The earlier period-81 pattern achieves $0.456312482\ldots$ in the limit. Its ratio to this lower bound is below **1.004**. For $3\nmid M$ we obtain the stronger lower bound $0.5$. The limits here run through primes. Small budgets mean greater sensitivity.

These quantifiers matter. We choose the period before sending the prime to infinity. This bound does not cover $M$ growing with $p$ or prove that 81 is globally optimal. The constants do not guarantee an error tolerance at any particular finite input. This is a research argument with rational computer checks, open to external review.

## 1. Reducing the detector to a finite variance

Each contributing ordered quartet of nonnegative indices $k_i$ gives positive odd $x_i=2k_i+1$ with $\sum x_i^2=4p^2$. A period-$M$ assignment on $k$ is exactly a function on odd residues modulo $B=2M$. Write the residual phase as $\epsilon f(x)$ with $|f|\le1$. The uniform limiting residue law on positive solutions, proved in [TRANSFER.md](TRANSFER.md), has two independent components.

* The odd part of $M$ gives a uniform four-square residue vector of norm squared 4 after dividing by $p$ modulo that odd part.
* The power of two gives uniform odd coordinates with every pair independent. It thus contributes a conditional averaging operator with all nonconstant eigenvalues zero.

The phase variance involves only single-coordinate and two-coordinate probabilities. For fixed $M$ the approximation error tends to zero uniformly over the bounded phase assignments. Section 2 of [PERIODIC.md](../PERIODIC.md) shows why an upper bound $V$ for this variance gives a lower bound $\sqrt{2/V}$ for the scaled crossing. Briefly, the squared relative amplitude starts at $1-\epsilon^2 V+O(\epsilon^4)$, and the squared cutoff is $1-2/p+O(1/p^2)$. The Taylor remainder is uniform because a sum of four normalized phases has magnitude at most four.

For $3\nmid M$ the [conditional spectrum bound](README.md) immediately gives $V\le8$, including the independent power-of-two component. For general $M$ we next sharpen just the **positive** side of that bound.

## 2. A one-sided spectral estimate at 5 and 7

For every auxiliary factor coprime to three, the eigenvalues $\lambda$ off the constants satisfy

$$
-\tfrac13\le \lambda\le \tfrac{237}{1000}.
$$

The lower bound and the case of primes at least 11 follow from [the prime-power argument](README.md). Products follow by tensoring the conditional eigenbases, since two negative factors have product at most $1/9$. It remains to verify the upper bound for powers of $\ell=5,7$.

Use the normalized two- and three-square counts $w_j,g_j$ from that argument at level $j$. Write $W_j(x,y)=w_j(4-x^2-y^2)$ and $G_j(x)=g_j(4-x^2)$ and use uniform normalized averages so $W_j1=G_j$. In these equations the kernel acts by averaging over its second argument. Put $b=237/1000$. It suffices that

$$
Q(f)=b\langle G_a,f^2\rangle-\langle f,W_a f\rangle\ge0
\quad\text{when }\langle G_a,f\rangle=0.
$$

At level 3 we use stronger constants $b_0=0.15$ for 5 and $b_0=0.232$ for 7. The script [universal.py](universal.py) checks that
$b_0\operatorname{diag}(G_3)-W_3+G_3\otimes G_3$ is positive definite. It groups $x$ by $x^2$ modulo $\ell^3$. On the complement of cell-constant functions only the positive diagonal remains. On the cells, with sizes $n_i$ and $q=\ell^3$, the symmetric matrix of the quadratic form has entries

$$
1_{i=j}\, b_0 n_i g_3(4-i)/q
+ n_i n_j \left(g_3(4-i)g_3(4-j)-w_3(4-i-j)\right)/q^2.
$$

All 53 and 151 leading principal minors respectively are positive by exact integer elimination after clearing denominators. The rank-one term vanishes on the required mean-zero space. Lower levels inherit the result by uniform lifting of the four-square residue solutions, since the norm 4 is a unit.

### Tail estimate for all higher levels

Pull the coarse quantities back to level $a>3$. The full four-square law projects exactly to the level-3 law, since each solution has $\ell^3$ lifts per level and the marginal normalization $\langle G_j,1\rangle=1-\ell^{-2}$ is fixed. By the triple recurrence, $G_a-G_3$ vanishes unless $\ell^3\mid4-x^2$, and its absolute value is at most $\ell^{-2}$ even there.

For the pair kernel let $c=1-\chi_\ell(-1)/\ell$. The increment $W_{j+1}-W_j$ vanishes unless $x^2+y^2=4\bmod\ell^j$, a set of uniform pair probability $c/\ell^j$. Conditional on such a pair, the next digit of the remaining target is uniform since one of $x,y$ is a unit. The two-square recurrence gives the increment as plus or minus $(1_{\mathrm{digit}=0}-1/\ell)$, with the overall sign fixed at each level. Thus the increment has conditional mean zero and variance $(\ell-1)/\ell^2$ on that set. Successive increments are orthogonal in the uniform pair measure. Hence the operator norm is bounded by the Hilbert–Schmidt norm, which satisfies

$$
\|W_a-W_3\|_{\rm HS}^2
\le\sum_{j=3}^{\infty}\frac{c}{\ell^j}\frac{\ell-1}{\ell^2}
=\frac{c}{\ell^4}.
$$

Take $t=0.036$ at 5 and $t=0.022$ at 7 as upper bounds on the norm. Subtract a constant $h$ from the original mean-zero $f$ so its uniform average $u$ on each coarse fiber satisfies $\langle G_3,u\rangle=0$. This is allowed since $Q(f-h)=Q(f)+(b-1)h^2\langle G_a,1\rangle\le Q(f)$. Write $f-h=u+z$. The uniform mean of $z$ vanishes in each fiber. The $u,u$ terms project exactly to level 3. In cross terms only the tails remain, and $W_3 z=0$. With $g_{\min}=1-1/\ell$ we obtain

$$
Q(f-h)\ge (b-b_0)g_{\min}\|u\|^2
-2(t+b/\ell^2)\|u\|\|z\|+(bg_{\min}-t)\|z\|^2.
$$

Both diagonal coefficients and the determinant are positive. The exact determinants are $5388831/625000000$ and $26947/480200000$ respectively. This completes the eigenvalue estimate.

## 3. Combining with arbitrary powers of three

Lift the three-part to $m=3^{\max(4,v_3(M))}$. Use the notation of [MIXED.md](MIXED.md). In particular $\rho,d$ are the two-coordinate and one-coordinate densities on the three-part, $v$ the period-81 sign rule, and $D=v(12\rho v-16d\langle d,v\rangle)$. The old certificate gives $\operatorname{diag}(D)-12\rho+16d\otimes d\succeq0$ and $\langle 4d+D,1\rangle=V_*$.

Expand the function in the auxiliary conditional eigenbasis, writing the coefficients $f_j(x)$ with $j=0$ the constant auxiliary term. Pointwise $\sum_j f_j(x)^2\le1$. The variance is

$$
4\sum_j\langle d,f_j^2\rangle+
12\sum_j\lambda_j\langle f_j,\rho f_j\rangle
-16\langle d,f_0\rangle^2.
$$

For the nonconstant terms we allow a small diagonal increment $E$ in the old certificate. The following exhaustive table gives the two positive test weights and the increment. Let $r=4-x^2$.

| Condition | $u_+$ | $u_-$ | $E$ |
|---|---:|---:|---:|
| $9\mid x$ | 80 | 60 | 0 |
| $3\mid x$ but $9\nmid x$ | 78 | 10 | 0 |
| $3\nmid x$ and $9\nmid r$ | 257 | 15 | 0 |
| $r=18\bmod27$ | 576 | 10 | 0 |
| $r=9\bmod27$ | 1000 | 10 | 0.03 |
| $r=0\bmod81$ | 1000 | 30 | 0.18 |
| $r=27,54\bmod81$ | 1000 | 1000 | 1.33 |

Both $\rho$ and $J=3/2-\rho$ have nonnegative entries as density kernels, by the two-square bound at 3. The script checks

$$
(D+E)u_+ \ge 2.844\,\rho u_+,\qquad
(D+E)u_- \ge 4J u_- .
$$

It suffices to check the 81 classes with the following allowance. Section 5 of [PERIODIC.md](../PERIODIC.md) gives $\delta=d-d_0$ supported at $81\mid r$ with $|\delta|\le1/24$, and $D-D_0=(12+800/243)\delta$. The change in $\rho u$ is $\delta u(0)$. In a unit row all affected columns lie either entirely in $9\mid y$ or entirely in $3\mid y,9\nmid y$, with only the former possible on the support of $\delta$. In a nonunit row both affected column classes are opposite residues with equal weights and the row change sums to zero. The change for $Ju$ has opposite sign. Testing both endpoints of the possible change therefore covers all lifts.

The weighted inequality $2|z_x z_y|\le z_x^2 u_y/u_x+z_y^2 u_x/u_y$ bounds the quadratic form of each nonnegative kernel by its weighted row ratios. For $0\le\lambda_j\le0.237$ use $\rho$ and $12(0.237)=2.844$. For $\lambda_j<0$, a nonnegative $\langle z,\rho z\rangle$ costs nothing. Otherwise $12\lambda_j\langle z,\rho z\rangle\le4\langle z,J z\rangle$, since the constant kernel is positive semidefinite. In both cases the contribution is at most $\langle D+E,z^2\rangle$. The constant auxiliary term has the stronger bound with no $E$ by the old certificate.

Finally sum over $j$ and use $\sum_j f_j^2\le1$. The variance is at most $V_*+\langle E,1\rangle$. The three nonzero costs occur on 6, 2 and 4 residues modulo 81, respectively. This gives $\langle E,1\rangle=293/4050$ and the claimed threshold bound.

Run `python -B universal.py` inside this folder. No floating-point eigenvalue test is needed. The output decimal for the final square root is only for display. The exact certificate bounds a mathematical model, independent of any claimed hardware performance.
