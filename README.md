# Prime Light

Can a few ringing tones tell you the shape of the wall that produced them? Prime Light is an interactive exploration of Riemann zeros, waves and inverse geometry. It includes a static web lab, Python solvers, passive electrical circuit simulations and the data behind the plots.

**Start with the hidden radius.** Open [shape.html](shape.html) in a browser after downloading or cloning the repository. Choose **Fit the curve**, then **Reveal check**. Three tones determine the fit. The next three test it.

## Explore in a browser

Open `index.html` locally or serve the repository from a terminal.

```sh
python -m http.server 8000 --bind 127.0.0.1
```

Visit [the local lab](http://127.0.0.1:8000/). The interface uses plain JavaScript, Canvas and precomputed data. It needs no build, account or external API.

| Experiment | What to try |
| --- | --- |
| [Wave mixer](index.html) | Combine zero heights on a logarithmic axis, inspect prime powers and compare paths through a light-based model. |
| [Optical shell](shell.html) | Compare field cancellation under different conditions at the outer boundary. |
| [Ringdown](ringdown.html) | Change the arc radius and inspect how the selected damped resonances move. |
| [Inverse geometry](shape.html) | Recover a hidden curve, then fit the first four zero heights and check the next two. |

## What the results mean

One model uses the even part of the modular surface, also called Artin’s billiard. The ideal scattering formula relates nontrivial zeta zeros to scattering poles. We chose a damped wave equation, a finite outlet and a clock to turn that relationship into a small circuit model. For a zero with coordinates β + iγ, the corresponding oscillation has scaled rate γ/2 and decay rate 1 − β/2. Setting the clock to 1 kHz gives about 7.067 kHz for the first target. That clock is a design choice.

The inverse experiment searches a limited family of lower boundaries, y = √(R² − kx²), with fixed sides and a known wave law. Its synthetic data and search use different numerical resolutions of the same model. We assume the correct resonances have been identified. Other shapes can produce the same set of frequencies.

| Numerical test | Result in the bundled data |
| --- | --- |
| Hidden circular radius, three rounded inputs | Fitted R ≈ 1.013397 for a target of 1.0134 |
| 100 synthetic shapes, four rounded inputs and no added noise | Median of the larger error on the two withheld tones ≈ 0.49 Hz |
| 42-branch ngspice pulse | Ten selected heights recovered with maximum absolute error below 0.000182 in doubled rate |
| 16-branch, 20 µs pulse with an extra 6.8 nF across C9 | Voltage fit reports six candidates. The component equations predict five in the same window. |

The last result is a useful failure case. Check the component model before trusting an extra peak. Circuit values come from the geometry. The reference heights informed design comparisons and scoring. The experiments are numerical demonstrations of known mathematics and exploratory models. No physical prototype has been measured. These results do not prove the Riemann hypothesis, identify a unique shape or establish a fundamental optical scale.

## Reproduce the experiments

Use Python 3.11 or 3.12 in a virtual environment. From the repository root, install the numerical dependencies and run the checks.

```sh
python -m venv .venv
source .venv/bin/activate
python -m pip install -r cusp/requirements.txt
python verify.py
```

In Windows PowerShell, activate the environment with `.\.venv\Scripts\Activate.ps1`. The checks use stored simulation traces and do not need a SPICE installation.

| Working directory | Command | Purpose |
| --- | --- | --- |
| `cusp/` | `python run_lab.py` | Recover frequencies from stored ngspice voltages. |
| `cusp/` | `python inverse.py` | Repeat the shape fits and seeded noise trials. Add `--regenerate` to rebuild the interpolation grid. |
| `cusp/` | `python spice_check.py` | Regenerate the original pulse traces using the ngspice shared library on Linux. |
| `bench/` | `python bench.py pilot pilot.csv` | Estimate the frequency and decay of the single-coil pilot. |
| `bench/` | `python bench.py full detuned.csv` | Run the detuned control and compare with `python poles.py branches.csv --extra-nf 6.8`. |
| `data/` | `python shell.py` | Run the spherical optical model. |

Regeneration scripts overwrite their corresponding data files. Use a working copy. The website reads snapshots, so changing a CSV alone does not refresh every plot. Keep the two downloadable kits in separate folders as they have different pulse protocols and scripts.

See the [resonator methods](cusp/README.md), [bench instructions](bench/README.md), [one-coil diagram](edge/FirstPulse.pdf) and [inverse trial data](cusp/inverse-tests.csv). Check actual component losses before considering a build. The compact design gives branch 15 only about 0.084 Ω of total series resistance.

## References

- [Levitin and Strohmaier, *Computations of eigenvalues and resonances on perturbed hyperbolic surfaces with cusps*](https://eprints.whiterose.ac.uk/id/eprint/147183/1/LS-journal-v2.pdf), §7.4, especially equation 15.
- [Gordon, Webb and Wolpert, *One cannot hear the shape of a drum*](https://arxiv.org/abs/math/9207215), on nonuniqueness in a related spectral problem.
- [NIST Digital Library of Mathematical Functions, Riemann zeta function](https://dlmf.nist.gov/25.2).
- [mpmath zeta functions](https://mpmath.org/doc/current/functions/zeta.html), used to calculate numerical reference heights.
