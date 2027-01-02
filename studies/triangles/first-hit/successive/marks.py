"""Audit the two traces and rebuild the first-failure experiments."""
from collections import Counter
from fractions import Fraction
from math import prod
from pathlib import Path
import sys

from design import HERE, sample
sys.path.insert(0, str(HERE.parent / 'halves'))
from plan import sample as training
from extract_halves import values


def mark(v, p, bins):
    """Return the 1-based failure index. Zero denotes a prime."""
    if not p:
        return 0
    assert v % p == 0 and 997 < p <= v//p and p**3 > v
    # Compare p^(6b) to v^(2b+j) exactly, including marks at the square root.
    lo, hi = 0, bins
    lhs = p**(6*bins)
    while lo+1 < hi:
        mid = (lo+hi)//2
        if lhs <= v**(2*bins+mid):
            hi = mid
        else:
            lo = mid
    return hi


def read(path, steps, bins):
    info = {h:(c,d) for h,c,d in steps}
    seen = {h:set() for h in info}
    data = {h:[] for h in info}
    hits = {h:[] for h in info}
    done = set()
    with open(path) as trace:
        for line in trace:
            h,a,*tail = map(int,line.split())
            assert h in info and h not in done
            if not tail:
                assert a >= len(seen[h])
                done.add(h)
                continue
            b,*ps = tail
            assert len(ps) == 10 and (a,b) not in seen[h]
            seen[h].add((a,b))
            if any(ps[:4]):
                continue
            ns = values(h,*info[h],a,b)
            marks = tuple(mark(v,p,bins) for v,p in zip(ns[4:],ps[4:],strict=True))
            data[h].append(marks)
            if not any(marks):
                hits[h].append((a,b))
    assert done == info.keys()
    return data,hits,seen


def stages(rows,bins,stride):
    """Number entering and leaving, per-column flags, within-row pairs."""
    losses = Counter()
    pairs = Counter()
    cols = [[0]*6 for _ in range(bins+1)]
    for marks in rows:
        early = min((m for m in marks if m),default=0)
        if not early:
            continue
        j = (early-1)//stride + 1
        losses[j] += 1
        count = 0
        for pos,m in enumerate(marks):
            if m and (m-1)//stride + 1 == j:
                cols[j][pos] += 1
                count += 1
        assert count
        pairs[j] += count*(count-1)//2
    n = len(rows)
    for j in range(1,bins+1):
        if losses[j]:
            yield j,n,n-losses[j],cols[j],pairs[j]
        n -= losses[j]
    assert n == sum(not any(m) for m in rows)


def train(path,out):
    data,hits,seen = read(path,training(),8)
    with open(HERE.parent/'halves'/'counts.txt') as f:
        for line in f:
            h,a,_,_,x,*_ = map(int,line.split())
            assert len(seen[h]) == a and len(hits[h]) == x
    rows = [r for rs in data.values() for r in rs]
    assert len(rows) == 86808
    with open(out/'train.txt','w') as f:
        for j,n,after,cols,pairs in stages(rows,8,1):
            print(j,n,after,*cols,pairs,file=f)


def evaluate(path,out):
    steps = sample()
    data,hits,seen = read(path,steps,64)
    with open(out/'counts.txt','w') as f, open(out/'witnesses.txt','w') as g:
        for h,c,d in steps:
            print(h,len(seen[h]),len(data[h]),sum(all(m==0 or m>32 for m in ms)
                  for ms in data[h]),len(hits[h]),file=f)
            print(c,d,*(v for pair in sorted(hits[h]) for v in pair),file=g)
    with open(out/'mesh.txt','w') as f, open(out/'endpoint.txt','w') as g:
        print('bins total_product absolute_error max_path_error false_empty false_hit',file=g)
        print('bins active_stages signed_error absolute_error row_pairs column_cross_over_n bound',file=f)
        for bins in (1,2,4,8,16,32,64):
            active = rp = 0
            signed = absolute = cross = bound = Fraction(0)
            pred = mae = path = Fraction(0)
            miss = extra = 0
            for h,rows in data.items():
                y = Fraction(len(rows))
                distance = budget = Fraction(0)
                for j,n,live,cols,pairs in stages(rows,bins,64//bins):
                    active += 1
                    e = live - Fraction(prod(n-v for v in cols),n**5)
                    q = Fraction(sum(v*w for i,v in enumerate(cols) for w in cols[i+1:]),n)
                    assert -q <= e <= pairs
                    signed += e
                    absolute += abs(e)
                    cross += q
                    rp += pairs
                    bound += max(q,pairs)
                    y *= (live-e) / n
                    budget += abs(e)
                    distance = max(distance,abs(live-y))
                x = len(hits[h])
                assert abs(x-y) <= distance <= budget
                pred += y
                mae += abs(x-y)
                path += distance
                miss += x>0 and 2*y<1
                extra += x==0 and 2*y>=1
            print(bins,f'{float(pred):.8f}',f'{float(mae):.8f}',f'{float(path):.8f}',
                  miss,extra,file=g)
            print(bins,active,f'{float(signed):.8f}',f'{float(absolute):.8f}',rp,
                  f'{float(cross):.8f}',f'{float(bound):.8f}',file=f)


if __name__ == '__main__':
    assert __debug__
    kind,path,out = sys.argv[1:]
    {'train':train,'evaluate':evaluate}[kind](path,Path(out))
