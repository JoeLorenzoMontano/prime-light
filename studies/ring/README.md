# One ring, many frequencies

[Interactive ring](../../ring.html) · [Equal-count comparison](budget.csv) · [Interference forecasts](transfer.csv) · [Fresh paired recordings](repeat.csv)

**A single simulated field on a circle gave all 11,476 crossings of the earlier eight-family grid study.** Its modes rotate at rates proportional to square numbers. We obtain the other frequencies by mixing probe signals and transforming them over logarithmic time. That distinction determines what this experiment says about geometry.

Expanding from 24 to 60 angular positions allowed a test outside the original eight sign patterns. Before computing the new response, a model of interference between known primes gave the first missed prime as 10,151 with a score of 0.747285. The simulation first missed 10,151 at 0.747264. In a separate test we added noise before looking for crossings. Gradually fading the late samples cut total errors from 137 to two in 12 fresh paired simulations.

The mathematics of the circle, character weights and L-functions is classical. The measurements below are numerical. They do not identify a unique natural shape, validate hardware, establish a new prime law or settle the Riemann hypothesis.

## 1. The proposed physical system

A point pulse excites a continuous ring of radius one. Its field has two real components that we write as a complex value U. At dimensionless time τ the model is

    ∂τ U = (A + i B) ∂θ² U
    A = cos(2α),  B = sin(2α)
    U(θ,τ) = 2 Σ exp(−(A+iB)n²τ) cos(nθ),   n ≥ 1.

The spatial mean has been removed. For the main scan α = π/4 − 0.00225, so the rotation coefficient B is about 222 times the damping coefficient A. Every mode decays. The [solver](ring.py) samples one analytic trajectory. For efficiency it evaluates only the required angles at each group of time points. A probe count of 24 or 60 is distinct from the number of modes of the continuum. A polygon with only that many vibrating masses would have a different dispersion relation.

### Where the weights come from

The [calibration and geometry controls](routing/README.md) use the eight remainders coprime to 24. A matrix routed by multiplying the two labels modulo 24 gives eight sign eigenvectors. It gives the same signs for random probe values. This control shows how much the wiring supplies. A separate distance-only calculation on eight corners of an unequal-sided rectangular box gives the same sign basis under a specified labeling. It explains why three reflection axes work. Many side lengths would give the same signs.

For 24 positions we take the calibrated signs and infer the shortest compatible period q on these labels, filling the other residues of that period with zero. This gives eight primitive quadratic characters. Their discriminants are 1, −3, −4, −8, 8, 12, −24 and 24. The most extensive modulus for which all characters on invertible residues use real signs is 24. The [60-position extension](phase.py) deliberately supplies extra phases. Each channel combines one sign modulo 3, one modulo 4 and a power of the fourth root of unity i using the powers of 2 modulo 5. This gives 16 channels, eight complex and eight real. The labels in the phase files are channel indices from 0 to 15, distinct from discriminants.

### How a wave becomes a crossing

For a primitive character χ with period q, set a = 0 for an even character and 1 for an odd one. We take q evenly spaced positions from the full ring. Probe weights are the length-q Fourier transform of χ divided by 2q iᵃ. Even channels measure U. Odd ones measure its angular derivative. A value-only symmetric instrument would lose the odd channels. For z = u + iα, τ = π exp(2u)/q, the weighted sum after scaling is

    Fχ(z) = exp((½+a)z) Σ χ(n) nᵃ exp(−π n² exp(2z)/q).

We also rotate by half the negative argument of the root number εχ, computed from the normalized Gauss sum. The functional equation supplies the conjugate reflected half of the scaled signal. For real t and s = ½ + it the resulting Fourier transform is proportional to

    exp(αt) εχ^(−½) (q/π)^((s+a)/2) Γ((s+a)/2) L(s,χ).

