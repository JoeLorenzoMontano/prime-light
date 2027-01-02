# Prime Light

Can a few ringing tones tell you the shape of the wall that produced them? Prime Light is an interactive exploration of Riemann zeros, waves and inverse geometry. It includes a static web lab, Python solvers, passive electrical circuit simulations and the data behind the plots.

**[Read the current findings and next experiments](PROGRESS.md)** · [Wall search](studies/shape-search/README.md) · [Wave speed and optics](studies/wave-speed/README.md) · [Three walls](studies/three-walls/README.md)

**[How far to the first prime pattern?](studies/triangles/first-hit/README.md)** · Lean verified ten distinct primes at a common starting point for each of the 10,996 eligible scales through 250,000. The typical distance remains conjectural. [Proof records](studies/triangles/lean/README.md) · [Test plan](studies/triangles/first-hit/validation/PLAN.md).

**[Explore the first-hit chart](studies/triangles/first-hit/validation/README.md)** · A forecast aimed at 50% reached ten primes on 1,136 of 2,304 new scales (49.31%). A separate two-prime study on 4,096 scales tested a correction for small grids. [Reproduce the searches](studies/triangles/first-hit/validation/README.md#reproduce).

**[Choose the scale first](primepaths.html#scales)** · All 2,556 eligible prime multipliers through 50,000 have starts giving ten distinct primes in two centered fivefold stretches. The [corrected search](studies/triangles/bridge/MINIMUM.md) reaches every scale by coordinate radius 390,866. [Why the type of stretch matters](studies/triangles/bridge/REVIEW.md). [Results](studies/triangles/bridge/README.md) · [Lean verification](studies/triangles/lean/RevisedTen.lean) · [Almost every scale](studies/triangles/bridge/TYPICAL.md).

**[Eighteen primes on a longer edge](primepaths.html)** · Three verified examples survive four fivefold stretches. The shortest-edge search now excludes smaller parents through 22.5 quadrillion. [Results and proofs](studies/triangles/paths/README.md) · [Exact route counts](studies/triangles/paths/TOTAL.md) · [Lean verification](studies/triangles/lean/Eighteen.lean).

**[Trace one prime back to its row](frequencies.html#row)** · We checked 25,422,712 grid primes through one billion. Two independent scans found 57 complete 5× rows. [Position test](studies/triangles/frequencies/RAYS.md) · [Upper bound for simultaneous primes](studies/triangles/frequencies/BOUND.md) · [Frequency comparison](studies/triangles/frequencies/README.md).

**[Which neighboring pair works?](center.html#choice)** · Try an off-center win, then explore the smallest starting pair for any three rounds. [Proof and search](studies/triangles/branches/README.md) · [Four-five exclusion](studies/triangles/branches/four/HUNT.md) · [Isolated primes](studies/triangles/branches/SCATTERED.md).

**[Follow the middle pair](center.html)** · Three fivefold stretches give 14 primes. A seven followed by a five works, and the opposite order always fails. [Examples, proof and open questions](studies/triangles/center/README.md) · [Three-seven search](studies/triangles/center/HUNT.md) · [Lean checks](studies/triangles/lean/Center.lean).

**[One step, twelve primes](expansion.html)** · Stretch two grid neighbors by five and seven. See all twelve primes, try a second pair that expands twice, and test the third round where every position fails. [Forward scan of 16,754,176 pairs](studies/triangles/expansion/README.md) · [Proofs and limits](studies/triangles/expansion/GEOMETRY.md) · [Fourteen-prime certificate](studies/triangles/expansion/verify_central.py).

**[Six in a line](occupancy.html)** · Six consecutive ordinary primes share a signed four-wave count. They reach the longest straight run and shortest six-point span for the shortest triangular-grid step. Explore a separate test through 100 trillion and see what happens when the grid shrinks by a factor of seven. [Research](studies/triangles/occupancy/README.md) · [Primality certificate](studies/triangles/occupancy/verify_six.py) · [Two scales](studies/triangles/occupancy/SCALE.md) · [Lean checks](studies/triangles/lean/README.md).

**[The +24 rule](angles.html)** · Follow prime points on a triangular grid. Test the next gap, explore 1,533 real attempts and compare shuffled angles with composite controls. [Held-out results](studies/triangles/angles/README.md) · [Geometry and limits](studies/triangles/angles/GEOMETRY.md) · [Lean verification](studies/triangles/lean/LatticeShells.lean).

**[A prime and its square](residues.html)** · Choose a prime, see its triangle and predict the signed wave count at its square. [All 483 squares checked](studies/triangles/trace/README.md) · [Matched primes and composites](studies/triangles/controls/README.md) · [Bound for every fixed phase period](studies/triangles/periods/UNIVERSAL.md) · [Lean cancellation proof](studies/triangles/lean/CANCELLATION.md).

**[Can four waves spot a prime?](triangles.html)** · A simulated ring starts with triangular frequencies and uses a classical counting identity to produce a divisor signal. Move the probes or change the phase pattern. [500,000 odd inputs](studies/triangles/README.md) · [The 81-mode pattern](studies/triangles/PERIODIC.md) · [Probe geometry](studies/triangles/GEOMETRY.md) · [Lean arithmetic](studies/triangles/lean/README.md).

**[The last reading](index.html)** · The new homepage lets you play through the 24,007 example, browse 5,020 runs of six evenly spaced primes, compare two counters and push a simulated reading to its first tie. The original [wave mixer](mixer.html) and earlier experiments remain available.

**[What makes two patterns indistinguishable?](studies/groups/PERIODS.md)** · An argument using periodic sequences classifies every ambiguity at the lengths of interest. For the 13 weights and 35 slots, keeping the remainder of each total on division by 17 suffices. Division by 18 can fail. [Sharp counter limits](studies/groups/COUNTERS.md) · [Lean 4 checks and scope](studies/groups/lean/README.md) · [Billion-start scan](studies/sixes/README.md).

**[What happens past 60,000?](studies/reach/README.md)** · A best fit using 15 weights recovered all 1,605 primes among 4,800 eligible numbers through 78,000 on two grids of the same simulation. The fit tolerated changes strictly below 0.09261777 to each archived total. This is a result about decoding an arithmetic spectrum. Priority for the new formulations remains unverified.

**[How many readings force a prime pattern?](studies/groups/UNIQUE.md)** · For our 13 weights, 23 exact overlapping totals always determine 35 prime indicators in steps of 60 above 7. With 22 totals a real example has two answers. In a separate simulation, grouping recovered all 2,812 primes from 30,001 to 60,000. [Try the example](groups.html#limit) · [Read the study](studies/groups/README.md) · [Review the asymptotic argument](studies/groups/ONESIDED.md).

**[Can two readings be wrong?](studies/echo/blind/README.md)** · A blind search found 6,147 reference zeros. Revised time settings increased the minimum distance between the filters’ own zeros by more than 66 times through height 6,500. In noisy tests, a simple check on the original settings could work as well with one mix as with two. [Explore the tradeoff](blind.html) · [Inspect the bound](studies/echo/blind/SEPARATION.md).

**[One pulse, five time scales](studies/echo/README.md)** · The way we combine readings can add zeros. For a symmetric source filter that cancels two background terms and adds no zeros anywhere on the closed strip, we derived a minimum of five time scales. Switching from three to five removed 310 edge crossings and kept 1,000 reference matches in simulation. [Try the single sensor](echo.html) · [Check the proof](studies/echo/PROOF.md).

**[One ring, many frequencies](studies/ring/README.md)** · A simulated continuous ring reproduced 11,476 crossings from eight families. A 60-position extension predicted where interference would hide a prime. In 12 fresh noisy simulations, tapering late samples reduced total classification errors through 10,000 from 137 to two. [Explore the ring](ring.html).

**[Shared tones and nearby primes](studies/lattice/README.md)** · Two grids shared the first 1,000 Riemann zero heights. The remaining tones exposed repeating signs. Combining eight sets of tones moved the first missed prime from 2,969 to 4,153 at equal tone count, with more errors overall through 10,000. [Explore the comparison](lattice.html).

**[Reflection study](studies/nulls/README.md)** · A low-band phase estimate set one parameter for a curved wave simulation. Its first 1,000 deep reflection minima matched the first 1,000 reference heights. [Try the loss control](nulls.html) or inspect the [passive circuit](studies/nulls/gradient/README.md). These are simulations of a known scattering relationship. The unmodified lossless chamber reflects the entire wave.

**Eleven of twelve searches recovered a near-circular arc from eight tones** when we supplied the wave law and chose a family of resonances. Letting the wave speed vary revealed the main limitation. Seventeen different combinations of wall and speed fit those eight tones closely, then disagreed about the next six. All results are simulations.

![Eleven searches approach the same circular arc. The best fit is checked on 22 additional tones in a taller guide.](studies/shape-search/arc.png)

For the experiment in this chart, we set wave speed proportional to height. The extension uses an outlet at height 13. [Inspect all 30 predictions](studies/shape-search/open_search/results/extension.csv).

## Explore in a browser

For the interactive first-hit comparison, open [primepaths.html](primepaths.html#first-hit) in the extracted project and choose **First hits**. Use the buttons for two, six or ten primes and select a scale group.

[Download the repository](https://github.com/JoeLorenzoMontano/prime-light/archive/refs/heads/main.zip) and extract it, or clone it. From the project directory, start a local server.

```sh
python -m http.server 8000 --bind 127.0.0.1
```

Visit [the local lab](http://127.0.0.1:8000/). Try **Take reading 23** to resolve the opening example. For the original geometry study, open [the hidden radius](http://127.0.0.1:8000/shape.html). Choose **Fit the curve**, then **Reveal check**. Three tones determine the fit. The next three test it. The interface uses plain JavaScript, Canvas and precomputed data. It needs no build, account or external API.

| Experiment | What to try |
| --- | --- |
| [The last reading](index.html) | Compare periodic swaps, explore six-prime runs, change the rollover setting and test the measurement margin. |
| [Prime groups](groups.html) | Change one prime label, solve overlapping totals and see why the 23rd reading matters. |
| [Blind test](blind.html) | Change the agreement tolerance, noise model and sensor positions. |
| [Single sensor](echo.html) | Change sensor position, compare three and five time scales and test the size of a simulated ring. |
| [Ring lab](ring.html) | Compare two probe arrangements, explore a collision forecast and test noise controls. |
| [Prime patterns](lattice.html) | Inspect how the eight signs separate 419 and 421, why 4,153 is missed and how the comparison changes with frequency range. |
| [Reflection lab](nulls.html) | Browse 1,000 dips, hide the reference markers and change loss or the wall shape in a separate circuit model. |
| [Wave mixer](mixer.html) | Combine zero heights on a logarithmic axis, inspect prime powers and compare paths through a light-based model. |
| [Optical shell](shell.html) | Compare field cancellation under different conditions at the outer boundary. |
| [Ringdown](ringdown.html) | Change the arc radius and inspect how the selected damped resonances move. |
| [Inverse geometry](shape.html) | Recover a hidden curve, then fit the first four zero heights and check the next two. |
| [Shape search](search.html) | Replay 12 wall searches, compare a drum and a 3D cavity, then add noise to a simulated recording. |
| [Speed lab](laws.html) | Follow a pulse, compare 17 fits, move the outlet and explore a graded dielectric. |

## What the results mean

One model uses the even part of the modular surface, also called Artin’s billiard. The ideal scattering formula relates nontrivial zeta zeros to scattering poles. We chose a damped wave equation, a finite outlet and a clock to turn that relationship into a small circuit model. For a zero with coordinates β + iγ, the corresponding oscillation has scaled rate γ/2 and decay rate 1 − β/2. Setting the clock to 1 kHz gives about 7.067 kHz for the first target. That clock is a design choice.

The original inverse experiment searches a limited family of lower boundaries, y = √(R² − kx²), with fixed sides and a known wave law. Its synthetic data and search use different numerical resolutions of the same model. We assume the correct resonances have been identified. The [later studies](PROGRESS.md) relax the shape and speed assumptions and test that identification step.

| Numerical test | Result in the bundled data |
| --- | --- |
| Hidden circular radius, three rounded inputs | Fitted R ≈ 1.013397 for a target of 1.0134 |
| 100 synthetic shapes, four rounded inputs and no added noise | Median of the larger error on the two withheld tones ≈ 0.49 Hz |
| 42-branch ngspice pulse | Ten selected heights recovered with maximum absolute error below 0.000182 in doubled rate |
| 16-branch, 20 µs pulse with an extra 6.8 nF across C9 | Voltage fit reports six candidates. The component equations predict five in the same window. |

The last result is a useful failure case. Check the component model before trusting an extra peak. Circuit values come from the geometry. The reference heights informed design comparisons and scoring. The experiments are numerical demonstrations of known mathematics and exploratory models. No physical prototype has been measured. These results do not prove the Riemann hypothesis, identify a unique shape or establish a fundamental optical scale.

## Reproduce the experiments

Use Python 3.12 for the full suite. From the repository root, install the numerical dependencies and run the checks.

```sh
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python verify.py
```

In Windows PowerShell, activate the environment with `.\.venv\Scripts\Activate.ps1`. The checks use stored simulation traces and do not need a SPICE installation. The root command checks the links and downloads, compares both new interactive datasets with their source records, verifies archived results and runs 38 unit tests plus analytic checks. It does not repeat the optimization searches. Each study includes separate instructions for that.

For the new experiments, run the following additional checks from the repository root. The full scan recomputes the entire prime progression search. The Node.js check exercises the same solver that powers the interactive page. See [Lean setup and trust assumptions](studies/groups/lean/README.md) to verify the formal statements independently.

```sh
python -B studies/sixes/verify.py --full
python -B studies/groups/verify.py --full
node studies/reach/check_site.js
python -B studies/triangles/verify_periods.py --full
node studies/triangles/check_residues.js
```

| Study | Supporting material |
| --- | --- |
| Four-wave ring | [Geometry](studies/triangles/GEOMETRY.md) · [Phase limits](studies/triangles/periods/UNIVERSAL.md) · [Prime powers](studies/triangles/trace/README.md) |
| Periodic ambiguity | [Proof and count](studies/groups/PERIODS.md) · [Counter limits](studies/groups/COUNTERS.md) · [Lean](studies/groups/lean/README.md) |
| Six-prime runs | [Criterion and conditional predictions](studies/sixes/README.md) · [All examples](studies/sixes/runs.csv) |
| Wave fit to 78,000 | [Simulation and exact stability audit](studies/reach/README.md) · [Results](studies/reach/results.csv) |

| Study | Reproduction guide | Selected records |
| --- | --- | --- |
| Shared resonances and driven response | [Three walls](studies/three-walls/README.md) | [Frequencies](studies/three-walls/three_walls.csv) · [Tolerance trials](studies/three-walls/two_probes.csv) |
| Six adjustable wall heights | [Shape search](studies/shape-search/README.md) | [Locked fits](studies/shape-search/open_search/results/locked.json) · [Sensor results](search/microphone.csv) |
| Adjustable speed and shape | [Wave speed](studies/wave-speed/README.md) | [Fits](laws/features.csv) · [Outlet sweep](laws/sweep.csv) · [40 tones](studies/wave-speed/laws/beyond.csv) |
| Electromagnetic realization | [Optics](studies/wave-speed/optics/README.md) | [Material controls](studies/wave-speed/optics/metrics.csv) · [Power law](studies/wave-speed/optics/height_check.csv) |

### Earlier experiments

| Working directory | Command | Purpose |
| --- | --- | --- |
| `cusp/` | `python run_lab.py` | Recover frequencies from stored ngspice voltages. |
| `cusp/` | `python inverse.py` | Repeat the shape fits and seeded noise trials. Add `--regenerate` to rebuild the interpolation grid. |
| `cusp/` | `python spice_check.py` | Regenerate the original pulse traces using the ngspice shared library on Linux. |
| `bench/` | `python bench.py pilot pilot.csv` | Estimate the frequency and decay of the single-coil pilot. |
| `bench/` | `python bench.py full detuned.csv` | Run the detuned control and compare with `python poles.py branches.csv --extra-nf 6.8`. |
| `data/` | `python shell.py` | Run the spherical optical model. |

Regeneration scripts can overwrite data files. Use a working copy. The website reads snapshots, so changing a CSV alone does not refresh every plot. Keep the downloadable kits in separate folders. The original circuit kits use different pulse protocols and scripts.

See the [resonator methods](cusp/README.md), [bench instructions](bench/README.md), [one-coil diagram](edge/FirstPulse.pdf) and [inverse trial data](cusp/inverse-tests.csv). Check actual component losses before considering a build. The compact design gives branch 15 only about 0.084 Ω of total series resistance.

## References

- [Levitin and Strohmaier, *Computations of eigenvalues and resonances on perturbed hyperbolic surfaces with cusps*](https://eprints.whiterose.ac.uk/id/eprint/147183/1/LS-journal-v2.pdf), §7.4, especially equation 15.
- [Gordon, Webb and Wolpert, *One cannot hear the shape of a drum*](https://arxiv.org/abs/math/9207215), on nonuniqueness in a related spectral problem.
- [NIST Digital Library of Mathematical Functions, Riemann zeta function](https://dlmf.nist.gov/25.2).
- [mpmath zeta functions](https://mpmath.org/doc/current/functions/zeta.html), used to calculate numerical reference heights.
