"""Generate a ten-prime holdout. No outcome files are read or changed."""
import csv
import math
import random
import sys
from pathlib import Path

import numpy as np
from sympy import isprime

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "sample"))
from design import intensity
from intensity import forms, intensity_constant

BANDS = {13: 640, 17: 640, 20: 512, 24: 192, 27: 64}
SEED = 20270101531
C = intensity_constant(forms(2), 500000)


def draw():
    rng = random.Random(SEED)
    for j, size in BANDS.items():
        s = 1 << j
        rows = {}
        while len(rows) < size:
            c = rng.randint(1, 2*s)
            d = rng.randint(1, math.isqrt(4*s*s//3))
            h = c*c + 3*d*d
            if s*s < h <= 4*s*s and isprime(h):
                rows[h] = (c,d)
        yield j, [(h,*rows[h]) for h in sorted(rows)]


def rates(rows, radius, order=32):
    return intensity(np.array(rows, dtype=float), 2, radius, C, order)


def median(rows, order):
    lo, hi = 0., 675000.
    assert np.mean(np.exp(-rates(rows, hi, order))) < .5
    for _ in range(32):
        r = (lo+hi)/2
        if np.mean(np.exp(-rates(rows, r, order))) > .5:
            lo = r
        else:
            hi = r
    return (lo+hi)/2


def generate():
    with open("scales.txt","w") as out, open("forecast.csv","w") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow("j,n,cutoff,radius,starts,empty,sd_empty,starts64,empty64".split(","))
        for j,rows in draw():
            for row in rows:
                print(j,*row,file=out)
            m = median(rows,32)
            print(j,len(rows),m,flush=True)
            for key,r in [("leading",median(rows,0)), ("half",m/2), ("median",m),
                          ("onehalf",1.5*m), ("double",2*m)]:
                r = math.floor(r)
                l = rates(rows,r)
                l64 = rates(rows,r,64)
                p = np.exp(-l)
                w.writerow([j,len(rows),key,r,*[f"{v:.6f}" for v in
                           (l.sum(),p.sum(),np.sqrt((p*(1-p)).sum()),l64.sum(),np.exp(-l64).sum())]])


if __name__ == "__main__":
    generate()
