#!/usr/bin/env python3
"""Verify three stretches and test one more with integer norms and a recurrence."""
import argparse
import csv
from collections import Counter
from pathlib import Path

from sympy import isprime

DEFAULT_DATA = Path(__file__).resolve().parents[2] / "data" / "hits14.txt"
LOW, HIGH = 50_000, 250_000
INNER, OUTER = 3_360, 663_936
OFFSETS = (-3, -1, 1, 3)


def read_rows(path):
    """Match Lean's canonical form, including the optional final LF."""
    text = path.read_bytes().decode("ascii").removesuffix("\n")
    if not text:
        raise ValueError("Expected at least one witness")
    seen = set()
    for line_number, line in enumerate(text.split("\n"), 1):
        row = tuple(map(int, line.split()))
        if len(row) != 5 or line != " ".join(map(str, row)):
            raise ValueError(f"Expected h a b c d on line {line_number}")
        if row in seen:
            raise ValueError(f"Duplicate row at line {line_number}")
        seen.add(row)
        yield row


def reading_prime(n):
    # Keep every candidate inside SymPy's deterministic range.
    if not 0 <= n < 2**64:
        raise ValueError(f"Reading outside the checked range: {n}")
    return n > 7 and isprime(n)


def verify(row):
    """Return all 18 readings and the mask of new prime values in stretch four."""
    h, a, b, c, d = row
    if not (LOW < h <= HIGH and h % 6 == 1 and h == c*c + 3*d*d and isprime(h)):
        raise ValueError(f"Invalid scale or representation: {row}")
    if min(a, c, d) <= 0 or not INNER < max(a, abs(b)) <= OUTER:
        raise ValueError(f"Invalid coordinate or radius: {row}")

    def norm(m, r):
        return (m*a - 3*r*d)**2 + 3*(m*b + r*c)**2

    p, q = norm(1, -1), norm(1, 1)
    values = [p, q]
    for m in (5, 25, 125, 625):
        direct = [norm(m, r) for r in OFFSETS]
        via_pair = [5*(5-j)*p + 5*j*q - 12*h*j*(5-j) for j in range(1, 5)]
        if direct != via_pair:
            raise ValueError(f"Recurrence mismatch at m={m} for {row}")
        p, q = via_pair[1:3]
        values.extend(direct)

    first = values[:14]
    seen = {h, *first}
    if len(seen) != 15 or not all(map(reading_prime, first)):
        raise ValueError(f"First fourteen fail primality or distinctness: {row}")

    # In order of offsets, count each prime only on its first appearance.
    mask = []
    for n in values[14:]:
        mask.append(int(reading_prime(n) and n not in seen))
        seen.add(n)
    return values, mask


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", nargs="?", type=Path, default=DEFAULT_DATA)
    parser.add_argument("--csv", type=Path, help="Write a new file of exact readings")
    args = parser.parse_args()
    records = []
    for row in read_rows(args.input):
        values, mask = verify(row)
        radius = max(row[1], abs(row[2]))
        records.append((*row, radius, *values, *mask, sum(mask)))

    print(f"Verified {len(records):,} starts at {len({r[0] for r in records}):,} "
          f"distinct scales, with {14*len(records):,} prime readings.")
    print(f"Radii: {min(r[5] for r in records):,} to {max(r[5] for r in records):,}")
    print(f"Largest required reading: {max(max(r[6:20]) for r in records):,}")
    print(f"Largest tested reading: {max(max(r[6:24]) for r in records):,}")
    counts = Counter(r[-1] for r in records)
    for additional in range(5):
        print(f"{14 + additional} distinct primes including fourth-stretch "
              f"survivors: {counts[additional]:,} starts")
    for r in records:
        if r[-1] == 4:
            print("Full 18-prime witness:", *r[:5])
    if args.csv is not None:
        labels = ["h", "a", "b", "c", "d", "radius"]
        labels.extend(f"n{i}" for i in range(1, 19))
        labels.extend(f"new_prime_at_{r}" for r in OFFSETS)
        with args.csv.open("x", newline="", encoding="ascii") as f:
            writer = csv.writer(f, lineterminator="\n")
            writer.writerow([*labels, "new_primes"])
            writer.writerows(records)
    print("PASS: each listed start gave fourteen distinct primes and both formulas agree.")


if __name__ == "__main__":
    main()