This is a real signal, up to numerical error. For the trivial channel, regularize the missing constant before reflection. Its half-line trapezoid contribution before multiplying by step h is exp(iα/2) [½ + 1/(exp(−s h)−1)] / 2. This is the continued geometric series for the removed mean. [An independent amplitude check](heat/README.md) uses a different normalization and removes the poles with a differential operator. The two normalizations agree on crossing positions.

Pure diffusion poses a severe measurement problem. At t = 1,420 the even gamma envelope relative to its value at zero is about 10⁻⁴⁸⁵. Rotating the field during its decay changes the envelope. This depends on a particular dynamical law. Amplifying an already noisy heat measurement would amplify its errors too.

### Checks

We selected 10 < t < 1,420 and the line with real part ½ in advance. We detect sign changes and refine each with a local polynomial. Grid A uses step 0.0125 and tilt 0.00225. B uses 0.01 and 0.00275. Both use 2²⁰ FFT samples. These numerical checks cannot exclude missing close or even-multiplicity roots.

- All [11,476 positions](heights_A.csv) agree with the [previous lattice measurements](../lattice/README.md) to within 1.8 × 10⁻¹⁰. Changing scan grids moved them by less than 7 × 10⁻¹².
- The [24,793 new positions](phase_A.csv) agreed across grids within 9 × 10⁻¹². At 48 low, middle and high positions, [independent 30-digit Hurwitz evaluations](crosscheck.csv) gave absolute L residuals under 3.71 × 10⁻¹² and confirmed crossings on both sides. For all 24 samples from complex channels, reversing the character gave residuals above 0.1327.
- The [48 off-zero checks](heat/response.csv) on the 24-position system also tested the amplitude between crossings. The independent calculation uses α = π/4 − 0.002.

## 2. A forecast about interference

For each candidate n, the score is the mean across channels of

    −2π √n / (T log n) × Σ (1−cos(2πγ/T)) Re[conj(χ(n)) exp(iγ log n)].

Each channel contributes its positive crossing heights γ in the selected band. Count a score above 0.75 as prime. For comparisons across systems we test the same integers from 7 through 30,000 coprime to 120. There are 2,665 such candidates through 10,000 and 7,999 through 30,000. Divisibility by 2, 3 and 5 is therefore already used to filter the test list. No prime labels enter the wave simulation or its score.

The [separate forecast](forecast.py) **uses known primes**. It sums the [Hann interference profile](../lattice/windows/README.md) from primes up to ten steps away on either side with the same remainder. At 60 positions, 10,091 and 10,211 both weaken 10,151. The model predicted a first miss at 10,151 before calculating the new 60-position spectrum. Its score differed from the simulation by 0.0000211. The [forecast file](forecast.csv) and [checksum](forecast.sha256) identify the calculation. This was an exploratory prediction recorded in the session, without external preregistration.

We subsequently varied the upper limit from 350 to 1,400 by 50 plus 1,420. The model located the first error in 23 of 23 comparisons at 60 positions and 22 of 23 at 24. The exception at 24 positions and limit 450 is informative. It predicted 0.748104 for 1,283. The measured 0.750635 barely cleared the cutoff and the first miss was 1,303. The comparisons overlap. They test consistency and do not represent independent trials.

### Same number of retained frequencies

| Method | Maximum height | First error | Errors to 10,000 | Errors to 30,000 |
| --- | ---: | ---: | ---: | ---: |
| Ordinary Riemann | 21,783.28 | 5,639 | 138 | 1,012 |
| 24 positions | 2,773.46 | 8,093 | 75 | 1,071 |
| 60 positions | 1,420 | 10,151 | 0 | 1,169 |

Each method uses 24,793 tones. The 24-position result at fixed height 1,420 instead uses 11,476 and first misses 4,153. [Equal counts](equal_count.csv) and [equal heights](same_band.csv) answer different questions. Neither matches acquisition time, the number of measured samples or hardware cost. The ordinary method ultimately makes fewer errors across the longer interval. The threshold and the upper limit both matter.

## 3. The noise experiment

