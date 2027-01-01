# Constant-speed control

What happens if the guide has the same shaped floor but waves travel at unit speed everywhere? The low resonances bunch together. For the best six-coefficient floor, mode 8 is only 1.942 times mode 1. The target is 3.065. Changing the clock cannot change this ratio. A mathematical bound in [FLAT.md](FLAT.md) rules out an exact match for **every flat floor** in the permitted range. For curved floors the evidence is numerical.

| Floor | Training RMS, Hz | Held-out RMS, Hz | Mode 8 / 1 |
| --- | ---: | ---: | ---: |
| Flat at 1 | 1,880.67 | 2,644.08 | 1.806 |
| Flat at 1.1608, best grid point | 1,637.93 | 1,878.97 | 1.912 |
| Degree-five interpolant of the circular arc | 1,860.95 | 2,581.65 | 1.813 |
| Best adjustable floor | 1,540.89 | 1,916.13 | 1.942 |

All six held-out predictions of the best adjustable floor undershoot. The ordered errors in Hz are −1961.80, −1505.78, −1776.69, −2203.19, −2310.11 and −1601.87. The flat grid winner has a slightly smaller held-out error. This small sample cannot identify a unique speed law or establish a general impossibility for constant-speed resonators.

## Reproduce

Run these commands from this directory, with Python 3, NumPy and SciPy installed. Each computation uses one BLAS thread.

```sh
python -m unittest -v
python experiment.py train
python experiment.py score
```

The first stage reads only train.txt. It writes search.csv and locked.json. The second stage uses the saved floor and clock, reads test.txt and outputs predictions.csv, scores.json and modes.csv. The target files replicate the parent experiment's first eight and next six positive zero heights multiplied by 500 Hz. This factor is a unit convention.

The same gate is used throughout. Sort poles by increasing imaginary part and retain every pole with imaginary part above 5 and decay strictly between 0.6 and 1.5. Use the first eight retained frequencies x to fit the single multiplier (x·y)/(x·x). Keep the next six in order. No offsets or skipped accepted poles are allowed. All 704 distinct profiles had at least 14 accepted poles below 96% of the coarse reduction edge. Only eight are needed during training.

The training search starts from 384 Latin hypercube samples of six quintic Bernstein heights in [0.55,1.4]. For four decreasing perturbation sizes, sample eight neighbors of each of the ten leading profiles, clipping to the box. Refine the top 30, then 8, then 3 profiles. The 41 repeat evaluations are recorded separately. The chosen profile's largest frequency shift over 14 poles at a further resolution increase is 0.0068 Hz. This estimates numerical stability for that profile, without certifying the global optimum or ranking. The independent flat control scans 8,501 heights spaced 0.0001 apart using the exact separated equation, solved numerically. Selection changes discontinuously when a pole crosses a gate.

## Model and implementation

The scalar field satisfies u_tt + u_t = Δu on 0 < x < 0.5 and b(x) < y < 6, with reflecting bottom and sides. At the top only a spatially constant trace is allowed. Its integrated normal flux plus 0.5 times its time derivative is zero. The coefficient 0.5 is the width divided by speed. This finite top is part of the control. The result is conditional on its height and the imposed load.

The discretization uses two conforming polynomial elements joined at y = 1.8. A vertical coordinate h maps the lower strip via y = b + (1.8 − b)h. The upper strip is rectangular. The join uses a shared polynomial trace. Horizontal Legendre polynomials and vertical Legendre differences give a single free top coefficient. The weak-form matrices are stiffness K and mass M. After M-normalized diagonalization, the damped pencil is z²I + z(I + ddᵀ) + diag(λ), where d contains the top traces scaled by the square root of 0.5. Positive quadrature in reciprocal eigenvalues compresses the high tail following the parent open-guide method. Each resolution tuple gives the lower horizontal degree m, lower vertical degree n, reduction edge and tail quadrature order. The upper degrees are min(m, 4 + floor(m/6)) and 3n.

The tests check strict gating, energy matrices and area, reflected geometry, reduced versus full poles, and all 14 accepted flat modes at three heights against the separated equation. The raw refined spectrum near the acceptance window, including rejected modes, appears in modes.csv.
