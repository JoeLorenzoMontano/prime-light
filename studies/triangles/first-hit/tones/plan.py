"""Fixed design for the paired comparison of the original Riemann tones."""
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

S, R, N = 2**18, 215519, 2048
SEED = 20270101211911
PAIRS = 20270101211912
T = 1420.0
HEIGHTS = ROOT.parents[1] / "lattice" / "spectra" / "zeros.csv"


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
    exclude("genuine/initial.txt",0,0)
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
    return ''.join(f'18 {h} {c} {d} 0 0 {R}\n' for h,c,d in rows)


def pairs(h, true, false):
    # Both inputs sorted by (radius,a,b).
    rng = Random(PAIRS+h)
    return rng.choice(true),rng.choice(false)


def tones():
    t = np.loadtxt(HEIGHTS,delimiter=',',skiprows=1)[:,1]
    assert len(t)==1000 and np.all(np.diff(t)>0) and t[-1]<T
    w = 1-np.cos(2*np.pi*t/T)
    return t,w/w.sum()


def score(ns,t,w):
    # One row of ten, larger score favored. Common normalization across readings.
    return -np.mean(np.sum(np.cos(np.log(np.asarray(ns,float))[:,None]*t)*w,axis=1))


if __name__ == '__main__':
    data = jobs(sample())
    if sys.argv[1:] == ['jobs']:
        sys.stdout.write(data)
    else:
        t,w = tones()
        print('S R N sample_seed pair_seed',S,R,N,SEED,PAIRS)
        print('jobs_sha256',sha256(data.encode('ascii')).hexdigest())
        print('tones_sha256',sha256(HEIGHTS.read_bytes()).hexdigest())
        print('heights',len(t),t[0],t[-1])
        print('prior_H1_H2',0.9457383,0.9482577)
