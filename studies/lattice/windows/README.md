# Why did 419 and 421 disappear together?

At 1,000 tones the Hann window pushes the two peaks into each other's negative side lobes. Keeping all 1,000 heights fixed and giving them equal weight brings both scores back above 0.75. Increasing the number of tones to 10,000 also restores both peaks under Hann weighting. The effect depends on how the finite spectrum is read.

| Tones | Weight | Score at 419 | Score at 421 | First error among 2–5,000 |
| ---: | :--- | ---: | ---: | ---: |
| 1,000 | Hann | 0.56883 | 0.56669 | 419 |
| 1,000 | Bartlett | 0.66088 | 0.64941 | 419 |
| 1,000 | Uniform | 0.93740 | 0.97959 | 463 |
| 10,000 | Hann | 0.99997 | 0.99997 | 2,591 |
| 10,000 | Bartlett | 0.99961 | 0.99943 | 2,711 |
| 10,000 | Uniform | 0.97718 | 0.98300 | 3,203 |

The uniform control's first error at 10,000 tones is a prime with no prime neighbor two units away. The broader comparison uses the first 100, 200, …, 10,000 heights, a single cutoff and every integer from 2 through 5,000.

| Window | First error was a member of a twin pair | Two-peak model identified the exact first error |
| :--- | ---: | ---: |
| Hann | 100/100 | 94/100 |
| Bartlett | 100/100 | 61/100 |
| Uniform | 31/100 | 0/100 |

These prefixes overlap. The counts describe this sweep and carry no independent-trial significance. “Twin” means a prime with a prime neighbor at distance two. The other member can still be correct. The model uses **known** twins to diagnose where the readout should break. It makes no fresh prediction of which integers are prime. This experiment concerns resolution in a simulation and establishes no new law of primes, proof of the Riemann hypothesis or physical origin for the zeros.

## Readout

With positive, dimensionless heights $\gamma_j$ and $T=\gamma_N$, label $n$ as prime when

$$
S_N(n)=-\frac{2\pi\sqrt n}{T\log n}\sum_{j=1}^{N} w(\gamma_j/T)\cos(\gamma_j\log n)>0.75.
$$

A first error is the smallest integer where that label disagrees with a sieve, in either direction. The sieve enters only after the sums. The normalization is motivated by [Landau's formula](https://www.sas.rochester.edu/mth/people/faculty/gonek-steve/assets/pdf/8-landau-form.pdf). For a fixed integer and the ideal spectrum under the critical-line assumption, the normalized target is 1 at a prime, $1/k$ at a prime power $p^k$, and 0 otherwise. The finite sums can overshoot and undershoot.

## A neighbor's contribution

Imagine a narrow peak at $\log q$ with amplitude $\log q/\sqrt q$ for each prime $q$. Restricting the heights and weighting them spreads an ideal peak into a profile $K(r)=\int_0^1 w(u)\cos(ru)\,du$. The argument at $p$ is $r=T\log(q/p)$. All weights have unit area on $[0,1]$. Here $s(r)=\sin(r)/r$ with $s(0)=1$.

| Window | Weight $w(u)$ | Profile $K(r)$ |
| --- | --- | --- |
| [Hann](https://docs.scipy.org/doc/scipy/reference/generated/scipy.signal.windows.hann.html) | $1-\cos(2\pi u)$ | $s(r)-[s(r-2\pi)+s(r+2\pi)]/2$ |
| [Bartlett](https://docs.scipy.org/doc/scipy/reference/generated/scipy.signal.windows.bartlett.html) | $4\min(u,1-u)$ | $\cos(r/2)s(r/4)^2$ |
| Uniform | $1$ | $s(r)$ |

Keeping just the two positive peaks and applying the readout normalization gives

$$
\widehat S_N(p)=1+\sqrt{p/q}\,\frac{\log q}{\log p} K(T\log(q/p)).
$$

Swap $p,q$ to estimate the other member. The diagnostic tests every known twin pair and takes the smallest member whose estimated score is at most 0.75. A blank in the output means no predicted crossing.

For 419 and 421 at 1,000 tones, $T=1419.42248$, $r=6.75917$, and $K_{\rm Hann}(r)=-0.431108$. This gives **0.56958 and 0.56820**, both within 0.0016 of their full sums. At 10,000 tones the phase is 47.03715 and the contribution shrinks to about −0.000033.

This is a local approximation. It omits other primes, powers, reflected peaks and smooth background terms. Uniform weighting has stronger distant side lobes and the pair model never predicts a crossing in this sweep. Even with Hann, 419 at 100 tones scores 0.684 whereas the model gives 1.827. The six Hann disagreements on the first error occur at 600, 1,700, 4,500, 5,300, 6,100 and 8,700 tones.

## Reproduce

Run from this folder with Python 3 and NumPy. The scripts select one BLAS thread.

```sh
python windows.py
python verify.py
```

The first command writes [prefixes.csv](prefixes.csv) and [pair419.csv](pair419.csv). The second checks the kernel integrals by quadrature, validates the summaries, and independently repeats the sums through the first error for all three windows at 1,000 and 10,000 tones.

The two input vectors contain one height per line, in ascending order, saved with 17 significant digits. Both are numerical approximations.

- [chamber.txt](chamber.txt) supplies prefixes up to 1,000 from the first 1,000 simulated minima in the project file `studies/nulls/direct/confirm_18.csv`, column `t`.
- [fourier.txt](fourier.txt) supplies all heights for prefixes above 1,000. It contains the first 10,000 values of `generated_gamma` from the project's `Tones-10000.csv`. Regeneration via `find(frequency_samples(), .0125)[:10000]` in `studies/horizon/tones/generate.py` agreed exactly in the checkout used. The first 1,000 values agree with the chamber to within $4\times10^{-11}$.

The larger runs use the independent Fourier calculation. They do not extend the simulated chamber itself beyond 1,000 tones.
