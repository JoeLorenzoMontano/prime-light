# Gradient port · A passive analogue of the curved chamber

A passive circuit assembled from 84 closed-chamber coefficients gives **30 extremely deep reflection minima** in the band 5–51 kHz. The positions come from a frequency sweep and a local search. No reference zero or prime list enters circuit design or dip detection. Scoring uses the first 30 reference heights only after detection. The model deliberately uses the modular shape and a uniform loss offset of ¼, both motivated by the known modular scattering relation.

## From waves to an admittance

The wall is y = √(1−x²) + δ sin²(2πx) on 0 ≤ x ≤ ½. The sides and wall reflect. The model imposes one common pressure at y = H = 13. Our earlier Galerkin calculation supplies closed energies E and nonnegative port weights w. The powers of y below refer only to the uniform channel. Use q for normalized Laplace frequency, p = q + a, s = ½ + p. A real-frequency drive has q = it/2. The clock f = 500 t Hz is illustrative.

At the port, let A and B multiply the incoming and outgoing waves (y/H)^s and (y/H)^(1−s). The closed compliance G = Σ w/(E + p² − ¼) gives A + B = G[sA + (1−s)B]. Consequently the scalar return S = B/A = −(1−sG)/(1−(1−s)G).

Applying y∂y to each port wave multiplies its coefficient by s or 1−s. This changes the return to R = (1−s) S/s. This factor is finite and nonzero at the oscillatory zeros in our band. Direct algebra gives R = (1−Y)/(1+Y), where

    Y = [½ + (p²−¼)G]/p
      = h₀/p + Σ bⱼ p/(p² + dⱼ)
    dⱼ = Eⱼ − ¼
    bⱼ = wⱼ Eⱼ/dⱼ
    h₀ = ½ − ¼ Σ w/(E−¼)

The h₀ sum includes E = 0. The bⱼ sum excludes that mode. For the nominal chamber h₀ = 0.38297437, min bⱼ = 0.27184 and min dⱼ = 1.44708. The scalar equation extrapolated directly to a = ¼ has a problematic constant mode. Taking the port derivative cancels its transfer pole at s = 1. Here we synthesize **the reduced response itself** from positive elements, avoiding any physically unstable internal cancellation. For Re p > 0 each p/(p²+d) is half the sum of 1/(p+i√d) and 1/(p−i√d), with positive real part. This ensures passivity of the synthesized one-port. The original scalar PDE needs its own stability analysis.

With Z₀ = 50 Ω and Ω₀ = 2π × 1,000 rad/s each parallel branch has series inductance Z₀/(b Ω₀) and resistance a Z₀/b. These are followed in series by a parallel pair C = b/(d Z₀ Ω₀), Rₚ = Z₀d/(ab). For the h₀ branch take b = h₀ and omit the parallel pair. At a = 0 the series resistors vanish and the shunts are open. The ideal 1 V drive has a 50 Ω series feed. The measured complex reflection is 2V(port) − 1. See `components.csv` and `gradient.cir`.

## Cross-checks and controls

