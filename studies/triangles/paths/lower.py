"""Check the finite arithmetic in LOWER.md. No verification of analytic inputs."""
from fractions import Fraction as F
from itertools import combinations
from math import factorial, isqrt


def templates(depth):
    yield 1, -1
    yield 1, 1
    for j in range(1, depth + 1):
        for a in range(j + 1):
            scale = 7**a * 5**(j - a)
            for k in ((-5, -3, -1, 1, 3, 5) if a == j else (-3, -1, 1, 3)):
                yield scale, k


def norm(a, b, m, k):
    return (a*m)**2 + 3*(b*m + k)**2


def bound(k, r, xi=None):
    # Rigorously round the threshold up using rational arithmetic.
    xi = xi or F(15*k, 4)
    tau, mu, z = F(499, 1000), F(201*k, 100), F(2, 5)
    assert tau*mu > k
    t, T = 1 + z - z/xi, xi + xi/z - 1
    assert 1 < t < T and T > xi and z < 2*k
    a = (1+z)*mu - 1 - k - (mu-k)*z/xi
    q = (r-a)/(k+z)
    assert q > 0 and sum(q**j / factorial(j) for j in range(50)) > xi/z


def check():
    all_dots = list(templates(8))
    assert len(all_dots) == len(set(F(k, m) for m, k in all_dots)) == 194
    for p in range(2, 101):
        if any(p % q == 0 for q in range(2, isqrt(p)+1)):
            continue
        assert all(norm(int(p in (3, 5)), 0, m, k) % p for m, k in all_dots)
    cases = 0
    for scales in ((1, 5), (1, 7), (1, 5, 25), (1, 7, 35), (1, 5, 7)):
        nodes = [(m,k) for m,k in all_dots if m in scales]
        k = len(nodes) - 1
        for p in (13, 19, 23, 29, 31, 37, 41, 43, 73, 79, 101, 103):
            if any((m*u-n*t)%p == 0 for (m,t),(n,u) in combinations(nodes,2)):
                continue
            # Rotate the designated prime through all positions. For every
            # reduced residue of that value the map from (a,b) is injective.
            units = [0]*len(nodes)
            hits = [0]*len(nodes)
            for a in range(p):
                for b in range(p):
                    good = [bool(norm(a,b,m,t)%p) for m,t in nodes]
                    bad = not all(good)
                    for j, ok in enumerate(good):
                        if ok:
                            units[j] += 1
                            hits[j] += bad
            ratio = 1-(1-F(k,p-1))**2 if p%3 == 1 else F(k,p*p-1)
            assert all(F(h,n)==ratio for h,n in zip(hits, units))
            cases += len(nodes)
    assert F(3,2)*F(201,100)-1+F(1,2)==F(2515,1000)
    for k, r in [(5,29), (7,43), (9,57), (11,72), (13,87), (17,118)]:
        bound(k, r)
    bound(5, 27, F(12))
    print(f'Checked {cases} conditional local proportions, depth 8 residues and the factor bounds.')


if __name__ == '__main__':
    check()
