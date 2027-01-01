# One moving probe as an alternative to a sensor array

Can a single coherent detector recover the field and its slope at many angles? A constant drift separates clockwise and counterclockwise harmonics. An ideal lossless scan gives an exact Fourier reconstruction. A much shorter scan with a larger drift and a calibrated fit works in a simulated damped system. These experiments recover arbitrary signed mode coefficients. They do not compute prime labels or show that a ring resonates at zeta zeros.

## Exact lossless scan

For signed modes n from −K through K, set the quadratic rotation coefficient to one. A detector moving with angular velocity −v, or a fixed detector when the field has an equivalent imposed drift, measures

    X(t) = Σ cₙ exp[−i(n² + vn)t].

Use N equally spaced coherent samples on [0,T), where N is a power of two at least 2K+1. If the integer bins b(n) = T(n² + vn)/(2π) are distinct modulo N, one inverse FFT recovers every cₙ by selecting bin b(n) modulo N. The normalized sampling columns are orthogonal.

- **Slow drift.** T = 4π and v = ½ give b(n) = 2n²+n. The difference between two bins factors as (n−m)(2n+2m+1). The second factor is odd, so distinct modes in the band cannot collide modulo a power of two.
- **Fast drift.** T = π and v = 2K+1 give b(n) = (n²+(2K+1)n)/2. This is the triangular number at j = n+K minus the one at K. A collision would require 2N to divide (j−l)(j+l+1) for distinct indices j,l in [0,N−1]. The factors have opposite parity, and each has absolute value below 2N. Such a collision is impossible. The second difference of any bin polynomial here is T/π, so T = π is the shortest positive aperture for this *integer-bin* construction on at least three consecutive modes.

A coherent detector needs both quadratures. Alternatively, over two identical periods measure a real signal Yⱼ = Re(exp(−iπj/(2N)) Xⱼ) using a known reference. Then X[j] = exp(iπj/(2N))(Y[j] + iY[j+N]). The code checks this with two separately sampled periods. Ordinary intensity alone supplies insufficient phase information.

The [lossless test](probe.csv) recovered all 977 complex coefficients for K = 488 from 1,024 samples to relative error below 6 × 10⁻¹¹. Reconstructing the angular derivative at 60 positions gave error below 7 × 10⁻¹¹. The zero-drift control counts distinct bins for T = 2π. Opposite signs always coincide without drift. Finite sampling also requires the field to be band-limited and the detector to resolve the high temporal frequencies before deliberate aliasing.

[Stress tests](stress.csv) use the uncorrected FFT decoder. At K = 488, a fractional offset of 10⁻⁷ in the quadratic coefficient produces 1.87% coefficient error for fast drift. With the earlier ring's damping-to-rotation ratio D = tan(0.0045), both FFT designs have more than 98% error. These are individual seeded tests.

## Short damped scan

Change the model to exp[−(Dn² + i(n²+vn))t], use v = 16K and T = 2π/(12K), and round 3.125K samples up to a multiple of 32. This covers one and one-third turns. It requires rapid motion or an equivalent large linear term in the dispersion law. A calibrated least-squares fit replaces the FFT. The [damped test](short.csv) reports 12 random complex input fields for each band. We explored drift and duration at K = 488, then tested the rule on K = 309 and K = 512.

| K | Samples | Matrix condition number | Median relative error at 0.1% noise |
| ---: | ---: | ---: | ---: |
| 309 | 992 | 2.32 | 0.0863% |
| 488 | 1,536 | 3.25 | 0.0897% |
| 512 | 1,600 | 3.41 | 0.0914% |

Noise is independent complex Gaussian with RMS 0.1% of each trace RMS. The separate offset control perturbs the true quadratic coefficient by 0.01% while keeping the fit fixed. The measurements assume exact phase referencing and omit unwanted modes, correlated noise and actuator limitations. This is a computational option for synthesizing spatial probes after calibration. It retains the need for a known dynamical law and downstream processing.

## Reproduce

With Python, NumPy and SciPy, run either script alone to regenerate its CSVs. To check the archived data without rewriting them, use

~~~sh
python -B drift.py --check
python -B short.py --check
~~~

Related work includes [moving observations of periodic Schrödinger waves](https://arxiv.org/abs/1903.07804) and [permutation polynomials modulo powers of two](https://doi.org/10.1006/ffta.2000.0282). The sampling tests make no priority claim.
