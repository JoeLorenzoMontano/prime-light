# Repeating a gain stage to improve a triangular-wave readout

Two observations can compensate for a fixed, unknown real gain on each mode. In the simulation a linear loss of up to 0.75% caused 19,750 wrong decisions on 461,000 odd inputs. Combining two observations reduced the count to zero. Reversing the gain errors during the second traversal raised it to 31,177. **The leading error cancels when the two traversals reproduce the same distortion.** A simpler fixed combination also corrected all the errors for that particular loss profile.

This is a numerical experiment and an exact bound for a specified mathematical model. It uses the classical four-triangular-number identity. It establishes neither a new prime law nor a physical implementation.

## What is measured

Write $T_k=k(k+1)/2$ for $k=0,1,\ldots$. Launch the same ideal triangular modes in each trial. Send them through a linear stage $\ell$ times and then apply the fourth power once. Each pass multiplies mode $k$ by the same unknown real gain $h_k\in[1-\varepsilon,1+\varepsilon]$, with $0<\varepsilon<1$. The coherent Fourier coefficient is

$$
 C_{\ell,j}=[q^j]\left(\sum_{k\ge0} h_k^\ell q^{T_k}\right)^4.
$$

For $n=2j+1$, the ideal value $C_{0,j}=\sigma(n)$ counts the ordered quadruples of triangular numbers summing to $j$. Here $\sigma$ sums the positive divisors. The ideal readout is unavailable to the estimator. Each contributing quartet has a gain product $z=h_{k_1}h_{k_2}h_{k_3}h_{k_4}$. Its contributions to trials 1 and 2 are $z$ and $z^2$. The combination $2z-z^2=1-(z-1)^2$ cancels the first-order error individually for every quartet.

## A sharp bound for fixed linear combinations

Let $a=(1-\varepsilon)^4$, $b=(1+\varepsilon)^4$, $\mu=(a+b)/2$ and $R=(b-a)/(a+b)$. Among all fixed real combinations of observations $1$ through $m$, the smallest worst-case relative error in the divisor sum is

$$
 E_m=\frac{1}{\mathcal T_m(1/R)},\qquad
 \mathcal T_m(\cos\theta)=\cos(m\theta).
$$

Here $\mathcal T_m$ is the [Chebyshev polynomial of the first kind](https://dlmf.nist.gov/18.5.E1). The first two estimators are

$$
 D_{1,j}=C_{1,j}/\mu,\qquad
 D_{2,j}=\frac{2C_{1,j}/\mu-C_{2,j}/\mu^2}{1-R^2/2},\qquad
 E_1=R,\quad E_2=\frac{R^2}{2-R^2}.
$$

**Proof.** Each combination has response $P(z)=\sum_{\ell=1}^m c_\ell z^\ell$ to an individual quartet. Its relative error after summation is bounded by $\max_{[a,b]}|1-P(z)|$, since all quartets have equal ideal weight. Every value of $z$ in this interval is attained simultaneously on every quartet by giving all modes the same gain $z^{1/4}$. Thus the bound is exact.

Put $Q(t)=1-P(\mu(1-Rt))$. The condition $P(0)=0$ is equivalent to $Q(1/R)=1$. The polynomial $Q_*(t)=\mathcal T_m(t)/\mathcal T_m(1/R)$ has alternating values $\pm E_m$ at $t=\cos(i\pi/m)$ for $0\le i\le m$. Any candidate with strictly smaller maximum absolute value on $[-1,1]$ would have a difference from $Q_*$ changing sign in every one of the $m$ intervening intervals. The difference would also vanish at $1/R>1$. A nonzero polynomial of degree at most $m$ cannot have these $m+1$ distinct roots. This proves optimality within the stated family. Adaptive estimators, external reference measurements and classification thresholds are outside this minimax claim.

## When the error preserves the decision

For an odd prime $n$, $\sigma(n)=n+1$. A composite $n>1$ has a proper divisor at least $\sqrt n$ distinct from 1, so $\sigma(n)\ge n+1+\sqrt n$. Declare prime when the estimate is strictly below $n+1+\sqrt n/2$. A sufficient relative-error bound for every odd $1<n\le N$ is

$$
 E_m<t_N=\frac{\sqrt N}{2(N+1)+\sqrt N}.
$$

Indeed $t_n$ decreases for $n>1$. The bound gives $(1-E_m)(n+1+\sqrt n)>n+1+\sqrt n/2$ on composites and $(1+E_m)(n+1)<n+1+\sqrt n/2$ on primes.

Since $R=\tanh(4\operatorname{atanh}\varepsilon)$ and $\mathcal T_m(x)=\cosh(m\operatorname{acosh}x)$ for $x>1$, the limiting gain tolerance for this sufficient condition is

$$
 \varepsilon_* =\tanh\left[\frac14\operatorname{atanh}\left(\frac{1}{\cosh(\operatorname{acosh}(1/t_N)/m)}\right)\right].
$$

Use $\varepsilon<\varepsilon_*$. At $N=10^6$, the rounded limits are as follows.

| Number of trials $m$ | Limiting mode tolerance |
| --- | ---: |
| 1 | 0.012494% |
| 2 | 0.790421% |
| 3 | 3.152406% |
| 4 | 6.311421% |

Only trials 1 and 2 are simulated. More trials require more traversals and can amplify measurement noise.

## How much drift is affordable?

At $\varepsilon=0.0075$, $E_2\approx0.0004499494$ and $t_{10^6}\approx0.0004997496$. Suppose the second trial reproduces the first traversal exactly, then applies gains $h'_k$ for the second traversal. If these gains stay in the original interval and $|h'_k-h_k|\le\delta$, a telescoping product bounds the change in the second quartet product by $4(1+\varepsilon)^3\delta$. The first product has magnitude at most $b$. If each trial also has additive coefficient error bounded by $\eta\sigma(n)$, the total relative error is at most

$$
 E_2+\frac{4b(1+\varepsilon)^3\delta/\mu^2+(2/\mu+1/\mu^2)\eta}{1-R^2/2}.
$$

With zero additive error, a drift below 11.81 parts per million of nominal gain is sufficient. With zero drift, additive error below 16.60 parts per million of the ideal coefficient per trial is sufficient. Joint errors share the same budget. These conservative bounds make repeatability a concrete test for a prototype. They assume coherent coefficient measurements, real diagonal gain and no mode mixing. Arbitrary phase errors, intensity-only readout and a fixed source distortion that occurs only once require separate models.

## Reproduce

Run `python -B calibration.py --check` in this directory with NumPy and SciPy. Omitting `--check` regenerates `results.csv`. The design and seeds are in `plan.md`. In the CSV, `raw` uses $C_{1,j}$, `dc` divides it by $C_{1,0}=h_0^4$, `one` uses $D_{1,j}$, `fixed_pair` uses $2C_{1,j}-C_{2,j}$ and `two` uses $D_{2,j}$. The `reversed_error` control changes the second traversal to $h'_k=2-h_k$.

The calculation uses 1,000 modes and a length-2,000,000 transform padded beyond the maximum fourth-power degree 1,998,000. It checks every odd integer from 78,001 to 999,999 inclusive, including 70,836 primes, against a sieve and independently evaluates divisor sums from prime powers. The exact bound applies in real arithmetic. Floating-point checks are reproducibility tests.
