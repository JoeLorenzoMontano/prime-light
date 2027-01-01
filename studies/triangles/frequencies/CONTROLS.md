# Can the Riemann tones tell the two orders apart?

A fivefold stretch followed by a sevenfold stretch must fail in the grid experiment. The reverse can work. A tempting test is to listen at the total stretch in the original 1,000 Riemann zero heights.

**Multiplication discards the order.** A wave with angular frequency $\gamma$ in log scale acquires a phase factor $e^{i\gamma\log q}$ at ratio $q$. Multiplying the phase factors for 5 and 7 in either order gives exactly the same answer. The same holds for squared lengths, with ratios 25 and 49. Even a perfect measurement of this total scale cannot recover the choice of intermediate dots. The grid test uses those intermediate dots and offsets. In particular its interior norms do not simply multiply by the squared stretch.

## A control for ordinary prime powers

We applied a smooth filter to the first 1,000 positive zero heights. It receives no list of primes. We then compared its scores against a separate prime-power calculation from the classical explicit formula. The filter gives an isolated prime weight 1, a prime raised to power $r$ weight $1/r$, and a number with two different prime factors weight 0. The weights are dimensionless. These half-height peaks are unrelated to the real part $1/2$ of a zero.

| Scale | From 1,000 heights | From prime powers | What it tests |
|---|---:|---:|---|
| 5 | 0.999999731 | 1 | First stretch |
| 7 | 0.999999731 | 1 | Other stretch |
| 11 | 0.999999731 | 1 | Prime outside the stretch rule |
| 25 | 0.499999866 | 0.5 | Squared scale |
| 49 | 0.499999866 | 0.5 | Squared scale |
| 35 | 0.000000000 | 0 | Product of two different primes |
| 1,225 | 2.280588443 | 2.280588078 | Eight neighboring primes contribute |

**Why the large score at 1,225?** The score is a weighted sum. The same window in log scale covers more integers at larger values. At 1,225 the prime 1,223 contributes 0.91045, 1,229 contributes 0.68451 and 1,231 contributes 0.42371. [Five other primes](neighbors.csv) supply the rest. The central number $1,225=5^2 7^2$ contributes **zero**.

The main filter agreed with theory within $2.69\times10^{-7}$ across all 48 integer scales from 2 through 49 and the two ratios $7/5$ and $49/25$. The window isolates each integer and excludes all integers for the two noninteger ratios. We also varied the filter order. The largest absolute discrepancies over the same 50 probes were $5.75\times10^{-6}$ or less at order 8 and $6.60\times10^{-8}$ or less at order 12.

This is an exploratory consistency check on a known identity. The choice of windows was explored in development. The comparison offers no evidence of an extra geometric effect in this statistic. It does not address other statistics of the zeros or imply that the geometry determines their locations.

## Reproduction

Run `python -B controls.py` in this directory with Python 3.10+ and the standard library. Add `--write` to regenerate [all probes](probes.csv) and [the 1,225 contributions](neighbors.csv). The input defaults to the project's `studies/lattice/spectra/zeros.csv`. An explicit path can be supplied with `--zeros`. The test uses the stored table as the first 1,000 positive ordinates with real part $1/2$. There is no independent zero certification in this script.

## The filter

Let $x=\log q$, $D=0.02$, $k=10$ and $a=D/k$. Denote the probability density of the sum of $k$ independent uniforms on $[-a,a]$ by $f$. Its support is $[-D,D]$ and its angular Fourier transform is $W(t)=(\sin(at)/(at))^k$. Use

$$
h(t)=W(t)\cos(tx),\qquad H(b)=\left(\frac{\sinh(ab)}{ab}\right)^k.
$$

With this convention the [Guinand–Weil explicit formula](https://link.springer.com/article/10.1007/s00209-021-02820-9) gives, for $x>D$,

$$
\frac{\sqrt q}{xf(0)}
\left[2\cosh(x/2)H(1/2)-
\sum_{j\ge0}e^{-(2j+1/2)x}H(2j+1/2)
-\sum_{\rho}h\left(\frac{\rho-1/2}{i}\right)\right]
=\sum_{n=p^r}\sqrt{q/n}\,\frac{\log p}{x}\,\frac{f(\log(n/q))}{f(0)}.
$$

The right side runs over rational prime powers with $r\ge1$. The zero sum includes multiplicities and both signs. To see the middle term, the transform of $h$ is $\pi(f(u-x)+f(u+x))$ in angular frequency $u$. It vanishes at zero. Using the integral representation of the digamma function, the gamma contribution becomes

$$
-\int_0^\infty \frac{e^{-v/2}}{1-e^{-2v}} f(v-x)\,dv.
$$

Expanding the denominator yields the displayed series. The code keeps 128 terms. The discarded sum before normalization is bounded by $e^{-256.5(x-D)}/(1-e^{-2(x-D)})$, below $2\times10^{-35}$ for these probes. The zero sum is approximated by $2\sum_{j=1}^{1000}h(\gamma_j)$. The prime side is only used for comparison.

## A conservative truncation check

For $k=10$ the column `tail_bound` bounds the omitted zero contribution, assuming the listed first 1,000 heights are complete and exact. It excludes table rounding and floating-point error. The argument needs no assumption about the real parts of higher zeros beyond the critical strip.

For a positive omitted height $t\ge1419$ and a zero $\rho=\beta+it$, put $z=(\rho-1/2)/i$. Then $|\operatorname{Im}(az)|\le0.001$, and

$$
\left|\frac{\sin(az)}{az}\right|\le
0.251\min(1,2000/t).
$$

Indeed, for $2.838\le at\le4$ use $|\sin(at)|\le|at-\pi|$ and $|\sin(u+iv)|^2=\sin^2 u+\sinh^2v$. For larger $at$ use $|\sin(az)|\le\cosh(0.001)$. Also $|\cos(zx)|\le\cosh(x/2)$.

The [Hasanalizade, Shen and Wong bound, Corollary 1.2](https://arxiv.org/pdf/2107.06506#page=2) implies $N(t)\le0.16t\log t$ for $t\ge2000$. For $T=2000$, summing $\min(1,T/t)^{10}$ over all positive heights gives $10T^{10}\int_T^\infty N(u)u^{-11}du$. Including the negative heights and normalizing, the bound on the score error is

$$
\frac{q+1}{xf(0)}\,0.251^{10}
\frac{10\cdot0.16T}{9}\left(\log T+\frac19\right).
$$

At 1,225 this is below 0.00437. The observed discrepancy is about $3.65\times10^{-7}$.
