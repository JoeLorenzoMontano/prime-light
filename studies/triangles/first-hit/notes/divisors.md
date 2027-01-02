# A signed divisor average for the ten-prime first-hit law

**Research draft.** The quantity to be estimated below uses a prime scale and divisibility tests on the readings. It never asks whether a reading is prime. The cutoff goes close enough to the square root of the readings that estimating the average may be as hard as the original problem. The reduction gives a precise target. Its decisive estimate is open.

## 1. What the missing estimate must say

Use the ten positions and notation of [the empty-box calculation](correction.md). Draw $h\equiv1\bmod6$ uniformly from the primes in $(S^2,4S^2]$ and write $H=c+d\sqrt{-3}$ with $c,d>0$ and norm $h$. For every expectation here, including the signed statistic, draw uniformly from the four representatives obtained by negating and conjugating this step. The unmarked counts and genuine void probability are unchanged by this convention. Conjugation can exchange the two split fields, so individual terms of the ordered expansion need not be invariant. For fixed $t>0$ let

$$
 L=2\log S,\quad R=tL^5,\quad T=2C_{10}t^2,\quad x=L^{34},\quad y=S/2 .
$$

The comparison requires $x<y$ and is asymptotic. Let $V_S(t)$ be the chance of no genuine ten-prime start in $B_R$. For a start $v$ let $J_z(v)$ indicate that none of its readings has a rational prime divisor $\le z$. These indicators do **not** test equality of values. Write $n=|B_R|$.

Over each rational prime $x<p\le y$ test the two residue fields of size $p$ if it splits, or the one field of size $p^2$ if inert. Order these fields by increasing prime, breaking split ties in either fixed order. For each field $F$ of size $Q_F$ use

* $I_{v,F}=1$ if at least one of the ten arguments $mZ_v+r\sqrt{-3}H$ is zero in $F$, and zero otherwise.
* $J_{<F}(v)$ indicates passage through $x$ and through all fields earlier than $F$.
* $b_F=10/(Q_F-1)$, $w_F=\prod_{E>F}(1-b_E)$ and $W=\prod_F(1-b_F)$.

All centers $(m/r)Z_v$ are distinct and nonzero within a start. Norms of nonzero differences of centers, including the origin, after clearing denominators, are $O_t(L^{10})$. Therefore, above $x$, distinct centers always forbid different nonzero step residues. The ten forbidden classes give the exact fraction $b_F$ for a uniform unit in that field.

A competitor of $v$ is a start with no common center with $v$. Let $N_{v,F}$ count competitors passing all divisor tests through $y$ with just field $F$ omitted. Use

$$
 \lambda_S=W n\prod_{p\le x}v_{2,p},\qquad
 G_\lambda(j)=\int_0^1 u^j e^{-\lambda u}\,du .
$$

Here $v_{2,p}$ is the depth-two local fraction from [§1](correction.md). Define the signed statistic

$$
 \mathcal D_S(t)=\mathbb E\sum_{v\in B_R}\sum_F
 w_F J_{<F}(v)(I_{v,F}-b_F)G_{\lambda_S}(N_{v,F}).
$$

The exclusion of the marked field from the competitor count matters. **No other factor in its summand consults that field for a divisibility test.** For independent unit residues the conditional mean of the centered factor is exactly zero. The step being a genuine prime can change this.

**Proposed reduction.** With constants depending on fixed $t$,

$$
 \boxed{V_S(t)=e^{-\lambda_S}+\mathcal D_S(t)+O_t(1/L),\qquad
 \lambda_S\longrightarrow c_{10}T,\quad c_{10}=(2e^{-\gamma})^{10}.} \tag{1}
$$

Consequently the unproved ten-prime law is equivalent to

$$
 \boxed{\mathcal D_S(t)\longrightarrow e^{-T}-e^{-c_{10}T}
       \quad\text{for each fixed }t>0.} \tag{2}
$$

Here $\gamma$ is Euler's constant. Uniformly $\log h/L\to1$, so monotonicity and continuity give the equivalent statement using $\log h$ in the radius. At $T=\log 2$, $c_{10}\approx3.18775$. Uniform independent thinning gives an empty fraction about **0.10975**. The target is **0.5**, requiring a **positive correction of about 0.39025**. Those numbers describe the model comparison in the limit. They are not measurements on the finite samples. An argument proving that the signed statistic tends to zero would contradict the proposed law.

## 2. The inner count is concentrated

Let $A=\sum_v J_x(v)$. Write $L_z=\rho^{-1}\prod_{p\le z}t_p$ as in the preceding note. The Euler products give

