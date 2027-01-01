# Prime powers in a grid of visible directions

Stand at the origin of a square grid. In column n, look at the points (n,1) through (n,n). Count a point only if no nearer grid point blocks the view. The resulting count V(n) is Euler’s totient φ(n). For example, only rows 1 and 5 are visible in column 6. Rows 2, 3, 4 and 6 lie behind nearer points with the same slopes.

A multiplicative logarithm of those counts recovers the prime-power pattern exactly. All 999 columns from 2 through 1,000 matched independent arithmetic labels, with 168 primes, 25 higher prime powers and 806 mixed composites. This is a finite demonstration of known arithmetic. The grid, the integer column labels and the choice of logarithm all carry structure. No physical measurement, new prime law or proof of the Riemann hypothesis follows.

## How the readout works

Start with the slopes 0/1 and 1/1. Insert (a+c)/(b+d) between neighboring slopes a/b and c/d until denominators would exceed 1,000. This part of the Stern–Brocot tree lists every reduced slope in the interval once. Include 1/1 and exclude 0/1. The generator counts by denominator without using prime labels or zero heights.

Form A by setting V(1) to zero and keeping all later counts. Multiply sequences by Dirichlet convolution, so the coefficient at n sums over ordered pairs of indices whose product equals n. Compute the coefficients of

    L = A − (A*A)/2 + (A*A*A)/3 − …
    score(n) = L(n)/(n−1).

The j-th power starts at 2ʲ, so a finite number of terms suffices. Fractions are exact. This logarithm acts on the whole sequence, unlike taking the ordinary logarithm of each count.

| Column | Visible | Calculation of L | Score |
|---|---:|---|---:|
| 3 | 2 | 2 | 1 |
| 4 | 2 | 2 − 1²/2 | ½ |
| 6 | 2 | 2 − (1×2 + 2×1)/2 | 0 |
| 9 | 6 | 6 − 2²/2 | ½ |
| 11 | 10 | 10 | 1 |

## Why this also occurs in the modular chamber

For Re u > 2, the series F(u) = Σ V(n)n⁻ᵘ equals ζ(u−1)/ζ(u). Each lattice point is an integer multiple of exactly one visible point on the same ray. Counting all n points in each column gives ζ(u−1) = ζ(u) F(u). The Euler products then yield

    log F(u) = Σ over primes p and k ≥ 1 of (pᵏ−1) p^(−ku) / k.

Hence L(n)/(n−1) is 1/k for n = pᵏ and zero otherwise. The ½ for a prime square comes from k = 2. It is independent of the real coordinate of a critical-line zero.

The standard modular scattering amplitude S(s) = Λ(2s−1)/Λ(2s), with Λ the completed zeta function, equals √π Γ(s−½) F(2s)/Γ(s) in the convergent region. The previously studied shift s = ¾ + it/2 gives 2s−1 = ½ + it. The identity there requires analytic continuation. Summing this finite grid at that shift would not justify the chamber zeros.

## A geometry control

For any fixed subcone of 0 < y/x ≤ 1 containing the slope 1, the log of all point counts minus the log of visible counts gives the coefficients of log ζ(u). This follows from the same decomposition into multiples, since scaling leaves the angle unchanged. The CSV tests the full cone and its upper half, ½ < y/x ≤ 1. These two difference scores agree with the main score in every column. Using only the narrower cone’s visible counts and dividing their logarithmic coefficients by n−1 fails in 860 columns. This distinguishes the universal contribution from repeated distances along each ray from the special full-cone count.

Run `python -B directions.py` to regenerate [directions.csv](directions.csv), then `python -B check.py` to verify the archive against a separate sieve and direct visibility counts. Both scripts use only the Python standard library.

Sources on [Stern–Brocot mediants](https://r-knott.surrey.ac.uk/Fractions/fareySB.html), the [totient series](https://mathworld.wolfram.com/TotientFunction.html) and [modular scattering, §7.3 equation 12](https://eprints.whiterose.ac.uk/id/eprint/147183/1/LS-journal-v2.pdf).
