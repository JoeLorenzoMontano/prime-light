"""A direct high-precision check of the rectangular and triangular grid spectra.

Requires Python 3.9+ and mpmath. Run with python -B precision.py.

For F(x,y) a positive binary quadratic form, put D = det(F), where the
off-diagonal matrix entry is half the coefficient of xy. Normalize each
squared length to F/sqrt(D), hence unit cell area. If E(s) weights each
nonzero squared length by raising it to power -s, write

    H(t) = pi^(-s) Gamma(s) E(s) / |pi^(-s) Gamma(s)|,  s = 1/2 + i t.

The sum for E alone is continued analytically. In dimension two the inverse
of a determinant-one matrix is the original matrix rotated by a right
angle, an integer change of coordinates. Splitting the completed Mellin
integral at 1 and applying Poisson summation to the lower half gives

    H(t) / sqrt(cosh(pi t))
        = -1/(1/4 + t^2) + 2 Re sum_n r(n) Gamma(s, c n) / (c n)^s,
    c = pi/sqrt(D),  r(n) = #{(x,y) in Z^2 : F(x,y) = n}.

Each spectrum is evaluated from its own lattice counts. No zeta or
Dirichlet L-function values enter the grid sum. The reference heights
come from mpmath.zetazero only after the evaluator has been defined.
The tail bound below addresses truncation, not floating-point rounding.
These are numerical checks, not interval proofs of individual zeros.
"""

from functools import lru_cache
from math import isqrt

from mpmath import mp


@lru_cache(None)
def shells(form, limit):
    """Return the exact multiplicities of F(x,y) in [1, limit]."""
    a, b, c = form
    # All three forms satisfy F >= (x^2+y^2)/2 by 2|xy| <= x^2+y^2.
    assert (a, b, c) in (RECTANGLE, TRIANGLE, CONTROL)
    bound = isqrt(2 * limit)
    counts = [0] * (limit + 1)
    for x in range(-bound, bound+1):
        for y in range(-bound, bound+1):
            n = a*x*x + b*x*y + c*y*y
            if 1 <= n <= limit:
                counts[n] += 1
    return [(n, multiplicity) for n, multiplicity in enumerate(counts)
            if multiplicity]


def spectrum(form, t):
    """Compute H(t) and an absolute truncation bound using independent shells."""
    a, b, c = form
    rate = 2*mp.pi/mp.sqrt(4*a*c-b*b)
    scale = mp.sqrt(mp.cosh(mp.pi*t))
    # For each n there are at most 2(2 floor(sqrt(2n))+1) <= 8n pairs.
    # Each upper integral has modulus <= exp(-rate*n)/(rate*n) on Re s=1/2.
    # Summing the geometric tail after N gives prefactor*exp(-rate*(N+1)).
    prefactor = 16*scale/(rate*(1-mp.exp(-rate)))
    target = mp.power(10, 12-mp.dps)
    limit = int(mp.ceil(mp.log(prefactor/target)/rate))
    bound = prefactor*mp.exp(-rate*(limit+1))
    s = mp.mpc(mp.mpf('0.5'), t)
    summands = [-1/(t*t+mp.mpf('0.25'))]
    for n, multiplicity in shells(form, limit):
        arg = rate*n
        integral = mp.gammainc(s, arg, mp.inf) / mp.power(arg, s)
        summands.append(2*multiplicity*mp.re(integral))
    return scale*mp.fsum(summands), bound


RECTANGLE = (1, 0, 3)
TRIANGLE = (1, 1, 1)
CONTROL = (1, 0, 5)


def transfer(t):
    """Independent prediction for the two unit-area lattices."""
    return 2*mp.sqrt(2)*mp.cos(t*mp.log(2))/3


def run():
    if not __debug__:
        raise RuntimeError('Run with assertions enabled')
    mp.dps = 84
    tolerance = mp.mpf('1e-50')
    dt = mp.mpf('0.0001')
    cases = [('Riemann', mp.im(mp.zetazero(i))) for i in (1, 2, 3)]
    cases += [('extra', (2*j+1)*mp.pi/(2*mp.log(2))) for j in (0, 1, 3, 5)]
    cases += [('control', mp.mpf('10.5')), ('control', mp.mpf('22.5'))]
    max_tail = max_error = max_zero = mp.mpf(0)
    print('type       height          rectangle      triangle       control')
    for label, t in sorted(cases, key=lambda el: el[1]):
        (r, er), (q, eq), (u, eu) = [spectrum(form, t)
                                      for form in (RECTANGLE, TRIANGLE, CONTROL)]
        max_tail = max(max_tail, er, eq, eu)
        max_error = max(max_error, abs(r-transfer(t)*q))
        assert abs(u) > mp.mpf('0.0001')
        if label == 'control':
            assert min(abs(r), abs(q)) > mp.mpf('0.0001')
        else:
            max_zero = max(max_zero, abs(r))
            if label == 'Riemann':
                max_zero = max(max_zero, abs(q))
            else:
                assert abs(q) > mp.mpf('0.0001')
            # Ensure signs on either side disagree as expected.
            left, bl = spectrum(RECTANGLE, t-dt)
            right, br = spectrum(RECTANGLE, t+dt)
            max_tail = max(max_tail, bl, br)
            assert left*right < 0
            assert min(abs(left), abs(right)) > mp.mpf('1e-10')
        print(f'{label:10} {mp.nstr(t,12):15} {mp.nstr(r,7):14} '
              f'{mp.nstr(q,7):14} {mp.nstr(u,7)}')
    assert max(max_error, max_zero, max_tail) < tolerance
    print('Maximum absolute grid zero residual', mp.nstr(max_zero,5))
    print('Maximum absolute transfer error', mp.nstr(max_error,5))
    print('Maximum analytic tail bound', mp.nstr(max_tail,5))
    print('Verified 3 shared Riemann heights, 4 extra crossings and 2 controls.')


if __name__ == '__main__':
    run()
