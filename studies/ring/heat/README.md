# Why a real heat signal loses the high tones

This is an independent check of the absolute transformed signal at six sample heights. It tests the signal between crossings, where magnitudes can be checked against independently evaluated functions. It does not establish that a physical sensor can locate the crossings.

## Direct observation and modeled quadratures

Let θ be the angle around a unit circle. Start with equal Fourier amplitudes for every signed integer mode n. A point pulse has this property up to normalization. The modeled field U has two real components, represented as a complex number. With dimensionless time τ,

    ∂τ U = (A + i B) ∂θ² U
    A = cos(2α), B = sin(2α)
    Uₙ(τ) = exp(−A n² τ) exp(−i B n² τ).

For positive A the evolution damps the field. Integrating by parts gives d‖U‖²/dτ = −2A‖∂θU‖² after smoothing the pulse. The α = 0 case is ordinary diffusion. For this numerical check we also use α = π/4 − 0.002, so B/A is approximately 250. This is an idealized dispersive model. A physical device would need a quadratic mode law for both decay and rotation, calibrated probes and enough bandwidth to resolve the required modes.

At 24 angles θⱼ = 2πj/24, assign probe weights equal to the discrete Fourier transform of the desired periodic character χ divided by 24. Then Σⱼ wⱼ exp(i nθⱼ) = χ(n). This check supplies the sign patterns. Even channels use U. Odd channels require a spatial slope measurement (1/i)∂θU, or the equivalent mode weighting. A count of 24 angular sites does not imply that a ring truncated to 24 modes would be adequate. The largest cutoff in this check is 332 positive modes plus their negative partners. We combine exact Fourier modes before summation and round the analytically integral probe gains to suppress floating-point roundoff. This is an ideal response with no sensor noise.

## Scale and transform

For discriminant D, put f = |D| and let a = 0 for even and 1 for odd characters. With s = ½ + it, z = u + iα and τ = π exp(2u)/f, the signal including its scale weight is

    F(z) = 2 exp((½+a)z) Σ_{n≥1} χ(n)nᵃ exp(−π n² exp(2z)/f).

The Fourier transform in u with positive exponential sign, at α = 0, gives

    Λ(s,χ) = (f/π)^((s+a)/2) Γ((s+a)/2) L(s,χ).

This follows by a change of variable in the Mellin integral in the region of absolute convergence, then continuation. For the principal case D = 1 we use the full theta series including the constant mode and apply d²/du² − ¼ to the weighted signal. This removes the poles and gives s(s−1)Λ(s). The transformed field is a processed observable of the circle. Its zero heights differ from the underlying rotation frequencies B n².

On shifting the integration contour back to the real axis, the transform from the complex samples is multiplied by exp(αt). Hence the same roots appear with a different amplitude envelope. Constructing the two-component evolution above produces those samples directly in a model. Multiplying a noisy measured real transform by exp(αt) would also multiply its errors.

The gamma factor at t = 1,420 has the following magnitudes relative to its value at zero, including pole removal where indicated.

| Channel | Base-10 logarithm of relative envelope |
| --- | ---: |
| Even | −485.227 |
| Odd | −483.330 |
| Zeta with poles removed | −478.320 |

These values describe one factor. The full amplitudes also depend on L(s,χ). At t = 1,420 the full, unshifted magnitudes from the reference calculation range approximately from 10⁻⁴⁸⁵ to 10⁻⁴⁷⁸. Direct double-precision quadrature instead returned residuals of order 10⁻¹⁷ to 10⁻¹⁶. The shifted model gave relative discrepancies below 3 × 10⁻¹¹ across all 48 sampled combinations of height and channel on the original run. This comparison measures numerical conditioning. It does not specify a universal sensor precision requirement.

## Reproduce

Run `python -B limit.py` with NumPy, SciPy and mpmath to regenerate [response.csv](response.csv). The sum integrates only positive log scales and uses the reflection symmetry of the ideal completed kernel to obtain the other half. The step is 0.000125 over 0 ≤ u < 7, with mode truncation beyond a decay exponent of 58. The reference uses 42-digit Hurwitz zeta evaluations or ordinary zeta for D = 1. The precise roundoff residuals differ by platform.

A physical test should compare both signs of log scale, perturb the mode law and sensor positions before combining the probes, and include errors in the slope and curvature operations. The finite-band simulation assumes the ideal reflection relation in advance.

Background on the [Mellin transform of theta](https://people.reed.edu/~jerry/311/feqn.pdf), [Dirichlet L-functions](https://dlmf.nist.gov/25.15) and [gamma decay, equation 5.11.9](https://dlmf.nist.gov/5.11#E9).
