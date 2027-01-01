# Can reflection phases reveal the depth as well as the pitch?

The ideal modular chamber returns a wave of unit magnitude along the real measurement axis. Its phase varies. We used those phase measurements to estimate **where the reflected amplitude vanishes in a complex frequency plane**. The search lets both coordinates vary.

On the fine grid the first fit produced 646 candidates. Among them, 640 matched the reference and six were spurious. Keeping only candidates supported by a second local fit yielded all 640 reference points with no extras. The largest complex distance was 1.48 × 10⁻⁹ or less. All retained depths were within 1.28 × 10⁻⁹ of 0.5. These are numerical estimates from a model chosen for its established connection with the zeta function. None of the measured real-axis magnitudes vanishes.

## How the search works

1. The fine Horizon simulation provides 4,001 phases of the reflected constant mode for real t from 0 to 1,000 at step 0.25. The modular wave solver includes no list of primes or zeros. The sector is even with reflecting lower arc, paired vertical sides and an infinite cusp.
2. For each width-two tile in 10 ≤ Re t < 990, fit a complex polynomial P locally. Approximate the reflection by R(t) = P(t) / conjugate(P(conjugate(t))). This makes |R| = 1 on the real axis. For measured phase θ the imaginary part of P(t) exp(−iθ/2) should vanish. We minimize this residual by a real singular value decomposition in a discretely orthogonalized Chebyshev basis. A phase wrap changes the sign of an equation and leaves the fit unchanged.
3. Keep every numerator root over its central tile with −0.90 ≤ Im t < −0.13. The first fit uses degree 20 within radius 7. The second uses degree 18 within radius 6.5. We flag mutual nearest neighbors within 0.01 in complex distance and keep the first fit's coordinates. Both fits share data. They are a consistency check.
4. Only the scoring code loads reference heights. The known modular scattering identity uses s = ½ + it/2 and S(s) = Λ(2s−1)/Λ(2s), where Λ is the completed zeta function. For a critical-line zero ½+iγ, the expected position is t = γ−i/2. The depth 0.5 was absent from the fit and selection rules. The expected region motivated the search strip. We count one-to-one matches within complex distance 0.01.

The settings are exploratory. We looked at several polynomial degrees, saw the apparent depth cluster and added the agreement check before scoring. The current experiment reuses earlier simulations and previously studied heights. No proof, unique physical mechanism, observed energy absorption or priority claim follows from it. The analytic continuation is a numerical inference from finite data, sensitive to model assumptions and errors.

## What can go wrong?

| Test | Raw matches / candidates | Agreed matches / candidates | Targets |
|---|---:|---:|---:|
| Fine phases | 640 / 646 | 640 / 640 | 640 |
| Every other sample | 472 / 641 | 386 / 386 | 640 |
| Phase noise of 10⁻⁷ radians | 640 / 643 | 640 / 640 | 640 |
| Phase noise of 10⁻⁵ radians | 640 / 641 | 640 / 640 | 640 |
| Phase noise of 10⁻³ radians | 612 / 651 | 554 / 555 | 640 |
| Add 16 synthetic complex zeros | 656 / 662 | 656 / 656 | 656 |

Decimation leaves too few samples for the original fit, so we reduced the degrees to 13 and 12. The noise rows use the same Gaussian draw scaled to each stated standard deviation. The agreement test sacrifices recall to reject spurious points.

A separate check used 12 fresh draws of 10⁻³ radian noise with the same chamber and frozen fits. Across 7,680 target opportunities, the primary fit located 7,322 and returned 404 extra candidates. Requiring agreement located 6,772 and returned 36 extras. Precision rose from 94.77% to 99.47%, while recall fell from 95.34% to 88.18%. See `repeats.csv` for every draw. The variation is across simulated noise only.

A post hoc check found a nearby fitted pole for each of the six rejected clean candidates. Their distances were at most 2.52 × 10⁻¹¹, indicating nearly cancelling factors. For the 640 accepted roots the nearest pole of the same fit was at least 0.2917 away. The fitted polynomial can be nearly rank-deficient. Tiny changes in numerical libraries may move or change the number of spurious candidates.

As a control, we multiplied the clean return by 16 unit-modulus factors (t−w)/(t−conjugate(w)), with Re w = 36.25 + 61j and Im w = −(0.21 + 0.04j) for j from 0 through 15. The algorithm recovered all 16 added depths spanning 0.21–0.81 together with the originals. Maximum complex error over all 656 was below 2.67 × 10⁻⁷. This checks that the procedure can recover other depths.

## Reproduction

Use Python 3.12, NumPy 2.3.5 and SciPy 1.17.0 in this directory. The archived data are ready for the first command. Later commands regenerate the outputs in place.

```sh
export OPENBLAS_NUM_THREADS=1
python -B verify.py
python -B infer.py
python -B diagnose.py
python -B score.py
python -B repeats.py
python -B verify.py
```

- `angles.txt` stores the phase in radians from the original fine Horizon sweep. To regenerate it from the wall and wave equation, run `python -B chamber.py`. This writes `regenerated.txt` and reports the complex difference from the bundled input. Use a separate working copy to replace `angles.txt` with that result.
- `make_reference.py` independently generates `reference.csv` by Euler–Maclaurin evaluation and bisection of Hardy Z. It is used only for comparison.
- The per-test CSVs list the first fit's coordinates, agreement flag and distance to the nearest second-fit point. `runs.csv` gives fit counts, `summary.csv` gives scores, and `pole_check.csv` follows the row order of `fine.csv`.
- See [Levitin and Strohmaier, §7.3, Eq. 12](https://eprints.whiterose.ac.uk/id/eprint/147183/1/LS-journal-v2.pdf) for the known modular scattering identity.
