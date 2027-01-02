"""Unfitted forecasts for the ten-position survival curve."""
from hashlib import sha256
from math import isqrt
from pathlib import Path
from random import Random
import sys

import numpy as np
from sympy import isprime

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT / 'paired'))
from inputs import C, rates

S, R, N = 2**20, 190000, 3072
SEED = 20270101233611


def sample():
    def exclude(name, skip, col):
        for line in (ROOT/name).read_text().splitlines()[skip:]:
            used.add(int(line.split()[col]))
    used = set()
    for x in ('sample/bands.txt','validation/bands.txt'):
        exclude(x,0,1)
    for x in ('third/lists18.txt','third/lists19.txt','rank/follow.txt'):
        exclude(x,1,0)
    exclude('rank/ranks.txt',1,1)
    exclude('probe/positions18.txt',0,0)
    for line in (ROOT/'endpoint/fresh/late.txt').read_text().splitlines()[1:]:
        if len(line.split()) == 1:
            used.add(int(line))
    for name in ("successive/counts.txt","halves/counts.txt","columns/counts.txt","genuine/initial.txt"):
        exclude(name,0,0)
    rng = Random(SEED)
    rows = []
    while len(rows) < N:
        c,d = rng.randint(1,2*S), rng.randint(1,isqrt(4*S*S//3))
        h = c*c+3*d*d
        if S*S < h <= 4*S*S and h not in used and isprime(h):
            used.add(h)
            rows.append((h,c,d))
    return rows


def jobs(rows):
    return ''.join(f'20 {h} {c} {d} 0 0 {R}\n' for h,c,d in rows)


def forecast(rows):
    h = np.array([h for h,c,d in rows],dtype=float)
    leading = 2*C*R**2/np.log(h)**10
    table = [('leading',leading)]
    for order in (32,64,96):
        table.append((f'integral{order}',rates(rows,R,0,order)))
    print('S R N seed',S,R,N,SEED)
    print('jobs_sha256',sha256(jobs(rows).encode('ascii')).hexdigest())
    print('C10',f'{C:.8f}')
    print('model hits ordered_pairs covered')
    for name,lam in table:
        print(name,*(f'{x:.6f}' for x in (lam.sum(),(lam**2).sum(),-np.expm1(-lam).sum())))


if __name__ == '__main__':
    rows = sample()
    if sys.argv[1:] == ['jobs']:
        sys.stdout.write(jobs(rows))
    else:
        forecast(rows)
