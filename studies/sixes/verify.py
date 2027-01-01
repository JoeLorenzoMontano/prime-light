"""Independent arithmetic and binary solution checks. --full repeats the segmented scan."""
import argparse
import csv
from fractions import Fraction
from math import isqrt

import numpy as np

from constants import coefficients
from count import FIELDS, FIRST, MAX, ROOT, SUMMARY, WEIGHTS, collect, summarize


def read(name, fields):
    with (ROOT/name).open() as f:
        reader = csv.reader(f)
        assert tuple(next(reader)) == fields
        return [tuple(map(int,row)) for row in reader]


def trial(numbers):
    """Trial division in batches, with no calls to the prime sieve used in the search."""
    x = np.asarray(numbers,dtype=np.int64)
    assert x.size and x.min() >= 2
    live = np.arange(x.size)
    a = x.ravel()
    for p in range(2,isqrt(int(x.max()))+1):
        if p>2 and p%2==0:
            continue
        if any(p%d==0 for d in range(3,isqrt(p)+1,2)):
            continue
        v = a[live]
        live = live[(v==p) | (v%p!=0)]
    out = np.zeros(x.size,dtype=np.int64)
    out[live] = 1
    return out.reshape(x.shape)


def decoder(weights):
    """Construct a decoder that receives only the vector of totals, no positions or labels."""
    d = len(weights)-1
    assert weights[-1]==1
    prefixes = np.arange(1<<d)
    values = ((prefixes[:,None] >> np.arange(d-1,-1,-1)) & 1) @ weights[:-1]
    def solve(totals):
        states = prefixes
        for t in totals:
            bit = t-values[states]
            indices = (bit==0)|(bit==1)
            states = (2*states[indices]+bit[indices]) % (1<<d)
        return len(states)
    return solve


def check_words(m, indices, records, labels):
    w = np.asarray(WEIGHTS[m])
    solve = decoder(w)
    for a,word in zip(indices,labels):
        totals = np.convolve(word,w,'valid')
        if a in records:
            _,_,first,spacing,mask,reported = records[a]
            assert first==a+60*(m-1) and spacing==60*m and (a+360)%7==0
            assert word[m-1::m].all()
            assert mask==sum(1<<j for j in range(m-1) if not any(word[j::m]))
            assert reported==1+mask.bit_count()
            for j in range(m-1):
                if mask>>j & 1:
                    y = word.copy()
                    y[m-1::m], y[j::m] = 0, 1
                    assert np.array_equal(np.convolve(y,w,'valid'),totals)
        else:
            assert not word[m-1::m].all()
            reported = 1
        assert solve(totals)==reported


def audit(m,rows,quick):
    records = {r[1]:r for r in rows if r[0]==m}
    assert len(records)==sum(r[0]==m for r in rows)
    assert all(FIRST<=a<=MAX for a in records)
    chosen = sorted(records)
    if quick:
        chosen = sorted(set(chosen[:8]+chosen[-2:]+[
            next(a for a,r in records.items() if r[-1]==s) for s in range(1,m+1)]))
    # Add a control sample including non-runs. Include the 7m-th slot for a final check.
    chosen = sorted(set(chosen+list(range(8,50))+[n for n in range(1201,1601,13)]))
    values = np.asarray(chosen)[:,None]+60*np.arange(7*m)
    labels = trial(values)
    check_words(m,chosen,records,labels[:,:-1])
    solve = decoder(np.asarray(WEIGHTS[m]))
    for full in labels:
        assert solve(np.convolve(full,WEIGHTS[m],'valid'))==1
    print(f'm={m}: {len(records)} archived runs, {len(chosen)} direct decoder checks before and after extension.')


def verify(full=False,quick=False):
    if not __debug__:
        raise RuntimeError('Run without -O')
    rows = read('runs.csv',FIELDS)
    assert rows==sorted(rows) and all(r[0] in WEIGHTS for r in rows)
    assert summarize(rows,MAX)==read('summary.csv',SUMMARY)
    assert collect(100000,stride=17171)==[r for r in rows if r[1]<=100000]
    if full:
        assert collect(MAX,stride=3_931_493)==rows
        print('Full scan with changed block boundaries reproduced all rows.')
    for m in WEIGHTS:
        audit(m,rows,quick)
    c = coefficients()
    assert [c[5,k]/c[4,k] for k in range(4)]==[
        1,Fraction(620104,464343),Fraction(215207558,106216369),Fraction(1540487029,372725320)]
    print('Conditional singular-series ratios verified by exact arithmetic.')


if __name__=='__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--quick',action='store_true',help='Check a sample of the archived labels and decoder counts')
    mode.add_argument('--full',action='store_true',help='Also repeat the billion-start scan')
    args = parser.parse_args()
    verify(args.full,args.quick)
