# Can later hits determine the first-radius law?

**Conditional theorem and finite identities.** For the genuine ten-prime counts, the following three inputs would suffice. Match the mean and the pair count at every radius, bound the triple count from above at its Poisson value, and establish a family of one-sided inequalities that only uses the **second and later** hit locations. The conclusion is convergence of the entire count distribution at each radius. The inputs about prime frequencies remain unproved. The theorem concerns marginal count laws. It does not assert independence of counts in disjoint regions.

Here rank counts successive genuine hits. The [screened-list argument](clock.md) counts all early candidates up to the first genuine hit. The two tests answer different questions.

## 1. A criterion that omits the first location

Use the [ten-prime setup](../README.md#definition-and-conjecture). Write $L=2\log S$ and parameterize the radius by $u=2C_{10}t^2$. Let $N_u$ count all genuine hits in the box of radius $\lfloor tL^5\rfloor$. On a given scale write $\tau_m$ for the arrival time of hit number $m$ measured in $u$ units. Missing hits have infinite time and ties are allowed. Write $M_j(u)=\mathbb E\binom{N_u}{j}$. For $m\ge1$ put

$$
 G_m(u)=\mathbb E(N_u-m)_+ - \mathbb E(u-\tau_m)_+ .
$$

Here $x_+=\max(0,x)$. The first term counts hits **after** number $m$ up to $u$. The second is the expected remaining length after arrival $m$, or zero if that arrival was too late. Neither term uses the first location when $m\ge2$.

**Criterion.** Suppose at every fixed $u>0$ the following estimates hold as $S\to\infty$.

1. $M_1(u)\to u$ and $M_2(u)\to u^2/2$.
2. $\limsup M_3(u)\le u^3/6$.
3. For every fixed $m\ge2$, $\liminf G_m(u)\ge0$.

Then $N_u$ converges to a Poisson variable of mean $u$ at every fixed $u$. In particular the conjectured first-hit survival probability is $e^{-u}$, uniformly on compact $u$ intervals. Conversely, for this prime problem convergence to the Poisson marginal count laws implies all three conditions. This converse uses the existing [upper bounds for every fixed factorial moment](../prior/RADIUS.md#2-a-bound-for-multiple-successes). The first-radius law alone is a weaker statement.

## 2. Proof

Set $G_0(u)=M_1(u)-u$. For $j\ge1$ one has the exact identity

$$
 B_j(u):=M_{j+1}(u)-\int_0^u M_j(v)\,dv
 =\sum_{m\ge j}\binom{m-1}{j-1}G_m(u). \tag{1}
$$

Indeed, $\mathbb E(u-\tau_m)_+=\int_0^u\Pr(N_v\ge m)\,dv$. The identity follows by applying
$\sum_{m=1}^n\binom{m-1}{j-1}=\binom nj$
to the integral and
$\sum_{m=1}^n\binom{m-1}{j-1}(n-m)=\binom n{j+1}$
to the count term. These are sums of finite nonnegative terms before subtraction.

The first two hypotheses imply $B_1(u)\to0$ and $\limsup B_2(u)\le0$, by monotonicity and dominated convergence on $[0,u]$. In (1) at $j=2$ all coefficients $m-1$ for $m\ge2$ are positive. The weighted negative part

$$
 D(u)=\sum_{m\ge2}(m-1)(-G_m(u))_+
$$

tends to zero. Indeed each fixed summand does by hypothesis 3. The tail for $m>K$ with $K\ge2$ is bounded by

$$
 \int_0^u\mathbb E\left[\binom{N_v}{2}\mathbf1_{N_v>K}\right]dv
 \le \frac{3u}{K-1}M_3(u).
$$

This is uniformly small for large $K$ in the limit. Since the weighted positive part equals $B_2+D$, it too vanishes. Thus $G_m(u)\to0$ for all $m\ge2$, even in weighted absolute sum. Equation (1) at $j=1$ now gives $G_1(u)\to0$.

Let $F_m(u)=\Pr(N_u\ge m)$ and $F_0=1$. Subtracting successive residuals gives

$$
 F_m(u)+\int_0^u F_m(v)\,dv
 = G_{m-1}(u)-G_m(u)+\int_0^u F_{m-1}(v)\,dv. \tag{2}
$$

The equation $f(u)+\int_0^u f(v)\,dv=h(u)$ has solution $h(u)-\int_0^u e^{v-u}h(v)\,dv$, as one checks by integration. Induction on $m$ and dominated convergence in (2) therefore give the Poisson tails, which obey (2) with zero residuals by differentiation. All quantities are bounded on compact intervals uniformly for large $S$ by the mean bound at the right endpoint. The tails converge uniformly there by monotonicity and continuity of their limits. The usual replacement of $L$ by $\log h=L+O(1)$ follows by squeezing the radii.

Conversely, marginal Poisson convergence and the fixed-order upper bounds imply convergence of every fixed moment by uniform integrability. The residuals tend to zero by the Poisson tail identities. This proves the criterion.

**Higher orders.** More generally exact limits $M_j(u)\to u^j/j!$ through order $r$, a Poisson upper limit at order $r+1$, and nonnegative limiting lower residuals only for $m\ge r$ suffice. In the same proof use (1) at $j=r$ and bound the weighted negative tail by $(r+1)uM_{r+1}(u)/(K+1-r)$. Descend through the remaining identities. Each coefficient $\binom{m-1}{j-1}$ for fixed $j<r$ is bounded by a fixed multiple of $\binom{m-1}{r-1}$ on $m\ge r$. For $r=1$ this requires the residual sign even at the first arrival.

## 3. Finite error control

There is a deterministic inequality for any nondecreasing count process starting at zero and with finite third moment up to the time under consideration. Define

$$
 E(u)=|B_1(u)-G_0(u)|+(B_2(u))_+ + D(u).
$$

The unweighted sum $\sum_{m\ge2}G_m$ is at least $-D$ and at most $B_2+D$ by (1). Hence $|G_1-G_0|\le E$. Solving (2) for $m=1$ yields

$$
 \boxed{\left|\Pr(N_u=0)-e^{-u}\right|\le
 E(u)+\int_0^u e^{v-u}E(v)\,dv.}
$$

The right side uses the first three count moments and later ranks. Equality of the first two moments alone gives no such small-error conclusion. Small values of $E$ at a handful of radii do not bound the intervening integral.

## 4. Retrospective check

The [checker](../checks/check_ranks.py) verifies the combinatorial sums, (1), the residual inequality and its relation to the void probability using exact rational arithmetic on two archived samples. It first sets $u$ equal to the observed mean at the full cap times the fraction of box area. It then replaces this clock by the observed mean count through each radius, computed from all the same scales. The fitted version calibrates away the mean discrepancy, so it cannot independently validate the predicted distance.

| Band | Fraction covered at half the cap radius | Area clock prediction | Pooled mean prediction | $G_2$ at cap, area clock | $G_2$ at cap, fitted clock |
|---|---:|---:|---:|---:|---:|
| [18](../probe/README.md) | 50.59% | 41.78% | 49.42% | −0.06779 | +0.00860 |
| [19](../isolation/README.md) | 50.88% | 44.22% | 49.96% | −0.06227 | +0.00532 |

The two ways of assigning times give different signs for the same sample at the cap. The actual readings vary in size across these boxes. The comparison highlights the sensitivity to finite calibration. The required asymptotic sign remains open. [Full diagnostic output](../checks/check_ranks.txt) · [Size-adjusted forecast model](../model.md).
