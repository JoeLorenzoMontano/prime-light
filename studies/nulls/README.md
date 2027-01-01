# When the echo disappears

[Interactive reflection lab](../../nulls.html) · [Chamber scores](direct/scores.csv) · [1,000 heights](direct/heights.csv) · [Circuit](gradient/README.md) · [Phase measurements](offaxis/README.md)

**The simulated reflected wave has deep minima at the first 1,000 Riemann zero heights when we apply a particular shift.** In the ordinary lossless chamber the reflected amplitude stays at one. The phase of that lossless signal is enough to estimate the shift numerically for this ideal geometry.

This experiment bypasses the [earlier formula-assisted reconstruction](../horizon/README.md). There are no prime lists, target heights, zeta evaluations or Riemann–Siegel sums in the direct wave solver or dip search. The modular shape, choice of wave equation, search region and normalization were guided by known mathematics. The reference sequence was already familiar to the project. This is an exploratory replication and engineering test.

## Three questions

| Test | Finding | Limit |
|---|---|---|
| Can we infer the second coordinate? | Two fits to the lossless phase agreed on 640 complex zeros. Their depths clustered near 0.5. | The first fit also found six false candidates. We developed the consistency check while exploring these data. |
| Does the chamber calculation produce near-zero returns at those heights? | A shift estimated using only the low band gave 1,000 deep minima, matched in order with no extras. A denser run repeated the result. | The shift evaluates an ideal open chamber at complex frequency. This is a different experiment from driving its lossless port at real frequency. |
| Is an analogous response possible with passive components? | A separate 84-branch circuit had 30 near-nulls under real alternating-current drive. ngspice agreed with the branch calculation. | The ideal component model is sensitive to tolerance and wall shape. No physical prototype was tested. |

## The mathematics behind the measurement

Use the even sector of the hyperbolic modular domain. In coordinates x,y, the wave speed is proportional to y. The sector lies between x = 0 and x = ½, above the reflecting arc x² + y² = 1, extending upward without a cap. Reflect in the sides to obtain the paired full domain. The constant horizontal channel is

    U = y^s + S(s) y^(1−s) + decaying horizontal modes
    s = ½ + a + it/2
    −y²(Uxx + Uyy) = s(1−s) U.

For a = 0 the constant channel has unit reflection magnitude. The known analytic scattering formula is

    S(s) = Λ(2s−1) / Λ(2s)
    Λ(v) = π^(−v/2) Γ(v/2) ζ(v).

Thus at a = ¼ the numerator is Λ(½ + it) and the denominator is Λ(3/2 + it), which has no zeros there. An ordinary critical-line zero produces a scattering zero on this shifted slice. This relationship predates the experiment. A zero off the critical line would lie at a different shift. Scanning one slice cannot exclude such zeros.

The main simulation calculates S by matching the wave across the geometric identifications. It expands horizontal cosines with vertical factors √y K_(s−½)(2πny), using a contour-shifted Fourier integral for K. Points on a low horizontal line are translated and inverted into the domain. Projecting the equality of the fields at equivalent points and eliminating nonconstant modes leaves the ratio of outgoing and incoming coefficients. Both incident and returning basis functions are evaluated independently. The long sweeps use local 24-node interpolation in log Bessel argument. The exact scattering formula enters the benchmark only in [score.py](direct/score.py).

## How the single setting was chosen

1. The initial 201-dip check used the known value a = 0.25. The off-axis analysis let the data determine the imaginary coordinate of the zeros from lossless phases. A rational approximation consistent with unit magnitude on the real axis estimated both coordinates. See [the method, rejected roots and noise trials](offaxis/README.md).
2. For the longer test we restricted the input to the first 425 phases, from 0 to 106, from the previous chamber simulation. In 10 ≤ Re t < 100, two local fits agreed on 29 candidates. We used the mean of −Im t / 2 for these candidates. The resulting [shift](direct/calibration.csv) was 0.24999999999970282. The factor of two comes from the choice s = ½ + it/2 in the lossless model. The fit allowed depths from 0.13 to 0.90. The shift was never rounded to 0.25.
3. With that parameter fixed, a new calculation generated a complex return all the way to 1,422. On the interior interval 10 < t < 1,420, we found local minima of the magnitude after interpolating the real and imaginary parts. The minimum of only one part could be an ordinary phase rotation. We called a minimum deep if |S| < 10⁻⁷. The tolerance is numerical.
4. Only after extraction did we compare against a reference generated from Hardy Z by Euler–Maclaurin summation and bisection. A match required a unique reference within 10⁻⁵ height units. We also checked the full sorted order. No scale, offset or pointwise alignment was fitted. The 968 reference heights above 106 are a check of that setting within the same known model. No historically blind discovery is claimed.

## What changed under refinement

