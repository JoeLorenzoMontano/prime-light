# Where do the eight signs come from?

**Eight probes at the corners of a rectangular box reproduce the whole sign basis.** The response depends only on the distance between two probes. We compare its eigenvectors with the arithmetic sign patterns after computing them. A second experiment measures a circular response with a prescribed wiring rule. Its controls distinguish the effect of that rule from the effect of the signal. Both experiments test the sign vectors. Neither computes the positions of L-function zeros.

## A geometric realization with three reflection axes

[The box simulation](corners.py) places one probe at each corner of a box with sides 1, 1.5 and 2. For an impulse released at corner i, the modeled response at j is exp(−distance²/2). This is the free-space heat kernel at diffusivity times elapsed time equal to ½, normalized to a unit response at zero distance. The box specifies eight locations in a uniform medium. There are no reflecting walls.

Label corners by binary coordinates x,y,z in ordinary counting order. Along a single axis with side length a, the response matrix has diagonal entries 1 and off-diagonal entries exp(−a²/2). Its two modes have signs (+,+) and (+,−). Because squared distances add, the three-dimensional matrix is a tensor product of three such matrices. Its modes take all eight combinations of symmetry or antisymmetry under the three reflections.

The [eight computed eigenvectors](corners.csv) agree in every sign with the arithmetic basis when the probes are read in this order.

| Corner | 000 | 001 | 010 | 011 | 100 | 101 | 110 | 111 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Remainder | 1 | 5 | 7 | 11 | 13 | 17 | 19 | 23 |

This correspondence has a short explanation. The label 1 + 12x + 6y + 4z equals 13ˣ 7ʸ 5ᶻ modulo 24. All mixed products of 12, 6 and 4 are divisible by 24, and 13, 7 and 5 each square to 1 modulo 24. Multiplying two labels therefore adds the corresponding bits modulo 2. Each geometric sign vector is multiplicative on the eight labels. Any three-bit reflection basis admits this interpretation. These observations alone cannot determine a unique shape or its dimensions.

The equal-sided cube has only four distinct eigenvalues. The repeated eigenspaces admit many choices of basis. The selected rectangular box separates the eight eigenvalues, with a minimum gap above 0.07 in this normalization. A [label-permutation test](assignments.csv) held label 1 at the origin and assigned the remaining labels in all 5,040 orders. Exactly 168 orders preserved all eight characters, agreeing with the number of invertible binary changes of basis, 7 × 6 × 4.

The modulus 24 is also the largest positive integer for which every invertible remainder squares to 1. This property passes to each prime-power factor by the Chinese remainder theorem. An odd prime factor p must satisfy p−1 ≤ 2 since a quadratic has at most two roots over a field. Thus 3 is the only possible odd prime factor. Neither 9 nor 16 works, by testing 2 and 3 respectively. Every eligible modulus divides 24, and every unit modulo 24 squares to 1 modulo both 3 and 8.

### What happens when the probes move?

Each coordinate was displaced by independent Gaussian noise, with the original labels retained. The [recorded trials](jitter.csv) recovered all eight distinct multiplicative sign vectors in 500 of 500 trials at a coordinate standard deviation of 0.03 relative to the shortest edge, and 421 of 500 at 0.10. This checks rounded signs allowing row permutation. It says nothing about accurate amplitudes or frequency resolution.

## Circular probes and a wiring control

[The circle simulation](probe.py) uses 24 equally spaced sites on a radius-one continuous circle. We subtract the mean heat response and include the scaled negative angular gradient. At angle θ and positive time t, the sampled value is

    f(θ) = 2 Σ exp(−t k²) [cos(kθ) + √(2t) k sin(kθ)],   k = 1 to 64.

The matrix entry for unit labels a and b is the sample at 2πab/24 modulo a full turn. Among 31 times from 0.10 through 0.40, stepping by 0.01, we chose 0.28 for the largest minimum eigenvalue spacing divided by the Frobenius norm. This selection uses no sign table. Doubling the mode count to 128 left the samples unchanged to within 10⁻¹³ at the selected time.

The heat component alone has rank four. The gradient supplies the other four directions. We orient each eigenvector to be positive at label 1 and round each entry by its sign. Tests for distinctness and multiplicativity on the eight units give [all eight vectors](signs.csv). For each vector, the smallest divisor d of 24 determining its values on the units is its conductor. The discriminant label is d times the sign at label 23.

**The wiring already encodes these signs.** For any function f on the units and any multiplicative sign χ, changing variables to r = ab gives

    Σ_b f(ab) χ(b) = χ(a) Σ_r f(r) χ(r).

Thus any choice of sample values gives the same eigenbasis, subject to ambiguity at repeated eigenvalues. Replacing the entire signal with a random vector still produced the eight signs. Replacing ab by a+b in the sample address instead gave four multiplicative rounded vectors. In the original eigenbasis, the off-diagonal part of the addition matrix had 75.4% of its full Frobenius norm. The corresponding ratio for the multiplication matrix was below 10⁻¹⁴. See [controls](controls.csv).

[Noise trials](noise.csv) compare a shared perturbation per sample with independent perturbations per symmetric matrix entry. Each perturbation is Gaussian with standard deviation specified relative to the root-mean-square value of the noiseless matrix. At 10% noise the shared perturbations preserved all eight signs in 500 of 500 trials and the independent perturbations in 351 of 500. At 30%, the counts were 500 and 22. These are synthetic stress tests of specific geometries and noise assumptions. The reported rates do not measure hardware performance.

## Reproduce

Use Python 3.10 or later and NumPy. Run these commands from this folder to check stored files. Omit the flag to regenerate. The two scripts use fixed random seeds 2401 and 2402. Neither generator reads reference sign tables, primes or zero heights.

~~~sh
python -B probe.py --check
python -B corners.py --check
~~~
