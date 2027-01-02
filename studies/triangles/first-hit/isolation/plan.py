"""Fix a new scale sample, radius and forecasts independently of the sieve."""
import sys
from pathlib import Path
from math import isqrt
from random import Random

import numpy as np
from sympy import isprime

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"paired"))
from inputs import rates

J, R, SIZE, SEED = 19, 252000, 1024, 20270101809


def sample():
    rng = Random(SEED)
    s = 1 << J
    rows = {}
    while len(rows) < SIZE:
        c = rng.randint(1, 2*s)
        d = rng.randint(1, isqrt(4*s*s//3))
        h = c*c+3*d*d
        if s*s < h <= 4*s*s and isprime(h):
            rows[h] = (c, d)
    return [(h, *rows[h]) for h in rows]


if __name__ == "__main__":
    rows = sample()
    if sys.argv[1:] == ["jobs"]:
        for i, row in enumerate(rows):
            print(J, *row, int(i < 64), 0, R)
    else:
        print("j radius scales quadrature expected_starts expected_covered")
        for order in (32, 64):
            lam = rates(rows, R, 0, order)
            print(J, R, SIZE, order, f"{lam.sum():.6f}", f"{-np.expm1(-lam).sum():.6f}")
