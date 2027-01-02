# Changing the factor cutoff close to primality

**Research draft.** At the original logarithmic radius the expected number of starts lost when a power cutoff increases is at most proportional to the change in the exponent, up to a vanishing error. This gives a sufficient test for genuine prime coverage even if the proposed lower bounds for retained counts themselves tend to zero. No such lower bounds near the endpoint are proved here.

The [thin-annulus refinement](annulus.md) gives a stronger remainder when the two exponents are very close. The [positive gap argument](gap.md) removes the additive error at the endpoint after excluding square readings. The [one-probe criterion](first-probe.md) uses a different estimate at a single fixed cutoff.

## 1. Statement

Use the [ten-prime setup](../README.md#definition-and-conjecture) and a uniform eligible prime step from the shell. Write $L=2\log S$, $0<t\le T$ with $T$ fixed and $R=\lfloor tL^5\rfloor$. Retain the usual size, distinctness and exclusion tests. For $0<\beta\le 1/2$ let $X_\beta$ count starts in $B_R$ at which every reading $n_i$ has no rational prime divisor at most $n_i^\beta$. Thus $X_{1/2}$ counts genuine hits. Write $(X)_j$ for a falling factorial.

For fixed $\beta_0>0$ and positive integer $j$, uniformly in $\beta_0\le\beta\le\gamma\le1/2$,

$$
 0\le\mathbb E\left[(X_\beta)_j-(X_\gamma)_j\right]
 \ll_{j,\beta_0,T} t^2(\gamma-\beta+1/L).                 \tag{1}
$$

With $j=1$ the bound controls the probability that the two sets of surviving starts differ anywhere in the full box. This couples all radii up to $R$, including the case of no hit. The same bound controls the total variation distance of the two distributions of these sets.

## 2. Proof

Assume $R\ge1$. Expand the difference as a count of ordered tuples of distinct starts. Mark one of at most $10j$ readings that passes the first cutoff and fails the second. Since $S^2<n_i<(12S)^2$ for large $S$, this supplies a prime divisor

$$
 S^{2\beta}<p\le 12S^{2\gamma}.
$$

For each fixed tuple use the $M$ distinct reading centers and exceptional weight $W(\Delta)$ from [RADIUS §§2–4](../prior/RADIUS.md#2-a-bound-for-multiple-successes). Retain a single representative per center for the small tests below. All initial readings and the step must avoid every prime through $D=\lfloor S^\xi\rfloor$ for $\xi=\min(\beta_0,1/20)$. The marked prime $p>D$ does not interfere with these tests.

For split $p$ the marked element $mZ+r\delta H$ lies in one of the two prime ideals above $p$. For either ideal this restricts $H$ to one class since $r\delta$ is invertible there. In $\mathcal O=\mathbb Z[(1+\delta)/2]$ take a generator $\pi$ of the ideal and write $H=H_0+\pi V$. We can enlarge the count by allowing every $V\in\mathcal O$ satisfying the required small tests and $|H|\le 2S$. In integral basis coordinates this region lies in a translated square of side $O(U)$ with $U=S/\sqrt p\gg\sqrt S$.

Use regular split primes $\ell\le D$ away from $\Delta$. Modulo $\ell$ the change from $V$ to $H$ is bijective since $\ell\ne p$, and the orders $\mathbb Z[\delta]$ and $\mathcal O$ have identical reductions at odd primes. In particular, the forbidden fraction is still $1-(1-(M+1)/\ell)^2$. The [sieve square](../prior/RADIUS.md#4-step-counts-for-a-fixed-tuple) applies in this square with the same denominator $G\gg_{j,\beta_0} L^{M+1}/W(\Delta)$. Indeed, the complete-block means are unchanged, incomplete blocks cost $O(UD^4)$ in total, and $D^4\ll U$. Since $G\ge1$, the survivor count is

$$
 \ll U^2/G \ll_{j,\beta_0} S^2 W(\Delta)/(p L^{M+1}).
$$

The sum of $1/p$ over the indicated interval is $O_{\beta_0}(\gamma-\beta+1/L)$ by Chebyshev's bound on each of $O(1+(\gamma-\beta)L)$ dyadic intervals.

For inert $p$ the entire marked element vanishes modulo $p\mathcal O$. There are $O((S/p+1)^2)$ possible steps. Summing even over all integers in the interval costs $O(S^{2-2\beta_0}+S)$, negligible after division by the prime-scale count $\asymp S^2/L$ and summation over at most $O_j(R^{2j})$ tuples. The resulting error is $O_{j,T}(t^2L^{10j+1}(S^{-2\beta_0}+S^{-1}))=o(t^2/L)$ even when $t$ varies. The ramified prime is outside the interval.

After division by the same denominator the split bound for each tuple is

$$
 \ll_{j,\beta_0}(\gamma-\beta+1/L) W(\Delta)/L^M .
$$

In a configuration with $b$ connected components of shared centers, $M\ge10b$ and the sum of $W$ is $O_j(R^{2b})$ by [RADIUS §3](../prior/RADIUS.md#3-uniform-bounds-on-exceptional-prime-factors). There are finitely many configurations. Summing gives (1) since $\sum_{b=1}^j t^{2b}\ll_{j,T}t^2$.

## 3. What lower bound would suffice?

Fix $t>0$, and write $a(\beta)=\liminf_{S\to\infty}\mathbb E X_\beta$. The uniform estimate gives

$$
 0\le a(\beta)-a(1/2)\ll_t 1/2-\beta\qquad (1/3\le\beta<1/2).
$$

Hence positive lower limiting genuine coverage is equivalent to

$$
 \limsup_{\epsilon\downarrow0} \frac{a(1/2-\epsilon)}{\epsilon}=\infty.
$$

Indeed positive genuine coverage implies positive genuine mean in the limit inferior. In the reverse direction the displayed bound forces $a(1/2)>0$, and [the genuine second moment bound](../prior/PRIME_UPPER.md#1-result-and-its-use) gives positive coverage by Cauchy–Schwarz. For example a lower bound $c_t\sqrt{\epsilon}$ along a sequence of fixed exponents approaching the endpoint would suffice. Positivity at a single exponent well below $1/2$ gives no such inference. For the full conjecture it would suffice, at each fixed $t$, to establish the predicted void probability up to errors tending to zero in the iterated limit, first $S\to\infty$ and then $\epsilon\downarrow0$. The small-cutoff theorems do not reach that range.
