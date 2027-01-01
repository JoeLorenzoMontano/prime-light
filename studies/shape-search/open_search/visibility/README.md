# Visibility at a common drive and pickup

For the frozen winner (seed 1032), the relative **raw** residue threshold 0.001 fails when all poles in the chosen frequency band are included. A follow-up question is whether the ringing left after an impulse favors the original 14 modes. In this particular simulation the answer is yes. The follow-up test was chosen after seeing the raw result.

## What was computed

The state is a vector of modal displacements followed by velocities. The existing open-guide model returns the state matrix L and the outlet coupling d. Drive with an impulse of generalized force distributed along d and observe outlet velocity. For b = [0, d] in block notation the transfer function is

    T(s) = bᵀ (sI − L)⁻¹ b.

For a simple pole z with right and left eigenvectors v and w, the complex residue is

    r = (bᵀ v) (w* b) / (w* v).

Here * means conjugate transpose. At model time t the magnitude of the coefficient of that one complex exponential is |r| exp(Re(z)t). The script divides each such magnitude by the largest in the same positive-frequency band and keeps fractions at least 0.001. It uses no lower or upper decay cutoff for this choice. Both conjugate terms have the same magnitude. This is a modal contribution to a modeled impulse response, distinct from the location or amplitude of a measured peak. Frequencies in Hz use the locked illustrative calibration. The gate time is in model units.

## Results

Each row includes every pole in the indicated open interval on Im(z), independent of decay. The reference set uses the earlier 0.6 < −Re(z) < 1.5 rule only for comparison. All raw selections below are fast terms outside that set. All selections at t = 10 match the reference set exactly.

| Grid | Band | All | Raw kept | Kept at 10 | Minimum kept fraction at 10 | Maximum excluded fraction at 10 |
|---|---|---:|---:|---:|---:|---:|
| high | 5–31 | 47 | 21 | 14 | 0.7500 | 2.97e−7 |
| wide | 5–31 | 47 | 21 | 14 | 0.7500 | 2.57e−7 |
| wider | 5–31 | 48 | 22 | 14 | 0.7501 | 2.47e−7 |
| wide | 5–51 | 120 | 38 | 30 | 0.6462 | 9.21e−7 |
| wider | 5–51 | 119 | 37 | 30 | 0.6462 | 8.85e−7 |

Across all grids and bands, each tested time of 7, 8, 9, 10, 11, 12 and 15 gives the same classification as the earlier decay rule. At 6, fast terms still pass on the larger grids. The two wider grids agree on the 30 selected frequencies to within 0.0000031 Hz. Nothing in the selection reads numerical zero heights. It uses the geometry and clock already fitted to eight targets. The gate reweights modes by their decay rates and so is related to the previous selection. It gives no independent evidence of a physical correspondence or mathematical proof.

## Numerical cautions

Fast poles and their residues are highly sensitive to the discretization. In the high grid's 5–31 band there are 21 such poles with −Re(z) ≥ 1.5, alongside 12 weakly coupled poles and the 14 previously selected modes. If one first excludes the fast poles, the 12 weak modes have raw relative residues at most 2.44e−8 and the 14 at least 0.7507. That conditional comparison presupposes a decay cut.

The raw expansion is ill conditioned. The complete sum of residues at t = 0 should equal bᵀb yet fails by over 10⁸ in double precision. Large fast terms nearly cancel, and their individual values and counts should not be interpreted as physical resonances. In contrast, the complete sum of r exp(zt) at t = 10, 10.125 and 10.5 agrees with bᵀ exp(Lt)b to better than 1e−14 absolute on the saved runs. This checks all poles including real poles, both signs and out-of-band terms. It does not certify every computed residue. An additional check for 5 < Im(z) < 31 and −Re(z) < 1.5 uses the scalar transfer formula

    G(s) = Σ dⱼ² s / (s² + s + eⱼ),     T(s) = G(s) / (1 + G(s)).

Here eⱼ are the closed-system squared modal frequencies. At simple poles the scalar residue −1/G′(z) agrees with the eigenvector calculation to within 5e−12 absolute.

## Reproduce

In this directory with NumPy and SciPy installed, run

    python inspect_port.py
    python -m unittest test_port.py

The solver uses ../wave.py and ../results/locked.json. The three settings (H, nx, ny, edge, order) are high (9,18,68,43,10), wide (12,23,100,66,14) and wider (13,28,118,75,16). The output residues.csv includes the complex residues, absolute magnitudes, normalized fractions and flags. Wide and wider each appear for two overlapping bands, so filter by both grid and upper bound before counting. The output sensitivity.csv summarizes other gate times. The saved checks.txt contains the diagnostic printout. Different numerical libraries can shift the fast terms and the corresponding counts.
