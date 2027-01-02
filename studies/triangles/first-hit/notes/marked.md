# How much can a whole curve of nonterminal tests tell us?

**Abstract comparison and conditional certificate.** Suppose the predicted surviving starts, their first radii, and the entire evolution of these observations agree *exactly in distribution* with the independent model through a specified exponent. Even recording the exact status and smaller-factor exponent of several readings per start can leave zero genuine hits possible. The construction below preserves these observations simultaneously, including the smoothness and order of the [endpoint estimate](endpoint.md). One extra observed reading per start suffices for a positive lower bound **if** the richer observations match the benchmark. None of the comparison assumptions are proved for genuine prime scales.

## 1. Marked comparison model

At a factor cutoff $n_i^{1/3}$, each surviving reading is prime or has exactly two prime factors with multiplicity. Introduce a numerical mark $u_i$. Set $u_i=0$ on a prime. On a semiprime with smaller factor $p$ set $s=\log(p)/\log(n_i)$ and $u_i=\log((1-s)/s)$. A square also has mark zero, so for actual arithmetic keep a separate square flag. The continuous model assigns squares zero mass. In the arithmetic application below count squares as semiprimes, including at the initial cutoff.

For $1/3\le\beta<1/2$ let $q=\log((1-\beta)/\beta)$. A start survives if every mark is below $q$. At $\beta=1/2$ require every reading to be prime. On $[0,\log 2]^{10}$ use the unnormalized mark intensity

$$
 \mu=(\delta_0+du)^{\otimes10}.
$$

