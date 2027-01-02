#!/usr/bin/env python3
"""Cross-check the centered-five witnesses from their original coordinates.

Run from any directory with Python 3.10+ and SymPy. By default this script
lives in bridge/fives/. To check an alternate copy, pass --bridge PATH.
This tests existence and the recorded box bound, without testing minimality.
"""
import argparse
from pathlib import Path
from statistics import median

from sympy import isprime, primerange


def read_rows(path):
    """Read the five integer columns h, a, b, c, d, rejecting malformed rows."""
    rows = []
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        try:
            h, a, b, c, d = map(int, line.split())
        except ValueError as exc:
            raise ValueError(f"{path}:{number}: expected five integers") from exc
        rows.append((h, a, b, c, d))
    return rows


def verify(row, cap):
    """Return witness radius and ten prime readings computed by the norm."""
    h, a, b, c, d = row
    radius = max(a, abs(b))
    if min(a, c, d) <= 0 or radius > cap or c*c + 3*d*d != h:
        raise ValueError(f"Invalid coordinates or scale for {row}")
    readings = []
    for m in (1, 5, 25):
        offsets = (-1, 1) if m == 1 else (-3, -1, 1, 3)
        for r in offsets:
            x = m*a - 3*r*d
            y = m*b + r*c
            n = x*x + 3*y*y
            # SymPy's isprime is definitive on unsigned 64-bit inputs.
            if not 7 < n < 2**64 or not isprime(n):
                raise ValueError(f"{row}, m={m}, r={r}: failed prime check for {n}")
            readings.append(n)
    if len(set([h, *readings])) != 11:
        raise ValueError(f"Repeated prime or collision with the scale for {row}")
    return radius, readings


def report(label, checked):
    radii = [r for h, r, readings in checked]
    largest, where = max((max(readings), h) for h, r, readings in checked)
    print(f"{label}: {len(checked):,} scales, {10*len(checked):,} readings")
    print(f"  Recorded radii: min {min(radii):,}, median {median(radii):,}, "
          f"max {max(radii):,}")
    print(f"  Largest prime reading: {largest:,} at h={where:,}")
    for limit in (3360, 107520, 215040, 591745, 622475):
        print(f"  Radius <= {limit:,}: {sum(r <= limit for r in radii):,}")
    print("  Above 591,745 (h, radius):",
          [(h, r) for h, r, readings in checked if r > 591745])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bridge", type=Path, default=Path(__file__).resolve().parents[1],
                        help="Directory containing minima.txt and fives/fresh.txt")
    bridge = parser.parse_args().bridge
    # Scale 7 was recorded separately from the original 610-scale table.
    batches = [
        ("Special scale", 0, 7, 591745, [(7, 1340, 100, 2, 1)]),
        ("Original table", 7, 10000, 591745, read_rows(bridge / "fives" / "archived.txt")),
        ("Fresh table", 10000, 50000, 622475, read_rows(bridge / "fives" / "fresh.txt")),
    ]
    combined = []
    for label, lo, hi, cap, rows in batches:
        expected = [h for h in primerange(lo + 1, hi + 1) if h % 6 == 1]
        if [row[0] for row in rows] != expected:
            raise ValueError(f"{label}: missing, duplicate, out-of-order or unexpected scales")
        checked = [(row[0], *verify(row, cap)) for row in rows]
        report(label, checked)
        combined.extend(checked)
    report("Combined", combined)
    print("All coverage, bound, primality and within-row distinctness checks passed.")


if __name__ == "__main__":
    main()
