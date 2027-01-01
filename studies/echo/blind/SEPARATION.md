# How far apart must the two filters' zeros stay?

Two readings of the same wave can agree for two reasons. The underlying signal may vanish, or the measurement filters may each have a nearby zero. This note bounds the second effect for the [two-weight test](plan.md). It uses no measured crossings and no table of zeta zeros.

**Result.** For heights from 10 through 6,500, changing the second scale and widening the weight contrast together increase the closest possible distance between ideal filter zeros by a factor greater than 66. Either change on its own leaves a pair closer than the 0.001 agreement tolerance. In the combined design, every such pair is more than 0.00250 apart.

## Definitions and bounds

Let $s$ be complex. A symmetric combination of three rescaled field measurements contributes the first factor below. Mixing two such combinations uses five distinct time scales because both include the unscaled measurement. See the [transform derivation](../PROOF.md#what-the-ring-measures).

$$
F_k(s)=(1-k^s)(1-k^{1-s}),\qquad M_j(s)=F_2(s)+jF_b(s).
$$

Write $u=\log 2$, $v=\log b$, $r=v/u$ and $\varphi=(1+\sqrt{5})/2$. Compare $M_\lambda$ with $M_\mu$ for $0<\lambda<\mu=2$. The distance below is the infimum of $|z-w|$ over all pairs satisfying $M_\lambda(z)=M_\mu(w)=0$ with both heights in $[10,6500]$. Both real coordinates are unrestricted.

| Design | Second scale $b$ | First weight $\lambda$ | Proven lower bound | Proven upper bound | One numerical pair |
|---|---:|---:|---:|---:|---:|
| Original | 3 | 1 | 0.00003729 | 0.00003739 | 0.00003730514 |
| Spread | 3 | 0.1 | 0.0002242 | 0.0002246 | 0.00022442292 |
| Ratio | $2^\varphi$ | 1 | 0.0004095 | 0.000422 | 0.00041089664 |
| Golden | $2^\varphi$ | 0.1 | 0.00250 | 0.00256 | 0.00254331705 |

The last column gives distances for particular pairs near height 6,028 for the first two designs and 5,529 for the last two. Those numerical pairs need not attain the infimum. The proof brackets the infimum without identifying an exact minimizer.

The combined design also excludes $|z-w|\le 0.001$ if both absolute residuals $|M_\lambda(z)|$ and $|M_\mu(w)|$ are at most 0.001. The residuals here refer to the unnormalized **filter multipliers alone**. A detector error of the same numerical size has a different meaning. A small measured transform can arise from a small common wave factor. In particular, this argument does not bound shared signal errors or guarantee successful recovery from finite samples.

## 1. The smallest possible phase mismatch

Given $t=\Im z$, take $m,n$ nearest to $ut/(2\pi),vt/(2\pi)$ and write the reduced phases as $\theta_2=ut-2\pi m$ and $\theta_b=vt-2\pi n$. Then $1\le m\le 717$ throughout the band. The phase mismatch obeys

$$
|\theta_b-r\theta_2|=2\pi |mr-n|\ge E,
\qquad E=2\pi\min_{1\le a\le717,\ c\in\mathbb Z}|ar-c|.
$$

For $b=3$ the minimum occurs at $(m_*,n_*)=(665,1054)$. For $b=2^\varphi$ it occurs at $(610,987)$. Here is a short certificate for both claims. In each case the proposed integers are coprime. Put $\delta=|m_*r-n_*|$. The rational estimates in [bounds.py](bounds.py) verify $(717+m_*)\delta<1$. Any distinct competing pair with $|ar-c|\le\delta$ would satisfy

$$
|a n_*-m_*c|\le (a+m_*)\delta<1.
$$

The integer on the left must vanish. This forces a positive multiple of the proposed pair, and every multiple above one has a larger mismatch. Hence $E=2\pi\delta$. Its approximate value rises from 0.0003957123 to 0.0046064384 when the scale changes.

## 2. A lower bound that covers all roots

Suppose $|z-w|\le d$, $|M_\lambda(z)|\le e$ and $|M_\mu(w)|\le f$. Choose $e=f=0$ for exact roots. For $k>1$ put $h=d\log k$ and define

$$
A_k=(k-1)\sinh h+(k+1)(\cosh h-1),
$$

$$
C_k=\frac{k+1}{k-1}\sinh h+\cosh h-1.
$$

We first bound how much each factor can move.

$$
|F_k(w)-F_k(z)|\le A_k+C_k|F_k(z)|.
$$

Indeed, with $p=k^z$, $q=k^{1-z}$, $a=(w-z)\log k$, the difference equals $-(p-q)\sinh a-(p+q)(\cosh a-1)$. The power series give absolute bounds $\sinh h$ and $\cosh h-1$ on the two hyperbolic terms. Use $p+q=1+k-F_k(z)$ and $pq=k$. Writing $y=|F_k(z)|$ gives

$$
|p-q|^2=|(1+k-F_k(z))^2-4k|
\le (k-1)^2+2(k+1)y+y^2
\le \left(k-1+\frac{k+1}{k-1}y\right)^2.
$$

Subtracting the mixtures at $z$ gives $(\mu-\lambda)F_b(z)$. Apply the translation estimate to $M_\mu$ and use $|F_2(z)|\le e+\lambda |F_b(z)|$. Rearranging, provided the denominator is positive, yields

$$
|F_b(z)|\le U=\frac{A_2+\mu A_b+(1+C_2)e+f}{\mu-\lambda-\lambda C_2-\mu C_b},
\qquad |F_2(z)|\le \lambda U+e.
$$

To convert these bounds to phases, set $\sigma=\Re z$. Direct expansion gives

$$
|F_k(z)|^2=\left(k^\sigma+k^{1-\sigma}-(k+1)\cos\theta_k\right)^2+(k-1)^2\sin^2\theta_k.
$$

When $|F_k(z)|<k-1$, the cosine must be positive, since otherwise $\Re F_k(z)\ge k+1$. It follows that $|\theta_k|\le\arcsin(|F_k(z)|/(k-1))$. Provided $\lambda U+e<1$ and $U<b-1$, a necessary condition for the proposed pair is therefore

$$
E\le r\arcsin(\lambda U+e)+\arcsin\!\left(\frac{U}{b-1}\right).
$$

For each table row the right side is strictly **below** $E$ when $d$ equals the listed lower bound. For the golden design with $d=e=f=0.001$ the right side is below 0.00412 while $E$ exceeds 0.00460. This proves the residual claim as well. Strict inequalities and continuity permit a small increase in each tested $d$.

## 3. Why the upper bounds describe actual pairs

Consider the return at the minimizing integers above. Write $T=2\pi m_*/u$, $\epsilon=2\pi(m_*r-n_*)$, so $|\epsilon|=E$. Near the right edge put $s=1+iT+x$. The two small exponential arguments are $ux$ and $vx+i\epsilon$. Since $1+k-ke^y-e^{-y}$ has linear part $-(k-1)y$, the linear part of $M_j$ in these arguments is

$$
-L_j(x-x_j),\qquad L_j=u+j(b-1)v,
\qquad x_j=-i\frac{j(b-1)\epsilon}{L_j}.
$$

The predicted distance between the centers is

$$
|x_\lambda-x_\mu|=\frac{E(b-1)u(\mu-\lambda)}{L_\lambda L_\mu}.
$$

To control the neglected terms, let $E_+$ be the rational upper endpoint used for $E$ and set $\rho=E_+^2/4$. On the circle $|x-x_j|=\rho$ the arguments have magnitudes at most

$$
a_j=u(|x_j|+\rho),\qquad c_j=uE/L_j+v\rho.
$$

The second bound uses the cancellation $vx_j+i\epsilon=iu\epsilon/L_j$. For $R(y)=\exp(y)-1-y$ the remainder has modulus at most $3R(a_j)+j(1+b)R(c_j)$. In all four designs, for both weights, the rational checks verify

$$
3R(a_j)+j(1+b)R(c_j)<L_j\rho.
$$

Rouché's theorem gives exactly one root in each disk. Both disks stay within the height band and near the right edge. The positivity argument in the [five-scale classification](../PROOF.md#3-two-pairs-suffice) excludes multiplier roots on or inside the strip there. Thus the roots are exterior. Their distance is less than $|x_\lambda-x_\mu|+2\rho$, which is below the upper bound in each row.

## Reproducing the checks

From this folder, run the standard-library rational proof checks and optionally the separate mpmath root estimates.

~~~sh
python -B bounds.py --check
python -B bounds.py
~~~

The proof checks represent every decimal input as a fraction. They bracket π by the Machin identity and alternating arctangent sums. Positive series for the logarithm with geometric tail bounds bracket the two base logarithms and verify the interval for $2^\varphi$. The polynomial $x^2-x-1$ brackets $\varphi$. For the small positive arguments used here the script applies

$$
\sinh h\le\frac{h}{1-h^2/6},\qquad
\cosh h-1\le\frac{h^2}{2(1-h^2/12)},\qquad
R(x)\le\frac{x^2}{2(1-x/3)}.
$$

These bounds follow from the largest ratio of consecutive terms in each series. The integral for arcsine gives $\arcsin x\le x/(1-x^2)$ for $0\le x<1$. The proof checks use only rational arithmetic. The optional mpmath estimates use 55 decimal digits.

The bound depends on the chosen height range. Extending the range increases the set of possible integers $m$. Future near returns can reduce $E$, so the 0.001 tolerance requires a fresh check for a wider band.

## 4. The first failure at a wider bandwidth

**Prediction.** For the golden design let T be the first upper height such that both ideal multipliers have a zero at heights between 10 and T with complex separation at most 0.001. The following interval has width 0.00003.

$$
14476.35788 < T < 14476.35791.
$$

The [rational check](horizon.py) extends the argument in Sections 2 and 3. At d = 0.001 and e = f = 0 the necessary phase bound is below 0.001818. For each integer m from 1 to 1,596, direct rational bracketing of the nearest integer n to mφ gives $2\pi|m\varphi-n|>0.002846$. For m at least 1,597, the first phase must satisfy $|\theta_2|\le\arcsin(0.1U)$. Therefore the first zero's height must be at least

$$
\frac{2\pi(1597)-\arcsin(0.1U)}{\log 2}>14476.35788.
$$

At m = 1,597 and n = 2,584 the mismatch is positive and below 0.00176. Both centers in the disk construction shift down from the return height. Using the signed shifts and the same remainder test, both disks end below 14,476.35791. They contain one zero each with separation below 0.000974. The multipliers have no common zero in the band. This result describes the first loss of a **distance threshold**, without asserting that either filter zero has entered the strip.

### Targeted numerical check

We used the predicted interval to choose a small search window. This step is distinct from the blind search ending at 6,500. [window.py](window.py) evaluated the finite recordings directly over both edges, from 14,476.235 to 14,476.485, and located phase windings. Clean right-edge heights were approximately 14,476.35789944 and 14,476.35692798. The separation was about 0.00097146. Both were exterior. The left edge gave the reflected pair.

At 0.01% per-scale gain error, the calculation with a rectangular time window admitted 7 of 16 edge candidates from eight gain draws. The two grids agreed on those decisions but sometimes disagreed on position by over 0.004. An imperfect gain cancellation leaves a large early-time background, so this truncation is sensitive to sampling. Smoothing the ends with a degree-15 polynomial ramp over 0.06 log units per end changed the count to 8 of 16. With that window both grids agreed on positions to within 0.000000002. These tiny samples illustrate a failure mechanism. The exact bound applies only to ideal multipliers. No reference-zero survey above 6,500 was performed.

[Rectangular window](window.csv) · [Smoothed window](tapered_window.csv)
