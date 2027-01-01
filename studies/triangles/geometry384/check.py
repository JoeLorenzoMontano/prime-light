"""Algebraic and numerical checks for the two-orbit rule on the radius-2 sphere."""

from itertools import permutations, product
from math import fsum, sqrt

import sympy as sp
from sympy import Rational as Q

t = sp.symbols("t0:4")
x, z, v, s, c = sp.symbols("x z v s c")
half = Q(1, 2)


def same(left, right):
    difference = sp.cancel(left - right)
    if difference != 0:
        raise AssertionError(difference)


def sphere_monomial(alpha):
    """Expectation of product(t_i**alpha_i), with t_i the squared coordinates."""
    k = sum(alpha)
    return 4**k * sp.prod(sp.rf(half, a) for a in alpha) / sp.rf(2, k)


def mean(poly):
    return sum(coeff * sphere_monomial(alpha)
               for alpha, coeff in sp.Poly(poly, *t).terms())


def F(u, product_value):
    return z**4 - 4*z**3 + (4 - u/2)*z**2 - (4 - u)*z/3 + product_value


def weight(a):
    return 32 / (32 + 5*a**2)


def check_moments():
    p2, p3 = (sum(q**k for q in t) for k in (2, 3))
    for poly, value in [
        (p2, 8), (p3, 20), (p2**2, Q(352, 5)), (p2*p3, 192),
        (sp.prod(t), Q(2, 15)), (p3**2, Q(3936, 7)),
        ((p3 - 5*p2 + 20)**2, Q(16, 7)),
    ]:
        same(mean(poly), value)

    # Check the forced line, its variance, and both quartic coefficients.
    same((mean(p2*p3) - mean(p2)*mean(p3)) / (mean(p2**2) - mean(p2)**2), 5)
    p1 = sp.Integer(4)
    e2 = (p1**2 - (x + 8)) / 2
    e3 = (20 + 5*x - p1**3 + 3*p1*e2) / 3
    same(F(x, v), z**4 - p1*z**3 + e2*z**2 - e3*z + v)
    w = weight(s)
    xa, xb = -s, 32/(5*s)
    same(w*xa + (1-w)*xb, 0)
    same(w*xa**2 + (1-w)*xb**2, Q(32, 5))
    # A second check with the all-distinct rational example.
    same(weight(sp.Integer(2))*Q(17, 80) + (1-weight(sp.Integer(2)))*Q(1, 150), Q(2, 15))
    for u, value in [(sp.Integer(-2), Q(17, 80)), (Q(16, 5), Q(1, 150))]:
        poly = sp.Poly(F(u, value), z)
        assert poly.count_roots(0, 4) == 4 and poly.eval(0) > 0 and poly.eval(4) > 0


def check_cardinality_bound():
    a = 1/sp.sqrt(3)
    same(F(-s, v), z*(z-1-a)**2*(z-2+2*a) + (s-4*a)*z*(z/2-Q(1, 3)) + v)
    assert 8*sp.sqrt(3)/5 > Q(109, 40) > Q(5, 2)
    assert (1+sp.sqrt(3)/3) > 1 and 2-2*sp.sqrt(3)/3 < 1
    assert (-4/sp.sqrt(3))**3 + 16 > 0
    same(8 + x - 2*4 + 4, 4+x)
    same(20 + 5*x - 3*(8+x) + 3*4 - 4, 4+2*x)
    same((4+x)**3 - 3*(4+2*x)**2, x**3+16)
    same((12*z**2)**3, 3*(-24*z**3)**2)
    assert weight(sp.Integer(2))/4 == Q(2, 13) > Q(2, 15)

    cubic = sp.cancel(F(x, 0)/z)
    for u, value in [
        (0, (x-4)/3), (Q(1, 4), (40*x-109)/192), (1, -Q(1, 3)-x/6),
        (4, (44-5*x)/3),
    ]:
        same(cubic.subs(z, u), value)
    same(F(sp.Integer(4), 0), z**2*(z**2-4*z+2))
    same(weight(Q(8, 5)), Q(5, 7))
    same(Q(2, 15)/weight(Q(8, 5)), Q(14, 75))
    other = F(-Q(8, 5), Q(14, 75))
    assert [sp.sign(other.subs(z, u)) for u in [0, Q(1, 4), half, Q(3, 2), 3]] == [1, -1, 1, -1, 1]


X = 4*(3*c**3 - 9*c**2 + 6*c - 1)/(3*c-1)
V = c**2*(c-1)*(3*c**2-6*c+2)/(3*c-1)
P = 90*c**6 - 180*c**5 - 90*c**4 + 360*c**3 - 258*c**2 + 72*c - 7
L, U = Q(42, 25), Q(17, 10)


def check_construction():
    quadratic = z**2 - (4-2*c)*z + V/c**2
    same(F(X, V), (z-c)**2*quadratic)
    same(sp.discriminant(quadratic, z), -8*(2*(c-1)**2-1)/(3*c-1))
    same(sp.diff(X, c), 12*(6*c*(c-1)**2-1)/(3*c-1)**2)
    same(240*V - (32+5*X**2), 16*P/(3*c-1)**2)
    assert 6*L*(L-1)**2 > 1 and 3*(L-1)**2 > 1 and 2*(U-1)**2 < 1
    assert -Q(21, 10) < X.subs(c, L) < X.subs(c, U) < -2
    assert P.subs(c, L) == -Q(468289283, 48828125)
    assert P.subs(c, U) == Q(340961, 100000)
    assert sp.Poly(P, c).count_roots(L, U) == 1
    print("Exact checks passed. One root of the sextic in [42/25, 17/10].")


def orbit(squares):
    coords = [sqrt(q) for q in squares]
    return sorted({tuple(a*b for a, b in zip(p, signs))
                   for p in permutations(coords) for signs in product((-1, 1), repeat=4)})


def numerical_check():
    # Rebuild the points and evaluate raw monomials without using the invariant basis.
    root = next(r for r in sp.nroots(P, n=40) if r.is_real and L < r < U)
    u, value = X.subs(c, root), V.subs(c, root)
    w = float(weight(u))
    a = [float(root)]*2 + [float(r) for r in sp.nroots(
        z**2 - (4-2*root)*z + value/root**2, n=30)]
    b = [0.0] + [float(r) for r in sp.nroots(sp.cancel(F(x, 0)/z).subs(x, -32/(5*u)), n=30)]
    A, B = orbit(a), orbit(b)
    assert len(A) == len(B) == 192 and not set(A).intersection(B)
    nodes = [(point, mass / len(points))
             for points, mass in [(A, w), (B, 1-w)] for point in points]
    assert max(abs(sum(q*q for q in pt)-4) for pt, _ in nodes) < 1e-12

    worst, count = 0.0, 0
    for alpha in product(range(12), repeat=4):
        if sum(alpha) > 11:
            continue
        expected = (0 if any(k % 2 for k in alpha)
                    else float(sphere_monomial([k//2 for k in alpha])))
        measured = fsum(mass * monomial_value(pt, alpha) for pt, mass in nodes)
        worst = max(worst, abs(expected-measured))
        count += 1
    assert count == 1365 and worst < 1e-10
    print(f"A squares {a}, total weight {w}")
    print(f"B squares {b}, total weight {1-w}")
    print(f"{len(nodes)} distinct nodes, {count} monomials, maximum absolute error {worst:.3g}")


def monomial_value(point, powers):
    a, b, d, e = point
    i, j, k, m = powers
    return a**i * b**j * d**k * e**m


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Use Python with assertions enabled.")
    check_moments()
    check_cardinality_bound()
    check_construction()
    numerical_check()
