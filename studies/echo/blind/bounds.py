"""Independent finite-band multiplier bounds. No wave or reference-zero data.

All separation certificates use exact rational arithmetic. The optional root
estimates at the end use mpmath and are deliberately separate from the proof.
See SEPARATION.md for the argument.
"""
from fractions import Fraction as Q
from math import gcd
import argparse

# Decimal constants below are rationals. audit_constants verifies the brackets.
PI = Q("3.14159265358979"), Q("3.14159265358980")
U = Q("0.693147180559945"), Q("0.693147180559946")
V = Q("1.098612288668109"), Q("1.098612288668110")
PHI = Q("1.618033988749894"), Q("1.618033988749895")
GOLD = Q("3.06956450765297"), Q("3.06956450765299")
MU = 2
LIMIT = 717
# Change the log ratio, first weight, claimed lower and upper distance bounds.
SCHEMES = {
    "original": (False, Q(1),     Q(".00003729"), Q(".00003739")),
    "spread":   (False, Q("0.1"), Q(".0002242"),  Q(".0002246")),
    "ratio":    (True,  Q(1),     Q(".0004095"),  Q(".000422")),
    "golden":   (True,  Q("0.1"), Q(".00250"),    Q(".00256")),
}


def log_bounds(k):
    """Positive series for 2 atanh((k-1)/(k+1)) with a geometric tail."""
    x = (Q(k)-1)/(Q(k)+1)
    assert 0 < x < 1
    terms = 36
    partial = 2*sum(x**(2*j+1)/(2*j+1) for j in range(terms))
    tail = 2*x**(2*terms+1)/((2*terms+1)*(1-x*x))
    return partial, partial+tail


def atan_bounds(k):
    """Alternating series for arctan(1/k), stopped after an even term count."""
    x = Q(1, k)
    count = 12
    partial = sum((-1)**j*x**(2*j+1)/(2*j+1) for j in range(count))
    return partial, partial+x**(2*count+1)/(2*count+1)


def audit_constants():
    p, q = atan_bounds(5), atan_bounds(239)  # Machin identity
    assert PI[0] < 16*p[0]-4*q[1] < 16*p[1]-4*q[0] < PI[1]
    for k, bound in [(2, U), (3, V)]:
        a, b = log_bounds(k)
        assert bound[0] < a < b < bound[1]
    a, b = PHI
    assert a*a-a < 1 < b*b-b
    assert log_bounds(GOLD[0])[1] < a*U[0] < b*U[1] < log_bounds(GOLD[1])[0]
    assert 10*U[0]/(2*PI[1]) > Q(1, 2)
    assert 6500*U[1]/(2*PI[0]) < LIMIT+Q(1, 2)


def geometry(golden):
    if golden:
        b, v, r = GOLD, (U[0]*PHI[0], U[1]*PHI[1]), PHI
        m, n = 610, 987
    else:
        b, v, r = (Q(3), Q(3)), V, (V[0]/U[1], V[1]/U[0])
        m, n = 665, 1054
    # E brackets the least positive angular mismatch 2*pi*||m*r||.
    lo, hi = m*r[0]-n, m*r[1]-n
    assert lo*hi > 0
    low, high = sorted([abs(lo), abs(hi)])
    assert gcd(m,n) == 1 and m <= LIMIT and (m+LIMIT)*high < 1
    E = 2*PI[0]*low, 2*PI[1]*high
    return b, v, r, m, n, E


def translation(k, logk, d):
    h = d*logk[1]
    assert 0 < h < 1
    # Ratios of successive terms are at most h^2/6 and h^2/12.
    sh = h/(1-h*h/6)
    ch = h*h/(2*(1-h*h/12))
    return (k[1]-1)*sh+(k[1]+1)*ch, (1+2/(k[0]-1))*sh+ch


def asin_upper(x):
    assert 0 <= x < 1
    return x/(1-x*x)


def lower_test(golden, lam, d, e=Q(0), f=Q(0)):
    """Exclude |z-w| <= d if multiplier residuals at z,w are at most e,f."""
    b, v, r, m, n, E = geometry(golden)
    a2, c2 = translation((Q(2), Q(2)), U, d)
    ab, cb = translation(b, v, d)
    den = MU-lam-lam*c2-MU*cb
    assert den > 0
    y = (a2+MU*ab+(1+c2)*e+f)/den
    phase = r[1]*asin_upper(lam*y+e)+asin_upper(y/(b[0]-1))
    assert phase < E[0]
    return phase, E[0]


def remainder(x):
    """Upper bound on exp(x)-1-x from its positive series."""
    assert 0 < x < 3
    return x*x/(2*(1-x/3))


def upper_test(golden, lam):
    """Construct a pair using two Rouche disks at a near phase return."""
    b, v, r, m, n, E = geometry(golden)
    radius = E[1]**2/4
    slopes = []
    for j in (lam, MU):
        slope = U[0]+j*(b[0]-1)*v[0]
        slopes.append(slope)
        shift = j*(b[1]-1)*E[1]/slope
        a = U[1]*(shift+radius)
        c = U[1]*E[1]/slope + v[1]*radius
        assert 3*remainder(a)+j*(1+b[1])*remainder(c) < slope*radius
        assert 10 < 2*PI[0]*m/U[1]-shift-radius
        assert 2*PI[1]*m/U[0]+shift+radius < 6500
        assert radius < Q(1, 2)
    center_gap = E[1]*(b[1]-1)*U[1]*(MU-lam)/(slopes[0]*slopes[1])
    return center_gap + 2*radius


def certify():
    if not __debug__:
        raise RuntimeError("Run without -O so the checks are enabled")
    audit_constants()
    for name, (golden, lam, d, high) in SCHEMES.items():
        lower_test(golden, lam, d)
        assert upper_test(golden, lam) < high, name
    golden, lam = SCHEMES["golden"][:2]
    phase, floor = lower_test(golden, lam, Q(".001"), Q(".001"), Q(".001"))
    assert phase < Q(".00412") < Q(".00460") < floor


def estimates(golden, lam):
    """Illustrative roots, computed separately from the rational checks."""
    from mpmath import mp
    with mp.workdps(55):
        u = mp.log(2)
        b = 2**mp.phi if golden else mp.mpf(3)
        v = mp.log(b)
        m, n = geometry(golden)[3:5]
        eps = 2*mp.pi*(m*v/u-n)
        def root(j):
            def factor(k, z):
                return (1-k**z)*(1-k**(1-z))
            def mix(z):
                return factor(mp.mpf(2), z)+j*factor(b, z)
            init = 1+1j*(2*mp.pi*m/u - j*(b-1)*eps/(u+j*(b-1)*v))
            z = mp.findroot(mix, init)
            assert abs(mix(z)) < mp.mpf("1e-40") and z.real > 1
            return z
        z = root(mp.mpf(lam.numerator)/lam.denominator)
        w = root(MU)
        return float(z.imag), float(w.imag), float(abs(z-w))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Run rational checks only")
    args = parser.parse_args()
    certify()
    print("Four rational separation brackets and the golden residual bound passed.")
    if not args.check:
        for name, (golden, lam, d, high) in SCHEMES.items():
            x, y, gap = estimates(golden, lam)
            assert float(d) < gap < float(high)
            print(f"{name:9}  heights {x:.10f} and {y:.10f}  pair distance {gap:.12g}")
