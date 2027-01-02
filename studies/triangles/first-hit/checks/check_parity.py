"""Verify the degree, sharp constants and tolerances in notes/parity.md."""
from fractions import Fraction as F
from math import comb, prod

if not __debug__:
    raise RuntimeError("Enable assertions.")

indices = range(11)


def log_interval(x):
    # log x = 2 atanh((x-1)/(x+1)). Bound the positive tail geometrically.
    z = (x-1)/(x+1)
    assert 0 < z < 1
    s = 2*sum(z**k/k for k in range(1, 41, 2))
    return s, s + 2*z**41/41/(1-z**2)


def interpolate(nodes, j, d):
    return prod(F(d-r, j-r) for r in nodes if r != j)


def verify(beta, roots, coeff, denominator, support, lo, hi, abs_upper, tol, gap):
    k = len(roots)
    assert len(support) == k and len(coeff) == k+1
    a, b = log_interval((1-beta)/beta)
    assert 0 < a < b < 1
    nodes = (0,) + roots
    P = [interpolate(nodes, 0, d) for d in indices]
    assert P[0] == 1 and max(P[1:]) <= 0

    for d in indices:
        # Mean product of j signs when there are d positive signs.
        def sign(j):
            return F(sum((-1)**(j-r)*comb(d, r)*comb(10-d, j-r)
                         for r in range(j+1)), comb(10, j))
        assert P[d] == -sum(c*sign(j) for j, c in enumerate(coeff))/denominator
        assert int(d == 0)-int(d == 10) == -sum(comb(10, j)*sign(j)
                                                  for j in (1, 3, 5, 7, 9))/512

    # Move model mass at each d onto the k+1 interpolation nodes.
    weights = {}
    for j in nodes:
        v = [comb(10, d)*interpolate(nodes, j, d) for d in indices]
        lower = sum(x*(a if x >= 0 else b)**d for d, x in enumerate(v))
        upper = sum(x*(b if x >= 0 else a)**d for d, x in enumerate(v))
        assert lower > 0
        weights[j] = (lower, upper)
        if j == 0:
            print("Polynomial in q:", *v)
            assert F(lo, 10**8) < lower <= upper < F(hi, 10**8)
    for d in indices:
        for power in range(k+1):
            assert sum(interpolate(nodes, j, d)*j**power for j in nodes) == d**power
    print("Gate", beta, "degree", k, "optimal ratio between", lo, "and", hi,
          "in hundred-millionths.")
    # Moving just d=0 to k nonzero nodes preserves moments through k-1.
    shift = [interpolate(support, j, 0) for j in support]
    for j, mass in zip(support, shift):
        assert comb(10, j)*a**j + mass > 0
    for power in range(k):
        assert sum(m*j**power for j, m in zip(support, shift)) == 0**power
    print("Lower degree can lose all prime mass. Shift on", support, "is", *shift)
    cost = sum(c*(1-a)**j*(1+b)**(10-j) for j, c in enumerate(coeff))/denominator
    assert cost < abs_upper and weights[0][0] - tol*abs_upper > gap
    print("Relative tolerance", tol, "leaves a ratio above", gap)
    delta = {0: -1, **dict(zip(support, shift))}
    return [(comb(10, d)*a**d + delta.get(d, 0),
             comb(10, d)*b**d + delta.get(d, 0)) for d in indices]


loose = verify(F(1, 3), (1, 3, 4, 5, 6, 7, 8), (5, 40, 135, 450, 315, 756, 105, 210),
       896, (1, 2, 3, 4, 5, 6, 7), 6471503, 6471504, F('4.29046'), F('.01'), F('.0218'))
strict = verify(F(2, 5), (1, 3, 4, 5, 6), (2, 13, 36, 54, 42, 21),
       8, (1, 2, 3, 5, 7), 31739243, 31739244, F('73.902'), F('.004'), F('.0217'))
assert all(loose[d][0] >= strict[d][1] for d in indices)
print("Both lower-degree examples obey nesting at every semiprime count.")
