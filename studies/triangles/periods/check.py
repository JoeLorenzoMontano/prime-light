"""Independent finite checks of the elementary Markov-operator bound."""
from collections import Counter
from fractions import Fraction as F


def direct(q):
    roots = Counter(x*x % q for x in range(q))
    counts = Counter({0: 1})
    for n in range(1, 4):
        nxt = Counter()
        for r, nr in counts.items():
            for s, ns in roots.items():
                nxt[(r+s) % q] += nr*ns
        counts = nxt
        if n == 2:
            pairs = [counts[r] for r in range(q)]
    return pairs, [counts[r] for r in range(q)]


def local(p, max_a):
    h = 1 if p % 4 == 1 else -1
    c = 1-F(h, p)
    b = F(2, p+h)
    assert b <= F(1, 3)
    records = [([F(1)], [F(1)])]
    for a in range(1, max_a+1):
        q = p**a
        pair, triple = direct(q)
        w = [F(v, q) for v in pair]
        g = [F(v, q*q) for v in triple]
        for r in range(q):
            if r % p:
                assert w[r] == c
                if a > 1:
                    assert g[r] == records[1][1][r % p]
            elif a >= 2:
                wr = (1+h)*(1-F(1, p))
                gr = 1-F(1, p*p)
                if r % (p*p) == 0:
                    wr += records[a-2][0][r//(p*p)]
                    gr += records[a-2][1][r//(p*p)]/p
                assert (w[r], g[r]) == (wr, gr)
            assert h*(w[r]-c) >= 0
            assert 1-F(1, p) <= g[r] <= 1+F(1, p)
        for x in range(q):
            r = (4-x*x) % q
            assert abs(1-c/g[r]) <= b
            if q < 100:
                row = [w[(r-y*y) % q] / (q*g[r]) for y in range(q)]
                assert sum(row) == 1
                assert sum(abs(t-c/(q*g[r])) for t in row) == abs(1-c/g[r])
        records.append((w, g))
    print(f'Checked powers 1 through {max_a} of {p}. Bound {b}.')


def check_product(a, b):
    def conditional(q):
        w, g = direct(q)
        return lambda x, y: F(w[(4-x*x-y*y) % q], g[(4-x*x) % q])
    left, right, whole = map(conditional, (a, b, a*b))
    for x in range(a*b):
        for y in range(a*b):
            assert whole(x, y) == left(x, y)*right(x, y)
    print(f'Checked all conditional entries at {a} times {b}.')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without -O.')
    for p, a in [(5, 4), (7, 3), (11, 2), (13, 2), (17, 2), (19, 2), (23, 1)]:
        local(p, a)
    check_product(5, 7)
    check_product(25, 7)
