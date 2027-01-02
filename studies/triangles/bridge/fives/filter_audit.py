#!/usr/bin/env python3
"""Reproduce the lost prime residue classes in the original ten-reading scan.

Requires Python 3.10+ and NumPy. Run from any directory. By default the two
input paths are relative to this file's position in bridge/fives/. The rows
must have format h a b c d. The independent primality audit is separate.
"""
from argparse import ArgumentParser
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
SEED_RADIUS = 3360
POSITIONS = [(1, -1), (1, 1)] + [
    (m, r) for m in (5, 25) for r in (-3, -1, 1, 3)
]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def masks(a, b, c, d):
    """Allowed modulo 40 and retained by the old screen for prime readings.

    All arguments are reduced before squaring. For prime readings above 7
    the norm forces n = 1 mod 6, so the base-3 condition is automatic once
    n = 1 mod 4. No primality assertion is made for arbitrary input rows.
    """
    a, b, c, d = (x % 40 for x in (a, b, c, d))
    allowed = True
    retained = True
    for m, r in POSITIONS:
        n = ((m * a - 3 * r * d) ** 2 + 3 * (m * b + r * c) ** 2) % 40
        allowed = allowed & (n % 2 != 0) & (n % 5 != 0)
        retained = retained & (
            (n % 4 == 3) | ((n % 8 == 1) & ((n % 5 == 1) | (n % 5 == 4)))
        )
    return allowed, allowed & retained


def complete_classes():
    """All 1,600 midpoint pairs for each of the 768 eligible step pairs."""
    x, y = np.indices((40, 40), dtype=np.int64).reshape(2, -1)
    h = (x**2 + 3 * y**2) % 40
    usable = np.gcd(h, 40) == 1
    c, d = x[usable], y[usable]
    require(len(c) == 768, "wrong number of step classes")
    table = {}
    for i in range(0, len(c), 32):
        batch = slice(i, i + 32)
        allowed, retained = masks(x, y, c[batch, None], d[batch, None])
        for hh, count, passed in zip(h[usable][batch], allowed.sum(1), retained.sum(1)):
            pair = int(count), int(passed)
            require(table.setdefault(int(hh), pair) == pair, "dependence beyond h mod 40")
    require(len(table) == 16, "missing scale classes")
    for hh in sorted(table):
        expected = 408 if hh in {3, 7, 23, 27} else 368
        require(table[hh] == (736, expected), f"unexpected count at {hh}")
    print("768 step classes checked, each with 1,600 midpoint classes modulo 40")
    for count, passed in sorted(set(table.values())):
        residues = sorted(hh for hh in table if table[hh] == (count, passed))
        print(f"  h mod 40 in {residues}: {passed}/{count} retained")
    return table


def check_rows(path, size, lo, hi, table):
    rows = np.loadtxt(path, dtype=np.int64, ndmin=2)
    require(rows.shape == (size, 5), f"{path}: expected {size} rows of five integers")
    h, a, b, c, d = rows.T
    require(len(set(h)) == size and ((lo < h) & (h <= hi) & (h % 6 == 1)).all(),
            f"{path}: wrong range or duplicate scales")
    require((c * c + 3 * d * d == h).all(), f"{path}: scale mismatch")
    allowed, retained = masks(a, b, c, d)
    require(allowed.all() and (a % 3 != 0).all(), f"{path}: divisibility by 2, 3 or 5")
    seed = np.maximum(a, np.abs(b)) <= SEED_RADIUS
    print(f"{path.name} ({lo} < h <= {hi})")
    for label, group in (("at or below 3,360", seed), ("above 3,360", ~seed)):
        kept = int(retained[group].sum())
        n = int(group.sum())
        print(f"  {label}: {kept}/{n} rows pass the old prime residue condition")
    counts = [table[int(hh % 40)] for hh in h[~seed]]
    if counts:
        print(f"  mean local fraction above 3,360: {np.mean([r / n for n, r in counts]):.6%}")
    return int((seed & ~retained).sum()), int((~seed & ~retained).sum())


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--original", type=Path, default=HERE / "archived.txt")
    parser.add_argument("--fresh", type=Path, default=HERE / "fresh.txt")
    args = parser.parse_args()
    table = complete_classes()
    x = check_rows(args.original, 610, 7, 10000, table)
    y = check_rows(args.fresh, 1945, 10000, 50000, table)
    print(f"Rows excluded by the old condition: {x[0] + y[0]} seed, {x[1] + y[1]} post-seed")
    print("This checks residue classes only. It does not certify primality or minimality.")


if __name__ == "__main__":
    main()
