# Shared grid tones and prime interference

[Interactive lab](../../lattice.html) · [All 3,332 candidate scores](spectra/comparison.csv) · [Changing the height range](spectra/sweep.csv) · [Neighbor diagnostics](spectra/gaps.csv)

A square and a triangular grid share a sequence of mathematical frequencies. The extra frequencies in each grid carry a repeating sign pattern. Those signs allow a finite set of cosine waves to distinguish peaks near 419 and 421. The same method leaves interference between primes in the same remainder class. At height 1,420 its first Hann error is 4,153, between two other primes at distances of 24.

These are numerical experiments built from classical arithmetic. We selected the grids, transform, line of evaluation and extended sign patterns using known theory. No physical device was involved. The work makes no claim of a new prime law, a novel theorem, a proof of the Riemann hypothesis or a speed advantage for prime testing.

## 1. What counts as a tone?

Imagine putting a dot at each grid point and counting how many dots are at each squared distance from the center. Smooth those counts at a succession of scales. Apply a Fourier transform along the logarithm of scale and record real zero crossings. We call their positive positions **tones**. They are dimensionless. A tone at height γ contributes a wave cos(γ log n) to the signal at every integer n.

The square uses squared lengths x²+y² and the triangular grid uses x²+xy+y². [The sweep](spectra/geometry.py) does not read primes, reference zeros or zeta evaluations. We kept 10 < γ < 1,420. An ordered one-to-one match required an absolute difference below 0.00001.

| Response | Crossings | Matches to shared square and triangular set |
| --- | ---: | ---: |
| Square | 2,312 | 1,000 |
| Triangular | 2,246 | 1,000 |
| Rectangular, x²+5y² | 1,942 | 0 |
| Sheared, 2x²+2xy+3y² | 1,784 | 0 |
| Rectangular plus sheared | 2,672 | 1,000 |
| Rectangular plus 1.01 times sheared | 2,480 | 16 |
| Rectangular minus sheared | 2,672 | 0 |
| Stretched square, squared-length coefficients exp(±0.013) | 1,542 | 0 |

All 1,000 common positions matched the first 1,000 [separately calculated Riemann zero heights](spectra/zeros.csv). The maximum discrepancy using the square position was 1.32 × 10⁻¹¹ on grid A. The closest square-only and triangle-only positions were about 0.0001602 apart. The 16 matches in the unbalanced control are tolerance-dependent near coincidences. An absence of matches at this precision says nothing about a nearby broad minimum.

The product identities explain why this works. Write E(Q) for the sum of Q(x,y)⁻ˢ over all nonzero integer vectors. Write L(D) for the primitive quadratic Dirichlet L-function of discriminant D. Before area normalization,

- Square gives 4 ζ L(−4).
- Triangular gives 6 ζ L(−3).
- The sum of the two discriminant −20 forms gives 2 ζ L(−20).
- Their difference gives 2 L(−4) L(5).

The last response contains every one of the 1,312 square-only tones. Shared tones between two arbitrary grids need not be Riemann zeros. The arithmetic of the factors matters.

### A prediction recorded before calculating the test response

Remove the 1,312 square-only tones from the −20 difference. This leaves 1,360 positions. Merge them with the 1,246 triangle-only positions and sort. The result should be the difference response for two new grids because L(−3) L(5) is the other combination of those factors. This is a prediction guided by the identity. The test data were withheld from the calculation of the predicted positions.

| Check for Q₁ = x²+xy+4y² and Q₂ = 2x²+xy+2y² | Crossings | Matches to 2,606 predictions |
| --- | ---: | ---: |
| E(Q₁) − E(Q₂) | 2,606 | 2,606 |
| E(Q₁) − 1.01 E(Q₂) | 2,462 | 80 |
| E(Q₁) + E(Q₂) | 2,608 | 0 |

Maximum position difference was 3.17 × 10⁻¹⁰ or less on grid A and 1.22 × 10⁻⁹ or less on B. See [predictions](spectra/predicted_A.csv), [original file checksums](spectra/forecast.sha256), [test positions](spectra/challenge_A.csv) and [code](spectra/challenge.py). The hashes identify files from the original run. Floating-point variations on regeneration can change the last digits. A checksum alone does not certify chronology. This was an exploratory test with no external preregistration.

The stronger algebraic relation is 3 E(square) Δ₁₅ = 2 E(triangle) Δ₂₀, where Δ is the difference between the two full sums for the specified absolute discriminant. [Integer checks](spectra/identity.py) confirm that relation and 14 product identities coefficient by coefficient through n = 10,000. These 150,000 checks use lattice counts and Dirichlet convolution. They are separate from zero finding.

## 2. What extra tones carry

[The readout](spectra/scores.py) uses the following score in one channel, with weights w of unit integral on [0,1].

    S(n) = −2π √n / (T log n)  ×  Σ w(γ/T) cos(γ log n)
    Hann        w(u) = 1 − cos(2πu)
    Bartlett    w(u) = 4 min(u, 1−u)

