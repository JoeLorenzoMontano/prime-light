# Prime Light | Ringdown lab

## Quick check on a development machine

Extract this kit in a fresh folder. Run the commands from that folder using Python 3.11 or 3.12 with a virtual environment. On Windows the Python executable inside the environment is .venv\Scripts\python.exe. On Linux and macOS use .venv/bin/python.

```sh
python -m venv .venv
```

After activating the environment, run

```sh
python -m pip install -r requirements.txt
python run_lab.py
python run_lab.py --trials 300 --workers 4
```

The first check recovers damped frequencies from the bundled ngspice voltages. It does not need SPICE installed. The second simulates 300 fresh draws of the compact 16-branch circuit using the exact smooth pulse, with independent uniform ±0.1% variation on every component and the load, and white Gaussian voltage noise at 0.01% of the sampled peak. It writes local_batch.csv. Our check produced 231 successes out of 300. --noise and --tolerance take fractions. --trials 2000 --workers 8 scales up on a workstation. Runs use separate deterministic seeds per trial and keep all data local. No account or cloud access is required.

To evaluate an external recording of the compact smooth pulse, use `python run_lab.py --trace my.csv`. The file needs one header and two numeric columns in seconds and volts, no duplicate timestamps. Align t=0 to drive onset, span at least 1.904 ms and sample at 1 MS/s or faster for a first test. The routine resamples at 0.04/(2π × 1000) seconds and fits the late segment. It assumes a clean zero baseline and accurate clock. This is a numerical experiment, not a calibrated instrument.

## What the device represents

On a two-dimensional domain with 0 ≤ x ≤ 1/2 and sqrt(R²−x²) ≤ y ≤ H, the wave obeys

    u_tt + u_t = y² (u_xx + u_yy)

Time here is dimensionless. The base and sides are reflecting. The upper boundary represents radiation to a cusp. Normalizing the loss rate to one permits an outgoing plane wave in log height for the horizontally constant channel. With exp(z t), the spectral parameter is s=1+z and the outgoing field goes as y^(−z). The load condition at the top is H u_y + u_t=0 for this channel. A finite spectral approximation enforces constant displacement at the top. The independent mesh applies a local load at every top node instead. Both approximate the full cusp.

The energy is half the integral of |grad u|²+u_t²/y². Its derivative is minus the integral of u_t²/y² and minus the top integral of u_t²/H. The idealization therefore needs no active gain.

For R=1 the known modular scattering formula gives poles s=ρ/2 for nontrivial zeta zeros ρ. A critical-line zero of height γ corresponds to z=−3/4+iγ/2. There are also other modes. Only the selected damped family is compared. These are lossy open-system poles. The exercise does not identify a self-adjoint system whose complete spectrum consists of the zero heights. It does not establish priority, manufacturability or a new theorem.

## Reproduce the calculation

Regenerate files in a copy of this folder. The commands replace CSV and netlist files of the same names. Run in this order.

```sh
python resonator.py
python network.py
python bench.py
python compact.py
python pulse.py
python audit.py
python variations.py
python passive_mesh.py
```

- resonator.py uses Gauss quadrature and Legendre bases in x and normalized log height. It also has a direct complex boundary residual. Its default driver lists the full in-band damped eigenvalues including unwanted fast modes. For higher order use `python resonator.py 1 8 15 62`.
- network.py diagonalizes the closed operator. Each nonnegative weight w at the common port gives w z/(z²+z+e). This is the admittance of a series branch with R=L=1/w and C=w/e in normalized units. The rigid mode uses just R and L. All branches connect in parallel to the shared resistor. We keep low modes coupled to the port. For the rest, we compress the positive distribution of inverse eigenvalues using quadrature. This gives a small positive network. The input contains geometry and design settings only. Resonances come from the combined circuit.
- bench.py compares 42-branch poles and estimates from 500 ideal impulse-response samples, then tests part tolerances. The matrix pencil uses samples 150 onward, rank 32, width 100. The retained band is angular rates 5–26 and decay 0–1.5. poles.csv includes all 83 poles. Rates are doubled for comparison. The main design H=8, orders 15 and 62, cutoff 32, six tail terms, weight floor 1e-9.
- compact.py builds 16 branches with H=3.4, orders 12 and 38, cutoff 17, four tail terms, weight floor 1e-4. The comparison band is 5–16 with decay 0–1.5. The compact model focuses on the first four. It was chosen after comparing neighboring designs.
- pulse.py uses 300 samples at spacing 0.04 and a sine-squared pulse of duration 0.32, with a rank-16, width-80 pencil on samples 80–299. short-noise.csv gives the 200-trial experiments per setting using a separate seed from run_lab.py. Pulse analysis settings and the circuit window were explored before reporting scores. One-to-one matches use ±0.05 in doubled rate. We require the expected count and no extras for a perfect trial.
- audit.py independently reconstructs the circuit from component values in the rectangular-pulse netlists. It checks the normalized impulse waveform with energy coordinates and tests numerical noise on the 42-branch late trace.
- variations.py repeats nine radii and a higher-order configuration with H=11, orders 22 and 89, cutoff 47 and ten tail terms. extended.csv reports the 73-branch calculation for rates 5–40 and decay 0.6–1.5. The latter check uses eigenvalues directly. shapes.csv contains all in-band coupled poles with decay below 1.5 for the radius scan. Selected modes have decay above 0.6. The grid values in runs.js are only for drawing.
- passive_mesh.py uses a separate positive mesh of local inductors, capacitors and shunt resistors. It targets a limited band with a sparse solver. The largest run has 25,025 nodes. Set OPENBLAS_NUM_THREADS=1 before running it for predictable resource use.

## SPICE

We ran all three decks in libngspice 44.2. The shared library warned that the default spinit file was absent. All decks use built-in linear elements, reached 3.2 ms and returned voltages. Run `python spice_check.py` on Linux with libngspice installed for a fresh check. The driver uses one process per deck. The files named *-spice.csv are cubic-interpolated samples of V(out) in volts. The files named *-extracted.csv give the corresponding fitted frequencies and errors. You can also open smooth.cir, compact-modular.cir and modular.cir in a compatible SPICE tool and inspect V(out). The finite rectangular pulse starts at 1 µs. The smooth pulse approximates a sine-squared current with 128 linear segments. No source contains a reference height.

The netlists encode ideal values. In the 16-branch version one branch needs a total series resistance of about 0.084 Ω, including the inductor winding. Ordinary component losses, stray capacitance, mutual coupling, PCB layout, temperature and ADC limitations can dominate. This is a simulator deck, not a validated production bill of materials.

## Sources

- Levitin and Strohmaier, section 7.4, Artin’s billiard and radius deformations. https://eprints.whiterose.ac.uk/id/eprint/147183/1/LS-journal-v2.pdf
- Borthwick, Spectral Theory on Hyperbolic Surfaces. https://math.dartmouth.edu/~specgeom/Borthwick_slides.pdf
- Experimental precedent for hyperbolic circuits with a different geometry. https://www.nature.com/articles/s41467-022-32042-4
