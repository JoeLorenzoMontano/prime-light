"""Small exact tests for the sparse permutation and leave-one-out identity."""
from fractions import Fraction
from itertools import product
from math import comb

# 0 fails the early screen, 1 passes it, 2 also passes the stronger
# screen, 3 is genuine. These statuses are nested by construction.
pairs_checked = 0
for size in range(5):
    for statuses in product(range(4), repeat=2 * size):
        left = [i for i in range(size) if statuses[i]]
        right = [i for i in range(size, 2 * size) if statuses[i]]
        links = list(zip(left, right))
        swaps = [(i, j) for i, j in links if max(statuses[i], statuses[j]) >= 2]
        order = list(range(2 * size))
        for i, j in swaps:
            order[i], order[j] = order[j], order[i]
        moved = [statuses[j] for j in order]
        assert all(order[order[i]] == i for i in range(2 * size))
        assert all(bool(x) == bool(y) for x, y in zip(statuses, moved))
        assert len(swaps) <= sum(x >= 2 for x in statuses)
        assert all((moved[i] == 3) == (statuses[j] == 3) for i, j in links)
        pairs_checked += 1
print("Permutation cases passed", pairs_checked)

patterns_checked = 0
for size in range(7):
    for pairs in product(((0, 0), (1, 0), (0, 1), (1, 1)), repeat=size):
        difference = Fraction(0)
        for i, (x, y) in enumerate(pairs):
            other = pairs[:i] + pairs[i+1:]
            a, b = other.count((1, 0)), other.count((0, 1))
            if (1, 1) not in other:
                difference += Fraction(y-x, (a+b+1) * comb(a+b, a))
        assert difference == int(not any(x for x, y in pairs)) - int(not any(y for x, y in pairs))
        patterns_checked += 1
print("Leave-one-out patterns passed", patterns_checked)