The chosen normalization targets 1 at primes, 1/k at prime powers pᵏ and zero at mixed composites for the ordinary spectrum. In a quadratic character channel the target becomes χ(p)ᵏ/k. This is motivated by the coefficients of log L and the explicit formula. Finite weighted sums have errors. A half-height peak at 25 comes from its exponent 2. The real coordinate ½ is a separate feature of the chosen transform.

We kept positions from 2 to 31 with shared score above 0.75, rounded the other scores to the nearest integer, and searched periods 1 to 12 in order. We chose the first period with a consistent sign for each observed remainder. An unseen remainder was assigned zero. This restricted search recovered three familiar character patterns without using a prime label.

| Set of extra tones | Shortest consistent period | Positive remainders | Negative remainders |
| --- | ---: | --- | --- |
| Square only | 4 | 1 | 3 |
| Triangular only | 3 | 1 | 2 |
| Remainder of the −20 difference | 5 | 1, 4 | 2, 3 |

At the 157 primes from 32 through 1,000, all 471 signs agreed with these rules. This checks signs **conditional on primality**. It does not predict which 157 numbers are prime. The finite signals eventually give wrong signs. See [scores up to 1,000](spectra/readout.csv). At 11 the shared score is +1.000002, the square-only part is −0.999998 and the triangular-only part is −0.999994. The near cancellation hides 11 in both complete grids.

## 3. Eight families separate remainders

For a fuller test we deliberately chose the eight primitive characters with discriminants 1, −4, −3, 12, 8, −8, −24 and 24. The period-5 experiment is separate. [Additional grids](spectra/extend.py) give the missing factors using discriminants −7, −8, −24, −84 and −168. In the last two cases the four forms in the listed order have signs +,+,−,−. Removing the common L(−7) positions leaves L(12) and L(24), respectively. The full channel counts are 1,000, 1,312, 1,246, 1,558, 1,467, 1,466, 1,714 and 1,713.

The only possible remainders of primes above 3 upon division by 24 are 1, 5, 7, 11, 13, 17, 19 and 23. Each has its own eight signs. Multiply each channel score by its sign for n, then average. The arithmetic weight of a line at m in a readout focused on n is

    (1/8) Σ χ_D(n) χ_D(m).

When m and n are both coprime to 24, this is exactly 1 for matching remainders and 0 otherwise. This is character orthogonality. For example, the sign vectors for 419 and 421 agree in four places and disagree in four, so the unwanted contribution cancels. For 4,153 and 4,177 they agree in all eight. The latter peaks still interfere.

This cancellation concerns ideal arithmetic coefficients. Our transform keeps a finite band of real crossings, misses low heights below 10 and omits smooth terms. It uses primitive characters, so powers of 2 and 3 can leak through. For n coprime to 24, the weight for 2ʲ is ¼ if n ≡ 2ʲ modulo 3 and zero otherwise. For 3ʲ it is ½ if n ≡ 3ʲ modulo 8 and zero otherwise. The sign rules were supplied for this eight-channel experiment. The geometry already encodes number theory.

### Equal number of tones

We kept the same 1,666 integers coprime to 24 from 5 to 5,000 and the same 3,332 through 10,000 for every method. Classify as prime if the score exceeds 0.75. The ordinary comparison uses the first 11,476 Riemann tones through 11,127.58935, computed with the [earlier Fourier solver](../horizon/tones/generate.py). The eight-channel method uses 11,476 tones across eight sets through height 1,420. Matching the number of retained tones does not match total acquisition cost, bandwidth or computational work.

| Method | First error | Errors through 5,000 | Errors through 10,000 |
| --- | ---: | ---: | ---: |
| 1,000 shared tones, Hann | 419 | 393 | 931 |
| 11,476 ordinary tones, Hann | 2,969 | 93 | 296 |
| Eight sets, Hann | 4,153 | 40 | 356 |
| Eight sets, swap the signs of the final two channels, Hann | 7 | 350 | 740 |
| 11,476 ordinary tones, Bartlett | 3,119 | 88 | 285 |
| Eight sets, Bartlett | 4,177 | 23 | 344 |

All errors in the two main 11,476-tone methods at the 0.75 cutoff were missed primes. The swapped-sign control preserves an initial assignment error encountered during development. When the signs are assigned correctly the first error moves later, while the total errors through 10,000 favor the ordinary signal.

We repeated the comparison at 23 height limits from 350 to 1,400 by 50 plus 1,420, using both weightings. All 46 nested comparisons delayed the first error. The combined method made fewer errors through 5,000 in 17 runs, tied in one and made more in 28. Through 10,000 it made fewer errors in 10 of 46. These comparisons reuse tones and integers. They are descriptive counts, with no independent-trial significance. [Threshold sensitivity](spectra/robustness.csv) shows a later first error in 46 of 46 runs at each cutoff 0.55, 0.65, 0.75 and 0.85, and 30 of 46 at 0.95.

