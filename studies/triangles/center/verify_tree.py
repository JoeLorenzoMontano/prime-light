"""Check the finite branching construction in README.md at small depths."""
from itertools import product
from math import prod
from verify_gaps import primes


def positions(path):
    m = 1
    result = {(1, -1), (1, 1)}
    for step in path:
        m *= step
        result.update((m, k) for k in range(2-step, step, 2))
    return result


def norm(d, t, m, k):
    x = (m*t)**2 + 3*(m*d + 2*k)**2
    assert x % 4 == 0
    return x//4


def verify(depth):
    terms = set()
    for path in product((5, 7), repeat=depth):
        points = positions(path)
        if path == tuple(sorted(path, reverse=True)):
            terms.update(points)
        else:
            blocked = [(m, k) for m, k in points if m % 5 == k % 5 == 0]
            assert len(blocked) >= 2
            for d in range(3, 14):
                for t in range(d % 2, 11, 2):
                    assert all(norm(d, t, m, k) % 25 == 0 for m, k in blocked)
    n = 2+8*depth+2*depth**2
    assert len(terms) == n and all(3*m+2*k > 0 for m,k in terms)
    small = primes(2*n)
    d = prod(p for p in small if p >= 7)
    # t=6x+1. Every permitted form is 1 modulo 6.
    for x in range(12):
        assert all(norm(d, 6*x+1, m, k) % 6 == 1 for m,k in terms)
    for p in small:
        t = 1 if p == 5 else 0
        assert all(((m*t)**2 + 3*(m*d+2*k)**2) % p for m,k in terms)
    # Illustrate the root bound at the first prime over 2n.
    p = next(p for p in primes(4*n) if p > 2*n)
    roots = set()
    for m,k in terms:
        bad = {x for x in range(p) if ((m*(6*x+1))**2 + 3*(m*d+2*k)**2) % p == 0}
        assert len(bad) <= 2
        roots.update(bad)
    assert len(roots) <= 2*n < p


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Use Python without -O')
    for depth in range(1, 11):
        verify(depth)
    print('Checked path order, node counts and simultaneous local construction through depth 10.')
