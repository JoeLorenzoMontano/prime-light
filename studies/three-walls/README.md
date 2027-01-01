# Three walls, one shared family

Can we identify the shape of a resonator by listening to its Riemann resonances? Three known circular walls share that entire family of poles. Extra resonances distinguish the three models, but small changes in radius frequently fool a two-frequency test. All results below are simulations.

## Reproduce the study

Run from the repository root. Choose a fresh output directory for each new run. The three tests check the stored data against analytic frequencies and counts and recompute the nominal probe responses.

```sh
python -m pip install -r cusp/requirements.txt
cd studies/three-walls
python -m unittest -v test_three_walls
python three_walls.py --out repeat
```

The run creates fresh copies of both CSV files under `repeat/`. Floating-point results may vary across platforms. To plot the new run, install Matplotlib and run `python ../figure.py` from `repeat/`. This writes `three-walls.png`.

## Why the six common tones agree

[Levitin and Strohmaier, §7.4, equations 13–15](https://eprints.whiterose.ac.uk/id/eprint/147183/1/LS-journal-v2.pdf) give the scattering coefficients for radii $1/\sqrt q$ with $q=1,2,3$. The coefficient for radius 1 contains $\Lambda(2s-1)/\Lambda(2s)$. For the two smaller radii, multiply it by

$$
\frac{1+q^{1-s}}{1+q^s}.
$$

This factor has no poles or zeros in $0 < \mathrm{Re}(s) < 1/2$. The poles from the nontrivial zeta zeros therefore survive, including their decay rates. This explains the shared family for these special walls. There is no inference here about the location of all zeta zeros.

The modeled field evolves as $\exp((s-1)\tau)$, with $\tau=2\pi\cdot1000\,t$ for time in seconds. The kHz scale is arbitrary. For a zero $1/2+i\gamma$, the associated pole has frequency $\gamma/2$ kHz and dimensionless decay 0.75. Extra poles have frequency $(2j+1)\pi/\log q$ kHz and decay 1, starting at $j=0$ for positive frequencies.

| Base radius | Common tones | Extra tones in the selected band (kHz) |
| --- | ---: | --- |
| 1 | 6 | None |
| 1/√2 | 6 | 4.532360, 13.597080 |
| 1/√3 | 6 | 2.859601, 8.578803, 14.298004 |

[Free modes](three_walls.csv) use a reflecting base and sides, outlet height 6, cutoff 29 and eight tail terms. We keep frequencies between 2 and 19.5 kHz with decay between 0.6 and 1.5. The first six zero heights from mpmath serve only as references. Each has a distinct nearest computed mode for each wall. The worst mismatch across all three walls falls from 109.665 Hz at basis orders 12 × 48 to 0.327 Hz at 18 × 64 and under 0.000172 Hz at 24 × 75. This estimates numerical agreement in a selected band. It gives no physical accuracy guarantee.

## What two probes can resolve

The extra factor also vanishes at $s=1+i(2j+1)\pi/\log q$. This predicts a null in the reflected wave at a different complex point from the free pole. We reconstruct the reflection from complex impedance, assuming a calibrated clock and nominal termination. Raw voltage need not vanish.

[Probe results](two_probes.csv) use a separate low-frequency approximation with outlet height 3.6, basis orders 17 × 38, cutoff 11.5, four tail terms and 11, 14 or 15 branches for the nominal walls. Let x and y be reflection magnitudes at 2.859601 and 4.532360 kHz. We chose thresholds after inspecting nominal responses. Both above 0.20 gives label 1. For label 2 we require x > 0.07 and y < 0.04. Label 3 reverses these conditions. The rule rejects all remaining cases.

Each condition uses 2,000 component draws (seed 63902 for the full run). We vary each resistance, inductance, capacitance and common load independently and uniformly within tolerance. Each reading includes independent uniform gain and phase errors of ±0.5% and ±0.5° plus Gaussian noise of standard deviation 0.001 per normalized quadrature.

| Cases | ±1% component tolerance | ±5% component tolerance |
| --- | ---: | ---: |
| Nominal walls assigned the correct label | 6,000 / 6,000 | 4,026 / 6,000 |
| Control with q = 2.5 rejected | 2,000 / 2,000 | 1,808 / 2,000 |
| Radius shifted by ±1% still assigned the original label | 11,948 / 12,000 | 7,936 / 12,000 |

The last row counts false acceptances if exact geometry is the goal. These simulations omit stray coupling, temperature drift and systematic calibration errors. A stronger test would freeze the rule, generate unseen deformations with an independent solver and compare two probes with a frequency sweep or a second spatial pickup.
