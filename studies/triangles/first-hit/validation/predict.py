"""Freeze new inputs and predictions. Run from validation with Python 3.12."""
import csv
import math
import random
import sys
from pathlib import Path

import numpy as np
from sympy import isprime

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / 'sample'))
from design import intensity
from intensity import intensity_constant, forms

BANDS = {12: 768, 18: 768, 23: 512, 26: 256}
SEED = 20270101417
MULTIPLIERS = (0.5, 1., 1.5, 2.)


def sample():
    rng = random.Random(SEED)
    for j, size in BANDS.items():
        s = 1 << j
        rows = {}
        while len(rows) < size:
            c = rng.randint(1, 2*s)
            d = rng.randint(1, math.isqrt(4*s*s//3))
            h = c*c + 3*d*d
            if s*s < h <= 4*s*s and isprime(h):
                rows[h] = (c, d)
        yield j, [(h, *rows[h]) for h in sorted(rows)]


def forecasts():
    constants = [intensity_constant(forms(q), 500000) for q in range(3)]
    with open('bands.txt','w') as out, open('predictions.csv','w') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow('j k n model multiplier median radius expected_scales expected_starts expected_pairs sd_scales'.split())
        for j, rows in sample():
            for row in rows:
                print(j, *row, file=out)
            steps = np.array(rows, dtype=float)
            for q, constant in enumerate(constants):
                def means(r, mode):
                    return intensity(steps, q, r, constant, mode)
                for name, mode in [('leading',0),('central',1),('integrated',32)]:
                    lo, hi = 0., (24., 12000., 650000.)[q]
                    assert np.exp(-means(hi, mode)).mean() < 0.5
                    for _ in range(30):
                        mid = (lo + hi) / 2
                        if np.exp(-means(mid, mode)).mean() > 0.5:
                            lo = mid
                        else:
                            hi = mid
                    median = (lo + hi) / 2
                    for x in (MULTIPLIERS if mode == 32 else (1.,)):
                        r = math.floor(median*x)
                        for label, order in ([(name,mode), ('sensitivity64',64)] if mode==32 else [(name,mode)]):
                            lam = means(r, order)
                            p = -np.expm1(-lam)
                            w.writerow([j, 4*q+2, len(rows), label, x, f'{median:.7f}', r,
                                        *[f'{v:.7f}' for v in (p.sum(), lam.sum(), (lam**2).sum()/2,
                                                               np.sqrt(np.sum(p*(1-p))))]])
                    if mode == 32:
                        print(j, 4*q+2, 'primary median', median, flush=True)


if __name__ == '__main__':
    forecasts()
