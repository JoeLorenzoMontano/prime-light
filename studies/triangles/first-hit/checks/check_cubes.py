"""Exact finite checks of the diagonal and collision bounds in notes/cubes.md."""
from collections import Counter
from fractions import Fraction
from itertools import product


def cube(f, d):
    """Unnormalized Gowers cube sum over the cyclic group of length len(f)."""
    if d == 1:
        return sum(f)**2
    return sum(cube(tuple(x*f[(i+h) % len(f)] for i, x in enumerate(f)), d-1)
               for h in range(len(f)))


def check_zero():
    n = 0
    for size in (3, 4, 5):
        for f in product((-1, 0, 1), repeat=size):
            for d in (2, 3, 4):
                total = cube(f, d)
                for j in range(1, d):
                    t = d-j
                    lhs = total * size**(2**t-t-1)
                    rhs = sum(x**(2**j) for x in f)**(2**t)
                    assert lhs >= rhs
                    n += 1
    print(n, 'signed cyclic tests of the zero-increment inequality passed')


def rank(rows):
    # Integer elimination with fraction-free row operations.
    pivots = {}
    for row in rows:
        for i in range(len(row)):
            if not row[i]:
                continue
            if i not in pivots:
                pivots[i] = row
                break
            pivot = pivots[i]
            row = tuple(pivot[i]*x-row[i]*y for x,y in zip(row,pivot))
    return len(pivots)


def check_collisions(d=4):
    directions = list(product((-1,0,1), repeat=2))
    vertices = list(product((0,1), repeat=d))
    histogram = Counter()
    for h in product(directions,repeat=d):
        first = {}
        rows = []
        for w in vertices:
            v = tuple(sum(e*step[i] for e,step in zip(w,h)) for i in range(2))
            if v in first:
                rows.append(tuple(a-b for a,b in zip(w,first[v])))
            else:
                first[v] = w
        s = d-rank(rows)
        assert len(first) >= 2**s
        histogram[s] += 1
    print(sum(histogram.values()),'planar cubes passed',sorted(histogram.items()))


def check_powers():
    d = b = 10
    e = [2**d-2**s-b*(d-s) for s in range(d+1)]
    assert e.index(max(e)) == 4 and max(e) == 948
    assert Fraction(max(e),2**d) == Fraction(237,256)
    j = 9
    one = 1-Fraction(b,2**j)-Fraction(j*b,2**d)
    assert one == Fraction(457,512)
    print('Ten readings, exponents by nullity',e)
    print('Full boxes',Fraction(max(e),2**d),'single prime',one)


if __name__ == '__main__':
    check_zero()
    check_collisions(3)
    check_collisions()
    check_powers()
