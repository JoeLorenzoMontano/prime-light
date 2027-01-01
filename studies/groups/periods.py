"""Integer cross-checks of the periodic ambiguity criterion. No dependencies."""
from itertools import product
from math import comb, prod


def multiply(f, g):
    out = [0] * (len(f)+len(g)-1)
    for i, x in enumerate(f):
        for j, y in enumerate(g):
            out[i+j] += x*y
    return tuple(out)


def filter_for(periods, repeated):
    w = (1,)
    for k in (*periods, repeated):
        w = multiply(w, (1,)*k)
    return w


def all_differences(w, length):
    """Extend every nonzero possible prefix of a difference of two binary words."""
    d = len(w)-1
    assert length >= d and w[-1] == 1
    for start in product((-1, 0, 1), repeat=d):
        if not any(start):
            continue
        v = list(start)
        while len(v) < length:
            nxt = -sum(x*y for x, y in zip(w, v[-d:]))
            if abs(nxt) > 1:
                break
            v.append(nxt)
        if len(v) == length:
            yield tuple(v)


def periodic(periods, length):
    return {tuple(pattern[j % m] for j in range(length))
            for m in periods
            for pattern in product((-1, 0, 1), repeat=m)
            if any(pattern) and sum(pattern) == 0}


def compatible_count(x, periods):
    counts = []
    for m in periods:
        a = sum(all(x[j::m]) for j in range(m))
        b = sum(not any(x[j::m]) for j in range(m))
        if a and b:
            counts.append(comb(a+b, a))
    assert len(counts) <= 1
    return counts[0] if counts else 1


def test(periods, repeated, length, count=None):
    w = filter_for(periods, repeated)
    observed = set(all_differences(w, length))
    assert observed == periodic(periods, length)
    if count is not None:
        assert len(observed) == count
    print(f'Periods {periods}, extra U_{repeated}, length {length}, '
          f'{len(observed)} nonzero differences, all balanced and periodic.')
    return observed


def short_records():
    # Below the convenient analytic bounds, use exact enumeration.
    for periods, extra, first, count in [((3, 4), 2, 11, 24), ((3, 4, 5), 4, 19, 74)]:
        expected = periodic(periods, first-1)
        w = filter_for(periods, extra)
        assert any(v not in expected for v in all_differences(w, first-1))
        observed = test(periods, extra, first, count)
        # Each balanced word extends periodically. Monicity forces this continuation.
        for v in observed:
            m = next(n for n in periods if v[n:] == v[:-n] and sum(v[:n]) == 0)
            assert -sum(a*b for a,b in zip(w, v[1-len(w):])) == v[-m]


def general_examples():
    # (periods, period containing the optional extra factor, order of that factor)
    for periods, b, extra in [
        ((3,), 3, 3), ((2, 5), 5, 5), ((3, 5), 5, 5), ((2, 3, 5), 5, 1),
        ((3, 4), 4, 2), ((3, 4), 4, 4), ((2, 5, 7), 2, 1)]:
        p = prod(periods)
        k = p//b
        assert b % extra == 0
        length = p if extra == 1 else ((3+k-1)//k)*p+b
        test(periods, extra, length)


def counts():
    from math import isqrt
    for a, length, periods, expected in [
            (24007, 34, (3, 4, 5), 2), (143371, 27, (3, 4), 3)]:
        x = [int(all(n % p for p in range(2, isqrt(n)+1)))
             for n in range(a, a+60*(length+1), 60)]
        assert compatible_count(x[:-1], periods) == expected
        assert compatible_count(x, periods) == 1
    # Compare the binomial formula with direct grouping by totals.
    from collections import Counter
    w = filter_for((3, 4), 2)
    def key(x):
        return tuple(sum(a*b for a,b in zip(x[i:], w)) for i in range(len(x)-len(w)+1))
    by_totals = Counter(key(x) for x in product((0, 1), repeat=13))
    for x in product((0, 1), repeat=13):
        assert by_totals[key(x)] == compatible_count(x, (3, 4))
    print('Counting formula matches all 8,192 binary words of length 13 for seven weights.')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without -O')
    short_records()
    general_examples()
    counts()