We added independent complex Gaussian sensor noise to the projected records **before** the logarithmic Fourier transform and crossing search. Orthogonality of the probe masks for the same period and parity allows sampling the projected noise with its exact variance. Different times and the two measurement types have independent noise. The fixed model sets the per-sensor RMS relative to the RMS over the corresponding group's entire time and angle record. The optimistic tracking control scales it separately at every time point.

We counted matches within 0.01 of a clean crossing, one to one. An unmatched reference may be displaced or missing. A classification is scored against a sieve even if some crossings move. A random initial phase control destroyed the useful signal. [All noise summaries](noise_summary.csv) also include fixed angular offsets and deviations from quadratic dispersion, each with a single specified perturbation pattern. The perturbations do not model all experimental drift.

### Fade out the late samples

At late times the ring falls quiet while the transform's scale factor keeps growing. After examining the initial noise sweep we tried a cosine fade from Aτ = 4 to 8, keeping earlier samples and removing all later ones. We applied it to the entire noisy signal. The same noise stream was used with and without the fade.

| Noise level, 60 positions | Full record | Late fade | Ideal gain tracking |
| --- | ---: | ---: | ---: |
| 0.1% | 12 | 0 | 0 |
| 1% | 809 | 112.5 | 0 |

Values are median errors through 10,000 over six runs. The tracking model requires noise that shrinks with the instantaneous signal. It is an optimistic comparison. See [sensor runs](noise60.csv), [24-position runs](noise24.csv) and [fade trials](taper.csv).

With the fade and cutoff unchanged, we ran seeds 9001 to 9012 at 0.1% fixed noise on 60 positions. Total errors on these [12 new recordings](repeat.csv) dropped from 137 to two. Ten had zero errors after fading. Two had one each at 9,871. There were 31,980 decisions on the same 2,665 integers. These are new noise draws, with no new integers or device data. The result supports a measurement strategy under the stated noise law. It does not establish a new fact about the distribution of primes.

## Reproduce

Use the project Python requirements. The read-only checks below run from this directory. The full check repeats the physical calculation, the 46 nested comparisons and the first fresh noise pair. Node exercises the viewer in a simulated DOM.

~~~sh
python -B verify.py
python -B verify.py --full
node check_view.js
~~~

To regenerate data, use a separate checkout on Linux. The stress scripts share arrays with forked workers. Run each script in a separate process. The two wide reference scans and the noise trials need more time and memory than the ordinary checks.

~~~sh
python -B routing/probe.py
python -B routing/corners.py
python -B ring.py
python -B forecast.py
python -B phase.py
python -B evaluate.py
python -B budget.py
python -B transfer.py
python -B crosscheck.py
python -B heat/limit.py
python -B stress.py
python -B taper.py
python -B repeat.py
python -B summarize.py
python -B view.py
~~~

Floating-point regeneration may affect the last digits. The checksum identifies the original forecast. An optional path passed to view.py writes an offline HTML file.

## Background and next test

- [Karlsson, section 2.1](https://arxiv.org/pdf/1907.01832#page=3) derives the zeta connection for the circle.
- [Kedlaya on Dirichlet functional equations](https://kskedlaya.org/18.785/funceq2.pdf) gives the classical theta and Mellin framework.
- [Elkies on Dirichlet characters](https://abel.math.harvard.edu/~elkies/M259.02/dirichlet.pdf#page=10) covers the exceptional role of divisors of 24. [NIST DLMF 5.11](https://dlmf.nist.gov/5.11#E9) gives the gamma asymptotics.
- [Hu et al.](https://arxiv.org/abs/2402.15003) demonstrate optical mode sorting with ring-core fiber and phase modulation. Sorting modes is only one ingredient of this proposed readout.

The next practical test is to measure the decay and phase of the first several modes of a real system, fit A and B on a subset and predict the remaining modes. Check angular slope sensing, correlated timing errors and gain drift before attempting a high-frequency reconstruction.
