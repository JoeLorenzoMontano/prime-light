"""Replay the adaptive inspection bounds on the archived 3,072 searches.

Run from this directory with Python and SymPy. The load() function rechecks
all positions in the archived late lists. It does not regenerate the grid.
"""
from collections import Counter

from score import forms, levels, load


def inspect(rows, checks):
    for _ in range(checks):
        if not rows or not rows[0][3]:
            break
        (_, a, b), _, labels, failed = rows[0]
        assert a > 0 and a % 3
        centers = [(3*m*a//r, 3*m*b//r) for m,r in forms]
        assert set(centers) == labels and failed <= labels
        bad = next(v for v in centers if v in failed)
        rows = [z for z in rows if bad not in z[2]]
    return rows[0][0] if rows else None


def radius(point):
    return point[0] if point else None


if __name__ == "__main__":
    assert __debug__
    data = list(load())
    assert len(data) == len(set(h for h,R,pts in data)) == 3072
    assert sum(not row[3] for _,_,pts in data for row in pts) == 6821
    print("epsilon_1000 rows ordered_bad_pairs wrong_radii_by_checks_0_to_5")
    for level in levels:
        errors = Counter()
        pairs = total = 0
        for h, cap, pts in data:
            target = next((v for v,l,c,b in pts if not b), None)
            rows = [row for row in pts if row[1] <= level]
            total += len(rows)
            bad = set().union(*(row[3] for row in rows))
            B = len(bad)
            pairs += B*(B-1)
            assert all(v[0] <= cap and v[1] % 3 for v,l,c,b in rows)
            assert inspect(rows, B) == target
            for n in range(6):
                proxy = inspect(rows, n)
                assert proxy == target or B > n
                assert proxy == target or len(rows) > n
                errors[n] += radius(proxy) != radius(target)
        assert all(n*(n+1)*errors[n] <= pairs for n in range(6))
        print(level, total, pairs, *(errors[n] for n in range(6)))
