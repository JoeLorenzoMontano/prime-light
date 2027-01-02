"""Exploratory products on all ten columns of the held-out sample."""
from fractions import Fraction
from math import log, ceil, prod
from multiprocessing import Pool
from os import getenv
import sys
from design import HERE, sample
from marks import values


def stage(n,p):
    if not p:
        return 0
    assert 997 < p <= n//p and n%p == 0 and p**3 > n
    # A fast guess, then certify both sides with integers.
    j = max(1,min(64,ceil(384*log(p)/log(n)-128)))
    t = p**384
    low = n**(127+j)
    assert low < t <= low*n
    return j


def reduce_scale(item):
    h,c,d,lines = item
    records = []
    for row in lines:
        a,b,*ps = row
        vals = values(h,c,d,a,b)
        ranks = [stage(n,p) or 65 for n,p in zip(vals,ps,strict=True)]
        records.append(ranks)
    x = sum(min(rr)==65 for rr in records)
    diagnostics = []
    for bins in [1,8,16,32,64]:
        stride = 64//bins
        death = [0]*(bins+1)
        flags = [[0]*10 for _ in range(bins+1)]
        for ranks in records:
            first = min(ranks)
            if first==65:
                continue
            k = 1+(first-1)//stride
            death[k] += 1
            for pos,j in enumerate(ranks):
                flags[k][pos] += j <= k*stride
        n = len(records)
        y = Fraction(n)
        for k in range(1,bins+1):
            if bins == 64 and k==64:
                diagnostics.append((63,n,y))
            if death[k]:
                assert 0 < max(flags[k]) <= death[k] <= n
                y *= Fraction(prod(n-f for f in flags[k]),n**10)
                n -= death[k]
        assert n==x
        diagnostics.append((bins,n,y))
    return h,len(records),x,diagnostics


def run(path):
    rows = {h:[] for h,c,d in sample()}
    with open(path) as file:
        for line in file:
            h,*rest = map(int,line.split())
            if len(rest)>1:
                rows[h].append(rest)
    with Pool(int(getenv('JOBS','4'))) as pool:
        reports = pool.map(reduce_scale,((h,c,d,rows[h]) for h,c,d in sample()),chunksize=8)
    with open(HERE/'counts.txt') as file:
        for line,(h,n,x,_) in zip(file,reports,strict=True):
            key,a,_,_,truth = map(int,line.split())
            assert (key,a,truth)==(h,n,x)
    print('intervals used actual_at_stop product absolute_vs_final false_empty false_hit stop_only_errors')
    for i in range(6):
        total = mae = Fraction(0)
        at_stop = miss = extra = stop_errors = 0
        for h,n,x,out in reports:
            k,count,y = out[i]
            total += y
            at_stop += count
            stop_errors += count>0 and x==0
            mae += abs(y-x)
            miss += x>0 and 2*y<1
            extra += x==0 and 2*y>=1
        print(64 if k==63 else k,k,at_stop,f'{float(total):.8f}',f'{float(mae):.8f}',miss,extra,stop_errors)


if __name__=='__main__':
    assert __debug__
    run(sys.argv[1])
