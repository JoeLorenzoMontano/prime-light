"""Exploratory count and occupancy diagnostic. Run from first-hit."""
from collections import Counter, defaultdict
import csv
from itertools import product
from math import comb, sqrt
from pathlib import Path
import sys

import numpy as np

sys.path.insert(0, str(Path("sample").resolve()))
from design import intensity
from intensity import forms, intensity_constant

if not __debug__:
    raise RuntimeError("Use Python with assertions enabled.")


def occupancy(lam, m):
    # Independent Poisson counts conditional on a total of m starts.
    q = lam / lam.sum()
    p = (1-q)**m
    cov = (1-q[:, None]-q[None, :])**m - np.outer(p, p)
    np.fill_diagonal(cov, p*(1-p))
    a, b = np.sum(q**2), np.sum(q**3)
    pairs = comb(m, 2)*a
    var = pairs*(1-a) + 6*comb(m, 3)*(b-a*a)
    return np.array([p.sum(), cov.sum(), pairs, var])


def check():
    # Exhaust all ways to place 0 through 5 starts with a small unequal law.
    q = np.array([.25, .25, .5])
    for m in range(6):
        moment = np.zeros(4)
        for indices in product(range(len(q)), repeat=m):
            empties = len(q)-len(set(indices))
            pairs = sum(comb(n, 2) for n in Counter(indices).values())
            moment += q[list(indices)].prod()*np.array([empties, empties**2, pairs, pairs**2])
        moment[1::2] -= moment[::2]**2
        assert np.allclose(moment, occupancy(q, m), rtol=0, atol=1e-12)


def main():
    check()
    path = Path("validation")
    bands = defaultdict(list)
    for line in (path/"bands.txt").read_text().splitlines():
        band, h, c, d = map(int, line.split())
        assert h == c*c + 3*d*d
        bands[band].append((h, c, d))
    boxes, caps = {}, {}
    for line in (path/"counts.txt").read_text().splitlines():
        j, h, k, cap, n, *raw = map(int, line.split())
        if k == 10:
            assert h not in boxes and len(raw) == 2*n
            boxes[h] = set(zip(raw[::2], raw[1::2]))
            assert len(boxes[h]) == n
            assert all(0 < a <= cap and abs(b) <= cap for a, b in boxes[h])
            assert caps.setdefault(j, cap) == cap
    readings = Counter((m*a-3*r*d)**2 + 3*(m*b+r*c)**2
                       for band in bands.values() for h, c, d in band
                       for a, b in boxes[h] for m, r in forms(2))
    print("Ten-prime readings", sum(readings.values()), "distinct", len(readings))
    assert sum(map(len, bands.values())) == len(boxes) == 2304
    with (path/"predictions.csv").open() as f:
        forecasts = [x for x in csv.DictReader(f) if x["k"] == "10" and
                     x["model"] in ("integrated", "sensitivity64")]
    c10, c14 = [intensity_constant(forms(i), 500000) for i in (2, 3)]
    print("nodes x starts modelStarts zStarts empty modelEmpty conditionalEmpty SD zEmpty pairs conditionalPairs SD zPairs")
    for nodes, model in [(32, "integrated"), (64, "sensitivity64")]:
        fourteen = 0.
        for mult in (.5, 1., 1.5, 2.):
            counts = np.zeros(9)
            for j, band in bands.items():
                row, = [x for x in forecasts if int(x["j"]) == j and x["model"] == model
                        and float(x["multiplier"]) == mult]
                r = int(row["radius"])
                steps = np.array(band, dtype=float)
                lam = intensity(steps, 2, r, c10, nodes)
                assert abs(lam.sum()-float(row["expected_starts"])) < 1e-5
                ns = [sum(max(a, abs(b)) <= r for a, b in boxes[h]) for h, _, _ in band]
                m, empty, pairs = sum(ns), ns.count(0), sum(comb(n, 2) for n in ns)
                counts[:5] += m, lam.sum(), empty, np.exp(-lam).sum(), pairs
                counts[5:] += occupancy(lam, m)
                if mult == 2.:
                    assert r == caps[j]
                    fourteen += intensity(steps, 3, r//5, c14, nodes).sum()
            m, lam, e, raw, pairs, ce, ve, cp, vp = counts
            print(nodes, mult, int(m), f"{lam:.3f} {(m-lam)/sqrt(lam):+.3f}", int(e),
                  f"{raw:.3f} {ce:.3f} {sqrt(ve):.3f} {(e-ce)/sqrt(ve):+.3f}", int(pairs),
                  f"{cp:.3f} {sqrt(vp):.3f} {(pairs-cp)/sqrt(vp):+.3f}")
        print(nodes, "fourteen-prime forecast inside one fifth of the 2x radius", f"{fourteen:.5f}")


if __name__ == "__main__":
    main()