- In `network.py`, detect all local minima of |R| on a grid with step 0.005 in t from 10 to 102. Refine each in its two-neighbor bracket by minimizing the squared real and imaginary residuals. The baseline has 30 minima with maximum |R| below 1.97 × 10⁻¹⁰. Largest absolute height error is 4.59 × 10⁻¹⁰ or less. These are finite numerical near-nulls. Their exact vanishing on the real drive axis has not been established.
- The state representation uses a skew-symmetric matrix A with one static mode and rotational pairs at √d. The input vector B has entries √h₀, √b and zero on each partner coordinate. The determinant lemma gives zero and pole matrices A − aI ± BBᵀ, respectively. All nominal poles have negative real part. Of 73 computed zeros with 10 < 2 Im q < 102, 30 have |Re q| below 4.57 × 10⁻¹⁰. The other 43 have |Re q| above 3.99. Far-off-axis roots can be affected by the tail approximation. Changing a horizontally translates these zeros.
- ngspice 44.2 evaluated the netlist over 9,201 AC grid points. The largest complex discrepancy from the branch solver was 2.46 × 10⁻¹² or less. Separate single-frequency ngspice evaluations at the predicted minima confirmed a maximum |R| below 1.97 × 10⁻¹⁰. These last checks use the predicted dip locations. The 5 Hz simulation grid alone cannot certify that precision. The shared library warned that its optional spinit file was missing. All ideal component sweeps completed.
- At a = 0 reflection has unit modulus to rounding. At a = 0.24 and 0.26 all 30 dips remain visible, but none has amplitude below 10⁻⁶. The same threshold fails for every dip with either wall bend δ = ±0.0001 at a = ¼. Averaging those two complex returns before searching gives maximum position error 0.0000145, down from about 0.0063 each. The balanced control assumes perfectly opposed perturbations and equal phase calibration. This cancellation is consistent with eliminating an odd first-order error.
- In `tolerance.py` independent uniform component variations at ±0.01% and ±0.1% left 2,675 and 606 of 3,000 tracked minima within 0.01 height units of nominal, respectively. Each of 100 trials tracks 30 nominal positions in ±0.6 windows using a local unimodality assumption. They share a trial's component errors, so the 3,000 outcomes are correlated. The 1% stress case hit a search boundary 552 times, making position estimates unreliable. The feed remains ideal. No winding losses, parasitic coupling or measurement noise were added. The smallest target series resistance is only 0.03065 Ω, including all losses. This netlist is a simulation, with hardware feasibility still open.

## Files and reproduction

Run with Python, NumPy and SciPy in this folder. The optional ngspice rerun requires the ngspice shared library. The archived checks do not. The scripts write their own result tables.

```sh
python -B verify.py
python -B geometry.py
python -B network.py
python -B ngcheck.py
python -B tolerance.py
python -B verify.py
```

The bundled `coefficients.csv` and `targets.csv` came from the project's earlier cavity calculation. The perturbed tables came from the Horizon detector study. The optional geometry script recomputes them using polynomial orders 23 and 106, cutoff 52, port weight threshold 10⁻¹² and a ten-term high-energy quadrature. All coefficients reproduced exactly on our system. Very weak modes near the screening threshold can vary by solver. The bundled tables drive the circuit. Raw dips, state eigenvalues, independent scalar comparisons, circuit runs and scores are in the CSV files. For mathematical context see [Levitin and Strohmaier on modular scattering](https://eprints.whiterose.ac.uk/id/eprint/147183/1/LS-journal-v2.pdf).

## Does the undamped model suggest its own loss setting?

In a follow-up, `python -B calibrate.py` uses the circuit's computed complex zeros before adding loss. It keeps all with positive real coordinate and 10 < 2 Im q < 44. It finds the largest number of real coordinates within a sliding window, takes their mean and sets all resistors using this one loss parameter. The test then sweeps the higher range 44 ≤ t < 102. No target frequencies are supplied to either stage.

At each window width (0.00001, 0.001 and 0.01), 8 of 22 low-band coordinates in the nominal model clustered around 0.250000000067. All 22 higher dips fell below 10⁻⁶ at the inferred setting. For either small wall bend, the two wider windows still suggested a setting close to 0.25, but none of the 22 higher dips reached that threshold. For the narrowest window, weakly coupled modes in the bent chambers led the algorithm to a loss near 4 × 10⁻⁷. The ordinary drive-grid refinement failed. The calibration table labels those two cases underresolved and omits dip scores.

See [cluster results](calibrations.csv) and [dips at width 0.001](calibrated_dips.csv). These exploratory tests use the complete geometry-derived circuit model and an eigenvalue calculation. They do not amount to estimating the circuit from eight measured pitches. The circuit architecture, test band and loss convention used prior mathematical knowledge.
