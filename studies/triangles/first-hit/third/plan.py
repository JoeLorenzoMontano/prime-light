"""Independent fixed samples for a test at 34 percent of each list."""
from math import isqrt
from pathlib import Path
from random import Random
from sys import argv
from sympy import isprime

ROOT=Path(__file__).resolve().parents[1]
BANDS={18:(1024,215519,202701019812),19:(2048,252000,202701019813)}

def sample(j):
    count,radius,seed=BANDS[j]
    def used(name,skip,k):
        return {int(s.split()[k]) for s in (ROOT/name).read_text().splitlines()[skip:]}
    old=used('rank/ranks.txt',1,1)|used('rank/follow.txt',1,0)|used('validation/bands.txt',0,1)
    assert len(old)==4096+2304
    rng=Random(seed)
    s=1<<j
    rows=[]
    while len(rows)<count:
        c,d=rng.randint(1,2*s),rng.randint(1,isqrt(4*s*s//3))
        h=c*c+3*d*d
        if s*s<h<=4*s*s and h not in old and isprime(h):
            old.add(h)
            rows.append((h,c,d))
    return rows

if __name__=='__main__':
    j=int(argv[1])
    for row in sample(j):
        print(j,*row,0,0,BANDS[j][1])
