# Why every fixed odd period coprime to 3 loses to the 81-mode pattern

Use the finite model in [the period-81 argument](../PERIODIC.md). Take $M>1$ odd and not divisible by 3. Let $X$ be uniform on quadruples modulo $M$ satisfying $X_1^2+X_2^2+X_3^2+X_4^2=4$. Write $P$ for the conditional expectation operator
$$
(Pf)(x)=\mathbb E[f(X_2)\mid X_1=x].
$$

**Theorem.** The eigenvalues on the orthogonal complement of constants in the marginal probability measure lie in $[-b,b]$, where

$$
b=\max_{\ell\mid M}\frac{2}{\ell+\chi_\ell(-1)}\le\frac13.
$$

Here the maximum runs over prime divisors, and $\chi_\ell$ is the quadratic character modulo $\ell$, with $\chi_\ell(0)=0$. Consequently every real function with $|f|\le1$ satisfies

$$
\operatorname{Var}\Big(\sum_{i=1}^4 f(X_i)\Big)
\le (4+12b)\operatorname{Var}(f(X_1))\le 8.
$$

This is a sufficient bound. We do not claim it is sharp. It is strictly less than the period-81 variance $567176/59049$. For fixed reflection-symmetric periods applied to the centered phase detector at growing prime squares $p^2$, the [equidistribution and first-crossing argument](../PERIODIC.md) gives $\liminf\sqrt p\,\epsilon_{\mathrm{first}}\ge1/2$. Indeed, for sufficiently large $p$ we have $p\nmid M$, so the same reduction works. The statement is uniform over choices of the phase vector for that fixed period. It does not rule out periods with both a factor of 3 and another prime, periods growing with $p$, or nonsymmetric phases in the original positive-index problem.

The [mixed-period proof](MIXED.md) also handles any power of three multiplied by factors whose primes are at least 41.

## Elementary local counts

Let $q=\ell^a$ for an odd prime $\ell$. Let $w_a(r)$ be the number of solutions to $u^2+v^2=r$ modulo $q$, divided by $q$. Similarly let $g_a(r)$ count triples with sum of squares $r$, divided by $q^2$. Set $w_0=g_0=1$, $h=\chi_\ell(-1)$ and $c=1-h/\ell$. We will use

$$
w_a(r)=c\quad(\ell\nmid r),\qquad
h(w_a(r)-c)\ge0,\qquad
1-1/\ell\le g_a(r)\le1+1/\ell.
$$

For a unit $r$ modulo $\ell$, the number of solutions to $u^2-v^2=r$ is $\ell-1$ by choosing $u-v$ nonzero and setting $u+v=r/(u-v)$. Hence $\sum_u\chi_\ell(u^2-r)=-1$. The number of solutions to $u^2+v^2=r$ is $\ell-h$ for $r\ne0$ and $\ell+(\ell-1)h$ for $r=0$ modulo $\ell$. Summing this count over $r-z^2$ for $z$ modulo $\ell$ gives $\ell^2+\ell\chi_\ell(-r)$ triples.

Each solution in $k$ variables with a unit coordinate lifts to exactly $\ell^{k-1}$ solutions at the next level, for any lift of the target. Fix the new digits of $k-1$ coordinates and the digit of the remaining unit coordinate is uniquely determined because twice that coordinate is invertible. Thus the normalized counts at units remain unchanged. For $a\ge2$ and $\ell\mid r$, the all-zero vector modulo $\ell$ contributes through solutions whose coordinates are divisible by $\ell$. These exist only for $\ell^2\mid r$. Dividing the variables by $\ell$ leaves a congruence at level $a-2$ and one free digit per variable. Therefore

$$
\begin{aligned}
w_a(r)&=(1+h)(1-1/\ell)+1_{\ell^2\mid r}w_{a-2}(r/\ell^2),\\
g_a(r)&=1-1/\ell^2+1_{\ell^2\mid r}g_{a-2}(r/\ell^2)/\ell.
\end{aligned}
$$

The second term on each line is omitted if $\ell^2\nmid r$. When $h=1$, the first term of $w_a$ is $2c$ on multiples of $\ell$. When $h=-1$, it is zero. These observations, the level-one counts and induction give all three asserted bounds, including the upper triple bound $1-1/\ell^2+(1+1/\ell)/\ell=1+1/\ell$.

## Bounding the operator

On this local component put $g_x=g_a(4-x^2)$. The marginal distribution is proportional to $g_x$ and the conditional matrix is

$$
P(x,y)=\frac{w_a(4-x^2-y^2)}{qg_x}.
$$

Since $g_xP(x,y)=g_yP(y,x)$, the matrix is self-adjoint in the marginal inner product. Subtract the rank-one matrix $B(x,y)=c/(qg_x)$. It is positive semidefinite in that same inner product because its quadratic form is a positive constant times $(\sum_x f(x))^2$. The entries of $P-B$ have a common weak sign. The sum of their absolute values in row $x$ is thus

$$
|1-c/g_x|\le
\begin{cases}
2/(\ell+1),&h=1,\\
2/(\ell-1),&h=-1.
\end{cases}
$$

Every eigenvalue of $P-B$ has modulus at most this bound by taking the maximum absolute coordinate of an eigenvector. Adding $B$ cannot lower the bottom of the spectrum. At most one eigenvalue of $P$ can exceed the bound, since otherwise the span of two corresponding eigenvectors would contain a nonzero vector with $\sum_x f(x)=0$, contradicting the bound for $P-B$. The row-stochastic matrix $P$ already has eigenvalue 1 on the constants. For $\ell\ge5$ we have $\ell+h\ge6$ by the quadratic character of $-1$, proving the claim locally.

Finally, prime-power components under the Chinese remainder theorem are independent, so their conditional matrices combine by tensor product. Products of local orthonormal eigenfunctions give an orthonormal eigenbasis. Every nonconstant basis function includes a nonconstant local factor, so the product eigenvalue is bounded by $b$ in modulus. For $f_0=f-\mathbb E f(X_1)$ exchangeability gives
$$
\operatorname{Var}\Big(\sum_i f(X_i)\Big)=4\langle f_0,f_0\rangle+12\langle f_0,Pf_0\rangle,
$$
which proves the variance bound.

## Reproduction

Run `python -B check.py` with the Python standard library. It checks the exact local recurrences against direct counts, the rank-one row bounds and two examples of the tensor identity. The proof above covers arbitrarily large fixed odd periods coprime to 3.