Here $du$ is ordinary length measure on the interval. This is the [prime and semiprime comparison](parity.md#2-a-reference-model-and-its-limits) with an extra mark for each smaller factor. Boundaries away from zero have zero mass. Put Poisson points in the rescaled half-square with spatial intensity $C_{10}$ times area and mark intensity $\mu$. Equivalently generate the total count with the prescribed Poisson mean, then independent uniform locations and independent marks normalized to probability. Within radius $t$ let $T=2C_{10}t^2$. The expected number passing at $q$ is $T(1+q)^{10}$. Of these, the expected number with $d$ nonzero marks is $T b_d(q)$ where

$$
 b_d(q)=\binom{10}{d}q^d.
$$

At the endpoint the reference has mean $T$. All statements about this model concern the mark experiment alone. They impose no arithmetic identities between starts on the same scale.

## 2. Information available and the sharp obstruction

Fix a row of the table. Observe the **joint path** of all surviving point locations at every exponent from $1/3$ through $\beta_*$, and the exact marks of up to $k$ different positions per point in total. Positions can be chosen adaptively. This includes every count and first radius in that range. Let $q_*=\log((1-\beta_*)/\beta_*)$.

| $\beta_*$ | $k$ | Roots $A$ | Sharp density cap $C_*$ | Roots $B$ for one extra order | Lower fraction at extra order |
|---|---:|---|---:|---|---:|
| $1/3$ | 6 | 2,3,4,5,7,8 | 1.748046 | 1,3,4,5,6,7,8 | 0.064715 |
| $2/5$ | 4 | 2,3,5,6 | 1.895157 | 1,3,4,5,6 | 0.317392 |
| $9/20$ | 2 | 2,3 | 2.113946 | 1,3,4 | 0.598111 |
| $19/40$ | 0 | empty | 1.626680 | 1 | 0.234184 |

Each row is a **separate** experiment. There is a replacement intensity $\widetilde\mu\le C_*\mu$ giving the same observation law and zero genuine starts. A smaller cap is impossible. If the mean curve must be infinitely differentiable, the cap can be taken arbitrarily close to $C_*$ from above. The last column is the sharp smallest mass at the origin in the surviving cube when the marks of $k+1$ positions instead agree with the reference, with no density cap. Multiply by $T$ for the lower bound on expected genuine hits.

### Proof of sharpness and construction

Write $a=q_*$ and $b_d=b_d(a)$. Inside $[0,a]^{10}$ let $w_d$ denote replacement intensity at exactly $d$ positive marks. Observing which points pass the strongest test and probing at most $k$ slots preserves the integrals of every polynomial of degree at most $k$ in $d$. Indeed, $\binom dj$ counts subsets of $j$ positive slots.

Let $P(d)=\prod_{r\in A}(1-d/r)$, with empty product one. The roots come in consecutive pairs, so $P\ge0$ on the integer grid. Write $J=\sum_{d=1}^{10}b_dP(d)>0$. Preservation of the $P$ integral gives

$$
 w_0=1+J-\sum_{d=1}^{10}w_dP(d)\ \ge\ 1-(C-1)J
$$

under a cap $C$. Thus $w_0=0$ requires $C\ge C_*=1+1/J$. In fact the bound only uses $w_d\le C b_d$ at positive nonroots.

To attain the bound let $U=\{0\}\cup A$ and $L_r^U(d)=\prod_{j\in U\setminus\{r\}}(d-j)/(r-j)$. Start with $w_d=C_* b_d$ and for $r\in U$ subtract

$$
 (C_*-1)\sum_{d=0}^{10} b_d L_r^U(d)
$$

from $w_r$. Interpolation preserves the required polynomial moments. Since $L_0^U=P$, this sets $w_0=0$. Each other corrected node satisfies $0<w_r<C_*b_r$ by the [rational bounds](../checks/check_marked.py). Off the nodes the upper cap is attained.

Given $d$, assign the positive slots uniformly and give them independent uniform marks in $(0,a)$. This has constant density $w_d/b_d$ relative to the reference on that stratum. For $j\le k$ specified slots, the probability that any specified subset of $l$ of them is positive is the normalized expectation of $\binom dl/\binom{10}l$. Inclusion-exclusion recovers every zero and positive configuration. Conditional on the positive slots, all observed positive marks have exactly the original independent uniform law. Therefore all marginals on up to $k$ slots agree in full.

Keep the reference unchanged outside the cube. Every point inside passes every observed cutoff. Points outside have their original path and mark law. Consequently even jointly with the whole observed path, the probes agree in distribution. Independence between points preserves this conclusion for adaptive choices by conditioning successively on the previous answers. This argument does not cover seeing more than $k$ distinct slots per point by pooling several rounds.

### Smoothness and the endpoint

The original and replacement curves agree everywhere $q\ge a$. Below $a$ the latter has mean divided by $T$ equal to

$$
 F_a(q)=\sum_{d=1}^{10}w_d(a)(q/a)^d .
$$

It joins continuously at $a$ and tends to zero linearly at the origin since $w_1(a)>0$. All strict inequalities for corrected nodes persist for $a$ slightly below $q_*$. For a smooth example, integrate the **intensities** constructed above against a smooth probability density supported in a short closed interval strictly below $q_*$ and above zero. Use a Poisson process with that averaged intensity. Each construction preserves the observations, because its altered cube lies inside the observed survivors. By continuity the cap increases by arbitrarily little. Splitting the integral at $a=q$ and applying the ordinary differentiation rule repeatedly gives an infinitely differentiable mean curve on the entire closed range. Near zero it remains a polynomial with zero constant and strictly positive linear coefficient. The same applies to smoothness of all Poisson factorial moments, which are powers of the mean. On bounded radii their changes are $O_j(t^2 |\Delta\beta|)$, with constants depending also on the radius cap and construction. The probability of any change in the surviving points is bounded by the expected number lost.

Thus even exact agreement on the observed path plus smooth continuation and a Lipschitz estimate with unspecified constant cannot improve the linear scale of the endpoint obstruction in this class. The argument does not reproduce divisibility information about unobserved marks or the geometry connecting real prime readings.

## 3. One extra order and a test for real starts

Set $Q(d)=\prod_{r\in B}(1-d/r)$. The root at one and remaining consecutive pairs ensure $Q(d)\le\mathbf1_{d=0}$ for integer $0\le d\le10$. Its degree is $k+1$. At the reference moments its mean in the surviving cube is $\sum b_dQ(d)$, the positive last column of the table. This lower bound is attained by moving all weights to $V=\{0\}\cup B$ with weights $\sum b_d L_r^V(d)$ for $r\in V$. The checker verifies positivity. The same uniform assignment of slots and marks gives the required $(k+1)$-slot joint marginals inside the cube.

For actual prime scales, let $H_d$ denote the expected count of starts passing the common cutoff $n_i^{\beta_*}$ with exactly $d$ semiprime readings. The inequality

$$
 \mathbb E X_{1/2}\ge\sum_{d=0}^{10} H_d Q(d)
$$

is unconditional. A strictly positive limit inferior on the right implies positive limiting lower coverage by [the second moment bound](../prior/RADIUS.md#2-a-bound-for-multiple-successes). The last row needs only the total survivor count and the total number of semiprime readings among them. The reference value for this row is $(1+q_*)^9(1-9q_*)T$. The real common cutoff and this one-slot estimate are still open at the proposed radius.

[Exact checker](../checks/check_marked.py) · [Output](../checks/check_marked.txt). The checker uses the positive series for $2\operatorname{atanh}(1-2\beta_*)$ with a geometric remainder and outward rational interval bounds. It also checks the node inequalities over all $a\in[q_*-10^{-6},q_*]$ for the smoothing step. It does not test an asymptotic distribution of primes.