| Sweep | Step | Interpolation nodes | Minima | Deep matches | Largest matched height error |
|---|---:|---:|---:|---:|---:|
| Lower band through 398, a = ¼ | 0.0625 | 18 | 201 | 201 | 5.43 × 10⁻¹² |
| Lower band with changed discretization | 0.05 | 18 | 201 | 201 | 7.88 × 10⁻¹² |
| Long band, inferred setting | 0.125 | 18 | 1,000 | 988 | 5.07 × 10⁻⁷ |
| Same samples, longer interpolation | 0.125 | 28 | 1,000 | 1,000 | 3.49 × 10⁻⁷ |
| Denser long sweep, inferred setting | 0.0625 | 18 | 1,000 | 1,000 | 3.73 × 10⁻¹¹ |

Values in the last column are rounded upward. The denser sweep changed the sampling line, mode count, quadrature, contour shift and frequency step. It used the original 18-node interpolation. Its largest fitted residual was below 9.59 × 10⁻¹². Maximum discrepancy of the sampled complex field with the analytic check was below 3.81 × 10⁻¹¹. These are numerical differences, not rigorous error bounds.

The first long run missed the amplitude cutoff for 12 dips. The 28-node run originally skipped the last two dips because the code discarded a full stencil at each end. The matching interval stayed fixed and the implementation now uses the actual half-width needed. The viewer uses the 28-node results. The independent denser sweep has [its own dip list](direct/confirm_18.csv).

### Controls

- With shift 0 the maximum deviation from unit magnitude was below 6 × 10⁻¹⁰ over the lower test interval. At shifts 0.18 and 0.34 there were still 201 local minima each. None met the depth threshold. A list of approximate pitches alone does not demonstrate cancellation.
- Change the width from 1 to 2 cos(π/q). On 10 < t < 158 the 45° chamber (q = 4) had 63 minima, including 57 deep matches and six shallower dips. The 36° chamber (q = 5) had 74 minima and zero deep matches. The same zero list can therefore survive certain changes in geometry. The 36° result refers only to this resolution and threshold.
- In a synthetic phase test the fitting method recovered 16 added roots at other depths. With phase noise of 0.001 radians, the two-fit agreement rule lost about 12% of the targets in 12 repeats. Sampling and noise are important even when the ideal sweep is successful.

## Toward a physical instrument

A shift in the scalar spectral equation by itself does not establish a stable passive realization. With time dependence exp(iωτ), ω = t/2, a naïve time equation at a = ¼ has the operator −Δ_h − 3/16. The spatially constant mode can grow. We instead built the [reduced gradient response](gradient/README.md) directly as an ideal circuit with positive component values. The finite model has its own truncation errors. Its return has a different normalization but preserves the relevant nonreal scattering zeros in the ideal transfer relation.

Before setting the circuit loss, eight of 22 complex zero coordinates in a low band agreed closely. Using their mean for the common shift produced 22 deep dips at higher frequencies. Retuning this way after either small wall bend yielded zero deep higher dips. The nominal circuit's 30 near-nulls were also checked in [ngspice](gradient/spice_dips.csv). These are simulated voltages. The clock of 500 Hz per height unit is a design convention.

A useful next test is to introduce independent component and instrument errors and estimate the common shift from measured port phase alone. Compare a single network with a pair of oppositely perturbed networks. Lock thresholds before testing new perturbations. Track unexpected dips, missed dips, and how much phase calibration is needed for the two returns to cancel their leading errors.

## Reproduce

Install the [repository requirements](../../requirements.txt). The checks run on the archived data. Node is optional for the web checks.

```sh
python -B verify.py
node check_view.js
```

For a full numerical rerun, work from this directory in a disposable checkout. These commands overwrite generated tables. The longer sweeps can take several minutes and use several GB of RAM. The [phase](offaxis/README.md) and [circuit](gradient/README.md) folders document optional input regeneration and ngspice.

```sh
export OPENBLAS_NUM_THREADS=1
(cd offaxis && python -B infer.py && python -B diagnose.py && python -B score.py && python -B repeats.py)
(cd direct && python -B chamber.py && python -B readout.py && python -B extend.py && python -B confirm.py && python -B locate.py)
(cd direct && python -B reference.py && python -B score.py)
(cd gradient && python -B network.py && python -B calibrate.py && python -B tolerance.py)
python -B make_view.py
python -B verify.py
```

The viewer opens from [nulls.html](../../nulls.html) with its bundled data. To make a single-file copy, run `python -B make_view.py PrimeLight-Nulls.html`. The browser test uses simulated controls and checks the plotted amplitudes and circuit settings.

## Prior work

- [Levitin and Strohmaier, §7.3, equation 12](https://eprints.whiterose.ac.uk/id/eprint/147183/1/LS-journal-v2.pdf) gives the modular scattering formula.
- [Cakoni and Chanillo, §3.2, Remark 3.8](https://sites.math.rutgers.edu/~chanillo/te.pdf) discusses the corresponding transmission parameters and spectral parabola.
- [Chong et al.](https://arxiv.org/abs/1003.4968) and [Chen and Anlage](https://arxiv.org/abs/2202.13539) discuss scattering zeros, absorption and complex frequency in wave systems.

The calculations reproduce known structure. They establish neither a proof of the Riemann hypothesis, a unique underlying geometry, nor priority for a new physical principle.
