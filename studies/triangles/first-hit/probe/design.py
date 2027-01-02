"""Fix a new scale sample, radius and forecasts independently of the sieve."""
import math
import sys
from pathlib import Path
from math import isqrt
from random import Random

import numpy as np
from sympy import isprime

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"paired"))

J, R, SIZE, SEED = 18, 215519, 1024, 20270101941


def sample():
    rng = Random(SEED)
    s = 1 << J
    old = {int(r.split()[1]) for r in (Path(__file__).resolve().parents[1]/"validation/bands.txt").read_text().splitlines()}
    rows = {}
    while len(rows) < SIZE:
        c = rng.randint(1, 2*s)
        d = rng.randint(1, isqrt(4*s*s//3))
        h = c*c+3*d*d
        if s*s < h <= 4*s*s and h not in old and isprime(h):
            rows[h] = (c, d)
    return [(h, *rows[h]) for h in rows]


def jobs(rows):
    return ''.join(f'{J} {h} {c} {d} 0 0 {R}\n' for h,c,d in rows)


if __name__=='__main__':
    import hashlib
    from inputs import rates
    rows=sample()
    if sys.argv[1:]==['jobs']:
        print(jobs(rows),end='')
    else:
        print('input',hashlib.sha256(jobs(rows).encode()).hexdigest())
        slots=Path(__file__).with_name('slots.txt').read_bytes()
        assert len(slots.split())==SIZE and all(0<=int(x)<10 for x in slots.split())
        print('slots',hashlib.sha256(slots).hexdigest())
        lam=rates(rows,R,0,64)
        print('starts and covered',f'{lam.sum():.5f}',f'{-np.expm1(-lam).sum():.5f}')
        print('beta expected_A expected_linear expected_quadratic total_first expected_flags')
        for beta in (.47,.475,.49):
            q=math.log((1-beta)/beta)
            occupied=-np.expm1(-lam*(1+q)**10).sum()
            print(beta, *[f'{x:.5f}' for x in (lam.sum()*(1+q)**10,
                  lam.sum()*(1+q)**9*(1-9*q),lam.sum()*(1+q)**8*(1-8*q),occupied,occupied*q/(1+q))])
