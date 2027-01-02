"""Finite rank and residue checks for the fixed-start estimate."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import prod

if not __debug__:
    raise RuntimeError("Leave assertions enabled.")
positions = [(1, 1), (1, -1)] + [(m, r) for m in (5, 25) for r in (1, -1, 3, -3)]


def mul(a, b):
    return (a[0]*b[0] - 3*a[1]*b[1], a[1]*b[0] + a[0]*b[1])


# Coefficients of Z,H in the quadratic field.
pairs = [((1, 0), (0, 0)), ((0, 0), (1, 0))]
pairs.extend(((m, 0), (0, r)) for m, r in positions)
count = 0
for (a, b), (c, d) in combinations(pairs, 2):
    assert mul(a, d) != mul(b, c)
    count += 1
print(count, "pairs with full joint rank.")


def check(p):
    points = list(product(range(p), repeat=2))
    units = [(c, d) for c, d in points if (c*c+3*d*d) % p]
    # Exclude each failed norm directly using only rational coordinates.
    def direct(a, b):
        return Q(sum(all(((m*a-3*r*d)**2+3*(m*b+r*c)**2) % p for m, r in positions)
                     for c, d in units), len(units))
    observed = [direct(a, b) for a, b in points]
    v = sum(observed) / (p*p)
    if p <= 3:
        assert v == Q(p-1, p)
        assert observed == [int((a+b) % 2 == 0 if p == 2 else a % 3 != 0)
                            for a, b in points]
    else:
        roots = [t for t in range(p) if (t*t+3) % p == 0]
        size = p if roots else p*p
        nu = len({m * pow(r, -1, p) % p for m, r in positions} - {0})
        assert v == (1 - Q(nu, size))**(len(roots) or 1)
        pi = Q(nu, (size-nu)*(size-1))
        def factor(a, b):
            vanishes = [(a+t*b) % p == 0 for t in roots] or [a == b == 0]
            return prod(1-pi+pi*size*zero for zero in vanishes)
        assert observed == [v*factor(a, b) for a, b in points]
        assert all((passage > 0) == (p != 7 or a == b == 0)
                   for (a, b), passage in zip(points, observed))
    print("p", p, "averaged survival", v, "admissible residues", sum(x > 0 for x in observed))


for prime in (2, 3, 5, 7, 11, 13, 19, 31):
    check(prime)
