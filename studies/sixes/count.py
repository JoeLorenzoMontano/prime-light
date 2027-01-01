"""Enumerate six-prime runs and classify them using the exact period criterion."""
import argparse
import csv
from math import isqrt
from pathlib import Path

import numpy as np

WEIGHTS = {4:(1,3,5,6,5,3,1), 5:(1,4,10,19,29,37,40,37,29,19,10,4,1)}
FIRST = 8
TAIL = 60*34
MAX = 10**9
ROOT = Path(__file__).resolve().parent
FIELDS = ('m','start','first_prime','spacing','empty_mask','solutions')


def primes(limit):
    flags = np.ones(limit+1, dtype=bool)
    flags[:2] = False
    for p in range(2, isqrt(limit)+1):
        if flags[p]:
            flags[p*p::p] = False
    return flags


def blocks(limit, stride=5_000_000):
    """All starts in [lo,hi], with flags[i] recording primality of lo+i."""
    base = list(map(int,np.flatnonzero(primes(isqrt(limit+TAIL)))))
    for lo in range(FIRST,limit+1,stride):
        hi = min(limit,lo+stride-1)
        flags = np.ones(hi-lo+1+TAIL,dtype=bool)
        for p in base:
            if p*p > hi+TAIL:
                break
            flags[max(p*p-lo,(-lo)%p)::p] = False
        yield lo, hi, flags


def runs(lo, hi, flags, m):
    """Check every start, without a wheel or any residue pruning."""
    n = hi-lo+1
    first, step = 60*(m-1), 60*m
    is_run = flags[first:first+n].copy()
    for j in range(1,6):
        offset = first+step*j
        is_run &= flags[offset:offset+n]
    ix = np.flatnonzero(is_run)
    b = flags[ix[:,None]+60*np.arange(7*m-1)]
    assert np.all((lo+ix+360)%7==0)
    assert b[:,m-1::m].all()
    mask = sum((~b[:,c::m].any(axis=1))*(1<<c) for c in range(m-1))
    return [(m, a, a+first, step, empty, 1+empty.bit_count())
            for a, empty in zip((lo+ix).tolist(), mask.tolist())]


def collect(limit, stride=5_000_000):
    rows = []
    for lo, hi, flags in blocks(limit,stride):
        for m in WEIGHTS:
            rows.extend(runs(lo,hi,flags,m))
    return sorted(rows)


def summarize(rows,limit):
    data = []
    for m in WEIGHTS:
        for n in sorted({limit} | {10**p for p in range(5,11) if 10**p<=limit}):
            counts = [0]*5
            for k,a,_,_,_,sol in rows:
                if k==m and a<=n:
                    counts[sol-1]+=1
            data.append((m,n,sum(counts),sum(counts[1:]),*counts))
    return data


def write(path,header,rows):
    with path.open('w',newline='') as f:
        writer = csv.writer(f,lineterminator='\n')
        writer.writerow(header)
        writer.writerows(rows)


SUMMARY = ('m','max_start','runs','ambiguous','one','two','three','four','five')
if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--limit',type=int,default=MAX)
    parser.add_argument('--out',type=Path,default=Path('out'))
    parser.add_argument('--stride',type=int,default=5_000_000)
    args=parser.parse_args()
    if args.limit<FIRST or args.stride<=0:
        parser.error('Require limit >= 8 and positive stride')
    rows=collect(args.limit,args.stride)
    table=summarize(rows,args.limit)
    args.out.mkdir(parents=True,exist_ok=True)
    write(args.out/'runs.csv',FIELDS,rows)
    write(args.out/'summary.csv',SUMMARY,table)
    for line in [SUMMARY]+table:
        print(*line)
