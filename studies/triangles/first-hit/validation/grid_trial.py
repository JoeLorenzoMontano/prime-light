"""Two-prime follow-up. Run with forecast before any search, then with measure."""
import argparse
import csv
import math
from pathlib import Path
import random

import numpy as np
from sympy import isprime

import grid
from design import intensity

SEED = 20270101803
CUTS = {13:(2,5,8,11), 17:(4,8,12,17), 21:(5,10,16,21), 25:(6,12,18,24)}
SIZE = 1024


def sample():
    rng = random.Random(SEED)
    for j in CUTS:
        s = 1 << j
        batch = {}
        while len(batch)<SIZE:
            c = rng.randint(1,2*s)
            d = rng.randint(1, math.isqrt(4*s*s//3))
            h = c*c+3*d*d
            if s*s<h<=4*s*s and isprime(h):
                batch[h] = (c,d)
        yield j,[(h,*batch[h]) for h in sorted(batch)]


def forecast():
    grid.direct_test()
    with open('grid_forecast.csv','w') as f:
        w = csv.writer(f,lineterminator='\n')
        w.writerow('j radius n continuous parity3 local'.split())
        for j,rows in sample():
            steps = np.array(rows,dtype=float)
            for r in CUTS[j]:
                pts = grid.candidates(r)
                logs = np.log(3*steps[:,0])**2
                rates = [intensity(steps,0,r,grid.C,32),
                         (3*grid.C*len(pts))/logs,
                         math.fsum(map(grid.weight,pts))/logs]
                w.writerow([j,r,len(rows),*[f'{-np.expm1(-v).sum():.7f}' for v in rates]])


def first(h,c,d,cap):
    # No parity or congruence filters. Compute the norms by expansion.
    best = cap+1
    for a in range(1,cap+1):
        for b in range(-cap,cap+1):
            r = max(a,abs(b))
            if r>=best:
                continue
            mid = a*a+3*b*b+3*h
            offset = 6*(b*c-a*d)
            p,q = mid+offset,mid-offset
            assert 7<min(p,q)<=max(p,q)<2**64
            if p!=q and p!=h and q!=h and isprime(p) and isprime(q):
                assert p==(a-3*d)**2+3*(b+c)**2 and q==(a+3*d)**2+3*(b-c)**2
                best = r
    return best


def measure():
    with open('grid_forecast.csv') as f:
        expected = list(csv.DictReader(f))
    assert len(expected)==16
    errors = {key:[] for key in ('continuous','parity3','local')}
    with open('grid_trial.csv','w') as f:
        w = csv.writer(f,lineterminator='\n')
        w.writerow('j radius n observed continuous parity3 local'.split())
        for j,rows in sample():
            distances = [first(h,c,d,max(CUTS[j])) for h,c,d in rows]
            for r in CUTS[j]:
                row = expected.pop(0)
                assert (j,r,SIZE)==tuple(int(row[k]) for k in ('j','radius','n'))
                obs = sum(d<=r for d in distances)
                for key in errors:
                    errors[key].append(abs(obs-float(row[key])))
                w.writerow([j,r,SIZE,obs,*[row[k] for k in errors]])
    for name,values in errors.items():
        print(name,'mean absolute error',f'{sum(values)/len(values):.4f}')


if __name__=='__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=['forecast','measure'])
    args = parser.parse_args()
    if args.action=='forecast':
        forecast()
    else:
        measure()
