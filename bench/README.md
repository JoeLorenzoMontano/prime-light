# Prime Light / First pulse and inverse shape kit

What can a short burst of voltage tell us about the shape of the mathematical resonator? Two separate tests help answer this. First, the bench test checks what frequencies and decays a circuit can reproduce. Second, a numerical inverse problem asks which shape could have produced a set of tones. The shape is encoded in the circuit values. Moving the components into an arc on a board does not create this geometry.

All results here are simulations. The compact four-tone hardware design has not been built. It is a demanding engineering target. Use the inexpensive one-coil pilot first. See [FirstPulse.pdf](../edge/FirstPulse.pdf) for the wiring. No Azure account, hardware or instrument drivers are needed to try the simulated traces.

## Run from the extracted folder

Run the following commands from the bench directory in a checkout. Use a Python 3.11 or 3.12 virtual environment. Activate it and run

```
python -m pip install -r ../cusp/requirements.txt
python bench.py baseline baseline.csv
python bench.py pilot pilot.csv
python bench.py pilot double.csv
python bench.py full full.csv
python poles.py branches.csv
python bench.py full detuned.csv
python poles.py branches.csv --extra-nf 6.8
```

The bundled CSV traces are simulations. Each matching .cir file can be run in ngspice. We ran the five decks with libngspice 44.2 using built-in linear elements. The simulator warned about a missing spinit file. All runs reached 2.55 ms. We interpolated V(out) onto a 1 MS/s time grid by cubic spline and subtracted 50.05 µs from simulator time to center the rising edge at zero. The input is a 20 µs pulse between half-height crossings. Use the new bench script for these captures. The earlier smooth drive in the ringdown lab is a different experiment.

## Measure in three stages

1. With the external 60 Ω feed and 11 Ω shunt but no resonator, expect a 100 mV plateau. Confirm the generator's actual internal resistance is 50 Ω, DC coupled, with the open-circuit pulse calibrated to 0 to 1.10 V. Keep the output enabled at zero after the pulse. The load seen by the resonator is 110 Ω in parallel with 11 Ω, or 10 Ω before probe loading. The scope is modeled as 1 MΩ in parallel with 20 pF. Use only the separate passive circuit with both instruments sharing grounded common. No separate supply. Turn off the drive when changing wiring.
2. Place the single series pilot branch across OUT and common. Expected ideal tone 15.836 kHz. Double the capacitance to test for 11.141 kHz. Estimate the excess loss with the measured inductance, e.g. python bench.py pilot capture.csv --mh 1.02. With 10 Ω external branch resistance and 10 Ω effective drive resistance, extra series loss is roughly 2L/decay_time minus 20 Ω. The 100 µs pilot decay is an ideal value. A real coil often shortens it. Check for clipping, reproducibility and baseline artifacts. The pilot has no zeta target.
3. Before assembling the 16-branch circuit, duplicate branches.csv and enter measured values, including the coil, capacitor and wiring losses in each total series resistance. Branch 0 uses no capacitor. The other 15 branches are series RLC chains. Connect all 16 chains across OUT and common in parallel, removing the pilot entirely and keeping the feed and shunt. Check full.cir for node order. Branch 15 allows only 0.08393 Ω TOTAL. If the coil and leads alone exceed the budget, there is no positive resistor that can fix that. Model the actual losses first, including AC resistance at the frequencies of interest. Check impedances over the band, minimize mutual coupling, and include stray reactance in a fuller model if significant. Do not tune individual parts to force agreement with zero heights.

Run python poles.py measured.csv before judging a real trace. Adjust --source, --series, --shunt and --scope in ohms or --pf in pF for the instrument model. This solver predicts complex frequencies from component values. It neglects mutual coupling, nonlinearities, frequency dependence and other parasitics. Its asterisks denote the fixed selection window.

## Analyze a scope export

Export a uniformly sampled, DC-coupled CSV with one header and two plain numeric columns, time in seconds and signal in volts. Align t=0 with the generator rising edge at half height. Include at least 20 µs before and 2.1 ms after this point. Sample at 1 MS/s or above with suitable analog bandwidth limiting. Keep the same settings for the control. Record repeat shots, compare individual traces first, then average aligned shots if noise masks the late waveform. Retain the raw traces. Look for baseline drift. Do not silently remove extra lines. A good fit needs repeatable readings and agreement with the as-built predictions, not just a few numbers near the targets.

```
python bench.py pilot capture.csv
python bench.py full capture.csv
```

The pilot fit uses a damped sinusoid plus offset over 25–500 µs. The full fit filters at 48 kHz with a fifth-order Butterworth filter forward and backward, resamples at 2π × 1000 / 0.04 samples/s, and uses a matrix pencil of rank 16 and width 80 on samples 80 to 299 (0.509 to 1.904 ms). Selected modes have frequency 5–16 kHz and dimensionless decay 0 to 1.5, excluding the endpoints for decay. The frequency screen requires exactly four in order, each within 25 Hz of the reference. This tolerance is an exploratory choice and does not establish significance. Small residuals on simulated data are not a hardware accuracy claim.

For a control, add 6.8 nF across C9 only. The same fit returns six candidates while the separate component solver predicts five selected poles. This mismatch exposes a limitation of the short-record estimator. It cannot be relied upon to count arbitrary modes. A real measurement calls for independent impedance or frequency-response measurements and stability across different fit windows. The full nominal trace has about 1.18 mV peak remaining in the analysis window. Noise can strongly affect the estimates.

## Infer a curve in simulation

```
cd ../cusp
python inverse.py
```

The command reads the stored grid and runs 100 simulated geometries at each noise level. It rewrites inverse-tests.csv, so run from a working copy. Use python inverse.py --regenerate to rebuild the 13 by 13 grid as well. The inverse script uses the accompanying network.py and resonator.py. The six observations are selected mathematical resonances, not unprocessed audio or the four-tone bench estimates. The boundary is y = sqrt(R² - k x²) between x = 0 and 0.5. Only k = 1 gives a circular arc of radius R. The general R is the height at x = 0. Shape and time calibration can trade off. The web version uses local cubic interpolation, the Python version uses spline interpolation. Methods and limitations appear on the interactive page.

## Sources

- Original geometry and scattering equation (15), Levitin and Strohmaier, section 7.4. https://eprints.whiterose.ac.uk/id/eprint/147183/1/LS-journal-v2.pdf
- Non-uniqueness for planar drums, Gordon, Webb and Wolpert. https://arxiv.org/abs/math/9207215
- Function generator amplitude and termination. https://helpfiles.keysight.com/Standalone_BenchVueSoftware_PW_HelpFiles/PWFGApp/Content/Configure%20Waveforms/Waveform%20Configuration/Output%20Load%20Termination.htm
- Probe grounding. https://download.tek.com/document/02_ABCs-of-Probes-Primer.pdf
- Coil losses and test frequency. https://www.coilcraft.com/en-us/resources/application-notes/testing-inductors-at-application-frequencies/
- RLC transients. https://courses.physics.illinois.edu/phys401/sp2012/Files/RLC/E5_TransientsInRLC_20120125_v2.pdf
