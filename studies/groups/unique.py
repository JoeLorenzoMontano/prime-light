"""Exhaustive integer proof of the sharp uniqueness lengths. Python standard library only."""
from itertools import product
from math import isqrt

# Coefficients in order, auxiliary period, progression start, class to add.
CASES = [
    ((1, 4, 10, 19, 29, 37, 40, 37, 29, 19, 10, 4, 1), 5, 24007, 2),
    ((1, 3, 5, 6, 5, 3, 1), 4, 143371, 0),
]


def totals(bits, w):
    return [sum(x*y for x, y in zip(bits[i:], w)) for i in range(len(bits)-len(w)+1)]


def prime(n):
    return n >= 2 and all(n % p for p in range(2, isqrt(n)+1))


def check(w, period, start, added):
    """A nonzero difference of binary words is ternary. Force all suffixes."""
    d = len(w)-1
    assert w[0] == w[-1] == 1
    assert [sum(w[i::period]) for i in range(period)] == [48 if period == 5 else 6]*period
    lengths = [7*(period-1)+r+1 for r in range(7)]
    examined = 0
    # A positive difference requires the TRUE word to have a one there.
    # Every surviving prefix must have a positive in the forced class.
    for prefix in product((-1, 0, 1), repeat=d):
        if not any(prefix):
            continue
        examined += 1
        diff = list(prefix)
        while len(diff) < max(lengths):
            nxt = -sum(a*b for a, b in zip(w[:-1], diff[-d:]))
            if abs(nxt) > 1:
                break
            diff.append(nxt)
        for r, size in enumerate(lengths):
            if len(diff) >= size:
                assert 1 in diff[r:size:7], (w, r, size, diff)
    assert examined == 3**d-1
    # Sharpness. A genuine prime word and a different binary word have
    # the same totals one slot short. Trim their left ends for other phases.
    size = max(lengths)-1
    truth = [int(prime(start+60*j)) for j in range(size)]
    other = [x-int(j % period == period-1)+int(j % period == added)
             for j, x in enumerate(truth)]
    assert set(other) == {0, 1}
    for r, needed in enumerate(lengths):
        skip = 6-r
        first = start+60*skip
        assert (first+60*r) % 7 == 0 and first > 7
        x, y = truth[skip:], other[skip:]
        assert len(x) == needed-1 and x != y and totals(x, w) == totals(y, w)
        # Every shorter nonempty prefix still differs once a full window fits.
        assert x[:len(w)] != y[:len(w)]
    print(f'{len(w)} weights, {examined:,} nonzero prefixes, sharp lengths {lengths}.')
    return truth, other


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without -O to enable proof checks')
    for case in CASES:
        check(*case)