$$
 W=(L_x/L_y)^{10}(1+O(1/x)),\qquad L_z\sim e^\gamma\log z .
$$

For the first statement compare $1-10/(Q-1)$ to $(1-1/Q)^{10}$ field by field. For the second, $t_p=(1-1/p)^{-1}(1-\chi_{-3}(p)/p)^{-1}$, where $\chi_{-3}$ is the nonprincipal character modulo 3. Apply Mertens' product theorem and the convergent character product $L(1,\chi_{-3})=\rho$ (also given by integrating $1/(1+u+u^2)$ from 0 to 1). Convergence of the character product follows from the prime number theorem in the two reduced progressions with its classical error term. Since $\prod_{p\le x}v_{2,p}=C_{10,x}/L_x^{10}$ and $n\sim2t^2 L^{10}$, this gives the limit in (1).

We need a more precise estimate with the **finite** normalization,

$$
 \mathbb E|WA-\lambda_S|\ll_t L^{-4}. \tag{3}
$$

First use independent unit steps through $x$. By [the finite selection formula and boundary estimate](correction.md#3-resolving-the-boundary-of-the-grid), the mean of $A$ is $(n+O(R))\prod_{p\le x}v_{2,p}$. The argument through formula (4) and the estimate for $N_1$ there are uniform in the cutoff and do not require $R\asymp L_x^5$. The variance is $O_\eta(R^{2+\eta})$ by [the variance estimate](correction.md#2-a-variance-bound-from-averaging-over-two-starts).

The same first two raw moments hold with additive error $O_B(L^{-B})$ for every fixed $B$ on genuine prime steps. To see this, for one or two starts test 2 and 3 deterministically and use Bonferroni over all remaining failed fields through $x$ to consecutive orders $m-1,m$ with $m=\lceil\log L\rceil$. The independent expected number of failures is $O(1+\log\log x)$ by summing $20/(Q-1)$. The independent gap is at most $(O(1+\log\log x)/m)^m$, smaller than every fixed negative power of $L$. The squarefree ideal recording a selected subset has norm at most $x^{2m}\le S^{1/2}$ eventually. Each such ideal arises once per expansion and contributes at most $20^m$ unit classes. Apply the [prime-step distribution bound](../prior/BOUNDED_FACTORS.md#2-what-the-distribution-theorem-supplies) from [Pollack, Lemma 2.3](https://www.pollack-math.net/titchmarsh-final.pdf#page=4) with arbitrary logarithmic savings. The $20^m$ and $O(n^2)$ costs are fixed powers of $L$. The sandwich proves the assertion, also for overlapping starts.

Thus the mean error after multiplying by $W$ is $O(1/R)$. The standard deviation after multiplication is $O_\eta((\log L)^{10} L^{-10} R^{1+\eta})$, which is $O(L^{-4})$ for sufficiently small fixed $\eta$. This proves (3).

## 3. The final strip costs little

Write $X=\sum_v J_y(v)$. We claim the following bounds for the true step,

$$
 \mathbb E X\ll_t1,\quad
 \mathbb E\sum_{v}\sum_{w\ne v\ {\rm sharing\ a\ center}}J_y(v)J_y(w)
 \ll_t L^{-4},\quad
 |\Pr(X=0)-V_S(t)|\ll_t 1/L. \tag{4}
$$

The first two follow from [RADIUS §§2–4](../prior/RADIUS.md). Its upper sieve uses only primes below $S^{1/10}$, so passage through $y$ suffices. Two different starts sharing a center have at least fourteen distinct centers in their union. The cleared difference factor in that argument has bounded average. Thus the order of the second estimate is $O(R^2/L^{14})$. Equalities within one window occur with probability $O_t(R^2 L/S)$ by the polynomial slicing argument of [§6](correction.md#6-transfer-to-prime-scales-with-sifted-readings). All readings exceed the step norm eventually.

A composite reading that passes through $y$ must have a prime divisor $S/2<p\le12S$ by the square-root bound. We give the upper sieve details because the last strip extends beyond the range in the distribution theorem. For an inert prime the entire argument vanishes modulo $p$, specifying one residue of $H$ modulo $p\mathcal R$. This gives $O(1)$ points per start, position and prime in the step square, negligible even after summing over $O_t(L^{10})$ starts and dividing by $\asymp S^2/L$ steps.

For a split prime, prescribe one of its two field conditions. This puts $H$ in a lattice coset of index $p$. On this coset apply the square in [RADIUS §4](../prior/RADIUS.md) to the step and ten readings, with divisor length $D=S^{1/20}$ and split sieving primes up to $D^{1/(8\cdot11)}$ outside the finite exclusions and the cleared difference product $\Delta$ of the eleven centers including zero. Its denominator satisfies $G\gg L^{11}/W_0(\Delta)$ with $W_0(\Delta)$ the exceptional-prime product in RADIUS §3.

For two square indices $d,e$ and $m=[d,e]\le D^2$, each of the $m^2$ residue classes of $H\bmod m\mathcal R$ intersects the prescribed coset in a lattice of index $pm^2$ with fundamental cell diameter $O(m\sqrt p)$. Indeed $m$ is coprime to $p$ and the kernel at $p$ contains twice the corresponding principal ideal of $\mathcal O$. The count per class in the step square is its area in coordinate units divided by $pm^2$ with error $O(S/(m\sqrt p)+1)$. Orthogonality over the $m^2$ classes and the bounded summands of the square therefore bound the survivor count by

$$
 \ll G^{-2}\left(\frac{S^2}pG+\frac{SD^4}{\sqrt p}+D^6\right).
$$

The last two terms inside parentheses are $O(S^{7/10})$. After the shell normalization and summation over $O(S)$ possible primes and $O_t(L^{10})$ starts their contribution is negligible. The main term per prime and start in probability units is $\ll W_0(\Delta)/(pL^{10})$. Its sum is $O_t(1/L)$ by the bounded average of $W_0$ and $\sum_{S/2<p\le12S}1/p\ll1/\log S$ (Chebyshev's bound suffices). This proves (4).

## 4. Remove the marked field and telescope

Let $N_v$ be the competitor count using every field through $y$. If $I_{v,F}=1$, disjoint centers prevent any competitor from failing at $F$, so $N_{v,F}=N_v$. Otherwise the centered factor has magnitude $b_F\ll1/x$. A particular competitor can become a survivor by omission at just one field, since it must have failed there alone. Summing over marked starts, fields and competitors costs $O(n^2/x)=O_t(L^{-14})$ in replacing $G_\lambda(N_{v,F})$ by $G_\lambda(N_v)$, using $0\le G_\lambda\le1$.

For each fixed start we now have the exact identity

$$
 \sum_F w_F J_{<F}(v)(I_{v,F}-b_F)=W J_x(v)-J_y(v).
$$

This is the telescoping product difference between the uniform survival factors $1-b_F$ and the actual factors $1-I_{v,F}$. It follows that $\mathcal D_S(t)$ differs by $O_t(L^{-14})$ from

$$
 \mathbb E\sum_v (WJ_x(v)-J_y(v))G_{\lambda_S}(N_v).
$$

Each start has only boundedly many neighbors including itself, since a common center specifies one of finitely many ratios. In the positive term replace $N_v$ by $X$, at cost $O(W\mathbb E X)$ by charging each successful neighbor once per incidence. Then use (3). In the negative term only surviving $v$ contribute. Replace $N_v$ by $X-1$ at the cost of the overlapping-pair bound in (4). Thus

$$
 \mathcal D_S(t)=\mathbb E\big[\lambda_S G_{\lambda_S}(X)
               -X G_{\lambda_S}(X-1)\big]+O_t(L^{-4}).
$$

Interpret the last product as zero at $X=0$. Integrating the derivative of $u^j e^{-\lambda u}$ gives $\lambda G_\lambda(j)-jG_\lambda(j-1)=\mathbf1_{j=0}-e^{-\lambda}$, the [earlier signed-test identity](../prior/transfer.md#3-an-exact-test-with-the-prime-indicator-on-a-single-new-position). Apply (4) to obtain (1).

## 5. What remains

The interior tests contain no individual primality indicator for the readings. They do encode the history of sieving all the way to $S/2$. The prime-step distribution input used for (3) handles the small initial segment only. In the interior the competing starts depend on many other divisibility tests, and their combined modulus can be very large. Treating the marked field as independent of this history would give zero in (2).

For a first-moment version put $G=1$ in the same signed statistic, dropping the competitor counts entirely. The product telescope and (3) give $\mathcal D_S^{(1)}=\lambda_S-\mathbb E X+O_t(L^{-4})$. The proof of (4) also bounds the expected excess of $X$ over the genuine count by $O_t(1/L)$. Therefore a mean of $T$ would require a correction tending to $(c_{10}-1)T$. Even a fixed positive gap below $c_{10}T$ in the limit superior of this simpler correction would yield a positive fraction of scales with a hit by the [second-moment upper bound](../prior/PRIME_UPPER.md). That gap is open. A correct mean alone would not settle the full distribution.

[Finite checks](../checks/check_transfer.py) verify the product and integral identities, including omission of the marked field on a small model with shared centers. They do not estimate (2).
