"""Finite checks for PRIME_UPPER.md, Python 3.10+, standard library.
Tests local counts and algebra. These checks cannot establish any limit."""
from itertools import product
from math import factorial, isqrt, prod, comb
from fractions import Fraction as F


def norm(x, y):
    return x*x+3*y*y


def pattern(k):
    return [(1, -1), (1, 1)] + [
        (5**i, r) for i in range(1, (k-2)//4 + 1)
        for r in (-3, -1, 1, 3)]


def ok(p, Z, H, forms):
    a, b = Z
    c, d = H
    return all(norm(m*a - 3*r*d, m*b + r*c) % p for m, r in forms)


def check_small():
    """Check (2) averaged over all ordered j-tuples, including repeated starts."""
    checks = 0
    for p in (2, 3, 5, 7, 11, 13):
        elems = list(product(range(p), repeat=2))
        units = [H for H in elems if norm(*H) % p]
        units_O = 3 if p == 2 else len(units)
        t = F(p*p, units_O)
        u = F(len(units), p*p)
        assert t*u == (F(2,3) if p == 2 else F(1))
        for k in (6, 10, 14):
            forms = pattern(k)
            counts = [sum(ok(p, Z, H, forms) for Z in elems) for H in units]
            assert len(set(counts)) == 1
            v = F(counts[0], p*p)
            for j in (1,2):
                s = 1 + k*j
                A = F(sum(c**j for c in counts), (p*p)**(j+1))
                assert t**s * A == t*u * (t**k * v)**j
                checks += 1
    return checks


def good_prime(p, s, starts, forms):
    """All centers, including zero, distinct in every field component."""
    centers = {(0, 0)}
    for a, b in starts:
        for m, r in forms:
            u = m*pow(r, -1, p)
            centers.add((u*a % p, u*b % p))
    if len(centers) != s:
        return False
    return all(norm(a-c, b-d) % p for (a,b), (c,d) in
               product(centers, repeat=2) if (a,b) != (c,d))


def check_regular():
    checks = []
    for j in (1,2):
        starts = [(1,2), (2,-1)][:j]
        forms = pattern(10)
        s = 1 + 10*j
        for residue in (1,2):
            p = next(i for i in range(23,1000) if i % 3 == residue and
                     all(i % d for d in range(2, isqrt(i)+1)) and
                     good_prime(i, s, starts, forms))
            expected = (p-s)**2 if residue == 1 else p*p-s
            observed = sum(norm(*H) % p != 0 and all(ok(p,Z,H,forms) for Z in starts)
                           for H in product(range(p), repeat=2))
            assert expected == observed
            checks.append((j, p, observed))
    return checks


def check_quadratic_sieve():
    """Two split ideals with common norm, another split and an inert ideal."""
    norms = [31, 31, 37, 23**2]
    D = 1200
    terms = [tuple(i for i, flag in enumerate(mask) if flag)
             for mask in product((0,1), repeat=len(norms))]
    terms = [t for t in terms if prod(norms[i] for i in t) <= D]
    for s in (11, 21):
        w = [F(s, q-s) for q in norms]
        G = sum(prod(w[i] for i in t) for t in terms)
        second = F(0)
        for outcome in product((0,1), repeat=len(norms)):
            g = [-1 if o else w[i] for i, o in enumerate(outcome)]
            prob = prod(F(s if o else q-s, q) for o, q in zip(outcome, norms))
            val = sum(prod(g[i] for i in t) for t in terms)
            if not any(outcome):
                assert val == G
            second += val*val*prob
        assert second == G
        # Correction factors transform the prime-ideal divisor coefficients
        # to the squarefree weights of Section 4.
        for q in norms:
            for excluded in (True, False):
                weight = F(0) if excluded else F(s, q-s)
                zeta = [F(comb(s+i-1, i),q**i) for i in range(9)]
                poly = [F((-1)**i * comb(s,i),q**i) for i in range(9)]
                correction = [a+weight*b for a,b in zip(poly,[0]+poly)]
                result = [sum(correction[j]*zeta[i-j] for j in range(i+1))
                          for i in range(9)]
                assert result == [1,weight]+[0]*7
    return len(terms)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled')
    print('Small-prime normalization identities', check_small())
    print('Generic field counts as (j, p, survivors)', check_regular())
    print('Truncated ideal terms in each exact square', check_quadratic_sieve())
    print('Explicit multipliers for k=10', [2**s*factorial(s) for s in (11,21)])
