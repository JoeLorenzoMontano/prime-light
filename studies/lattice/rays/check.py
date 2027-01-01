"""Check archived results against independent arithmetic labels and direct sight lines."""
from fractions import Fraction
from math import gcd
import csv
from directions import CSV, LIMIT, rows


def expected():
    scores = [Fraction(0)] * (LIMIT + 1)
    marked = set()
    for p in range(2, LIMIT + 1):
        if p in marked:
            continue
        marked.update(range(2*p, LIMIT + 1, p))
        n, k = p, 1
        while n <= LIMIT:
            scores[n] = Fraction(1, k)
            n, k = n*p, k + 1
    return scores


if __name__ == "__main__":
    computed = list(rows())
    with CSV.open(encoding="utf8") as f:
        archived = list(csv.DictReader(f))
    assert len(computed) == len(archived) == LIMIT-1
    truth = expected()
    fails = []
    for r, saved in zip(computed, archived):
        assert {key: str(v) for key, v in r.items()} == saved
        n = r["n"]
        assert r["visible"] == sum(gcd(j, n) == 1 for j in range(1, n+1))
        assert r["visible_upper"] == sum(gcd(j, n) == 1 for j in range(n//2+1, n+1))
        assert r["score"] == r["full_difference"] == r["upper_difference"] == truth[n]
        if r["upper_alone"] != truth[n]:
            fails.append(n)
    print("Matched", LIMIT-1, "rows in all three readouts.")
    print("Primes", truth.count(1), "higher powers", sum(0 < x < 1 for x in truth),
          "mixed", truth[2:].count(0))
    print("Upper cone alone disagrees in", len(fails), "rows. First five", fails[:5])
    assert fails[0] == 2