### Why 4,153?

The four primes 4,129, 4,153, 4,177 and 4,201 lie 24 apart. The [finite-window profile](windows/README.md) estimates the damage at 4,153 from either immediate neighbor alone at a minimum score of 0.834. Adding both gives 0.676, near the measured 0.681. Including primes at up to ten steps of 24 gives 0.68096.

Every first error across the 46 eight-set trials has a prime neighbor at distance 24. The ordinary comparison has a neighbor at distance 2 in all 46. The nearest pair in isolation predicts the exact first error of the combined method only 4 times. Including both directions at one step gets 37 of 46. Summing through ten steps gets 43 of 46. This is a retrospective diagnosis using known primes. It ignores prime powers, smooth terms and long tails. See [diagnostic code](spectra/gaps.py) and the [separate 100-prefix window experiment](windows/README.md).

## 4. Numerical method and limits

For a positive quadratic form Q let A be the square root of its matrix determinant. At log scale u put r = π Q exp(u)/A and sum over nonzero lattice vectors.

    K(u) = exp(u/2) Σ r (r−2) exp(−r)

This is the operator d²/du² − ¼ applied to the area-normalized theta sum multiplied by exp(u/2). In two dimensions the unit-area lattice is equivalent to its dual up to rotation. Poisson summation makes K even. Mellin transformation and continuation give the Fourier transform at t as s(s−1) (A/π)ˢ Γ(s) E(Q,s), with s = ½ + it. We choose the line in advance. The calculation cannot test whether all zeros lie on it.

A contour shift by i(π/2 − tilt) scales the transform by a nonzero exponential and helps avoid underflow. Grid A uses height step 0.008, tilt 0.006 and tail cutoff 54. Grid B uses 0.005, 0.007 and 62. Both use 2²¹ FFT samples and 10th-degree local interpolation. We examine extrema to catch close pairs inside a bin. For the new pair on A there were only 2,584 coarse sign changes and 2,606 refined crossings. The two grids share the algorithm. Their agreement is a convergence check, with no guarantee of completeness or detection of even-multiplicity zeros.

A separate [exact visible-direction experiment](rays/README.md) recovers the prime-power weights in all 999 columns from 2 to 1,000 using a multiplicative logarithm. It helps explain what the finite wave readout approximates.

## Reproduce

Use the project requirements. Run these commands from this directory. The first group leaves the stored results intact. The full check repeats the 46 comparisons on grid B. The Node test exercises the page logic using a simulated DOM.

~~~sh
python -B verify.py
python -B spectra/check.py --full
node check_view.js
~~~

To regenerate the numerical data in a disposable checkout, use the order below. The checksums identify the archived predictions. If regenerating on a different machine, compare positions numerically as well as checking the original file hashes. Regenerating predictions can change the hashes, so run the original read-only checks before overwriting the archive.

~~~sh
python -B spectra/geometry.py
python -B spectra/predict.py
python -B spectra/challenge.py
python -B spectra/extend.py
python -B spectra/reference.py
python -B spectra/compare.py
python -B spectra/sweep.py
python -B spectra/gaps.py
python -B spectra/identity.py
python -B rays/directions.py
python -B windows/windows.py
python -B make_view.py
~~~

The optional first argument of make_view.py is a path for a self-contained HTML export. The numerical generators are intended as separate processes.

## Sources and next test

- [Baake, Scharlau and Zeiner, equations 3.1 and 4.1](https://www.impan.pl/shop/publication/transaction/download/product/83737) give the square and triangular field zeta products.
- [Lee, pages 1–3](https://arxiv.org/pdf/1204.6297) discusses Epstein zeta functions and the two discriminant −20 forms.
- [Stopple, equation 12](https://web.math.ucsb.edu/~stopple/DHP.notes.pdf#page=9) and [Murty and Osburn, Theorem 2.3](https://arxiv.org/pdf/math/0412237#page=3) give the factorization for genus characters.
- [Kedlaya on primes in arithmetic progressions](https://kskedlaya.org/ant/chap-primes-in-ap.html) and [Granville, section 11.8](https://dms.umontreal.ca/~andrew/Courses/Chapter11.pdf#page=5) cover character sums and explicit formulas.
- [Gonek on Landau’s formula](https://www.sas.rochester.edu/mth/people/faculty/gonek-steve/assets/pdf/8-landau-form.pdf) gives background on ordinary zero sums.

A useful next test would add controlled noise before detecting the crossings, with equal acquisition time across methods. It should measure errors over a preselected range and record both missed roots and spurious crossings. The present experiment assumes exact grid formulas. Its advantage on the first error alone is insufficient evidence for a physical detector.
