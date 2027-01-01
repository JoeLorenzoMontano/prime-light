# Adding arbitrary prime factors at least 41

**Theorem.** Let $M=3^a q$, with $a\ge0$, where every prime factor of $q$ is at least 41. On the uniform residue sphere $\mathcal S_M$ the variance of $\sum_i f(X_i)$ for any $|f|\le1$ is at most $567176/59049$. For $a\ge4$ the only maximizing functions are the two signs of the original period-81 pattern pulled back to $M$. For $a<4$ the inequality is strict.

The same conclusion about the optimal limiting scaled phase threshold follows for the [centered, reflection-symmetric model](../PERIODIC.md) with each such period held fixed. The proof uses the preceding [prime-power bound](README.md). It does not cover auxiliary factors smaller than 41.

## 1. Reduction to a weighted row inequality

We can lift $a$ to $\max(a,4)$ without changing the variance, because all solutions lift the same number of times. Denote the power of three after this step by $m$. Use the notation in [the period-81 argument](../PERIODIC.md), in particular the uniform inner product on residues modulo $m$, the pair density $\rho$, the one-coordinate density $d$ and the optimizing sign $v$. Put

$$
D=v\big(12\rho v-16d\langle d,v\rangle\big).
$$

By the earlier argument, $\operatorname{diag}(D)-12\rho+16d\otimes d$ is positive semidefinite with kernel spanned by $v$. Also $D>0$.

The two residue spheres on $m$ and $q$ are independent under the Chinese remainder theorem. Use an orthonormal eigenbasis $e_j$ for the conditional operator on the $q$ component, with inner product in its marginal probability measure, $e_0=1$ and eigenvalues $\lambda_j$. For $q=1$ this basis contains only the constant. Expand $f(x,y)=\sum_j f_j(x)e_j(y)$. Then $\sum_j f_j(x)^2\le1$ pointwise by the assumed bound on $f$. Expansion of the variance gives

$$
4\sum_j \langle d,f_j^2\rangle
+12\sum_j \lambda_j \langle f_j,\rho f_j\rangle
-16\langle d,f_0\rangle^2.
$$

For $j>0$, we have $|\lambda_j|\le1/21$. Indeed, each auxiliary prime $\ell$ has $\ell+\chi_\ell(-1)\ge42$ because $\chi_{41}(-1)=1$. It suffices to find a positive function $u$ on the $m$ component satisfying

$$
D(x)u(x)>\frac47 (\rho u)(x)\qquad\text{for all }x.
$$

To see this, apply $2|z_x z_y|\le z_x^2 u_y/u_x+z_y^2 u_x/u_y$ and symmetry of the nonnegative kernel $\rho$. For every nonzero $z$ and $j>0$,

$$
12\lambda_j\langle z,\rho z\rangle
\le\frac47\left\langle z^2,\frac{\rho u}{u}\right\rangle
<\langle D,z^2\rangle.
$$

For $j=0$ the corresponding weak bound including the mean term follows from the period-81 argument. The entire variance is at most $\langle 4d+D,1\rangle=567176/59049$. Equality forces all $f_j$ with $j>0$ to vanish. It then requires $f_0$ to equal $v$ or $-v$.

## 2. A six-value positive weight for every lift

For $r=4-x^2$, use the following table in order. The listed weights are a certificate chosen for the inequalities, with no optimality claimed for the choice 41.

| Condition | $u(x)$ | $v(x)$ |
|---|---:|---:|
| $3\mid x$ | 1 | +1 |
| $3\nmid x$ and $9\nmid r$ | 2 | −1 |
| $r\equiv18\pmod{27}$ | 4 | +1 |
| $r\equiv9\pmod{27}$ | 7 | −1 |
| $81\mid r$ | 8 | +1 |
| $r\equiv27$ or $54\pmod{81}$ | 165 | −1 |

Use subscript 0 for quantities at modulus 81 pulled back to $m$. The prior lift analysis gives $\delta=d-d_0$ supported on $S=\{x\equiv\pm2\bmod81\}$ with $|\delta|\le1/24$. Also $\Delta=\rho-\rho_0$ vanishes except at $x^2+y^2\equiv4\bmod81$. For a unit $x$, all possible $y$ here are divisible by 3, where $u(y)=v(y)=1$. For $3\mid x$, the two possible $y$ classes are negatives of each other, so their $u$ values agree and their $v$ values agree. In this latter case $\delta(x)=0$. Hence both $\Delta u=\delta$ and $\Delta v=\delta$.

Since $\langle d,v\rangle=\langle d_0,v\rangle=-50/243$ and $v=1$ on $S$, we have $D-D_0=(12+800/243)\delta$. Consequently

$$
Du-\frac47\rho u\ \ge\ D_0u-\frac47\rho_0u
-\frac{1_S}{24}\left|(12+800/243)u-4/7\right|.
$$

The minimum of the right-hand side over the 81 classes is $424/1701>0$. Run [mixed.py](mixed.py) with Python 3 to check this using exact fractions and direct pair counts. Thus the requirement in Section 1 holds for every lift.

Finally, $v$ has different values at $2$ and $29$ modulo 81, even though they agree modulo 27. If $a<4$, the pulled-back function from $3^a q$ cannot distinguish these coordinates with the auxiliary component fixed. This rules out equality in that case.
