"""Exact matched controls. Python 3.10+, NumPy, no network or additional data."""
from collections import Counter, defaultdict
import csv
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
from statistics import median
import sys

import numpy as np


def prime(n):
    return n > 1 and all(n % i for i in range(2, isqrt(n) + 1))


def divisor_sum(n):
    return sum(i + (n//i if i*i != n else 0)
               for i in range(1, isqrt(n) + 1) if n % i == 0)


def nearest(a, sign, want_prime):
    # Solve both congruences by preserving 1 mod 8 and stepping by 8.
    offset = next(x for x in range(-320, 328, 8) if (a+x-sign*a) % 81 == 0)
    for block in range(100):
        candidates = {a+offset-648*block, a+offset+648*block}
        for n in sorted(candidates, key=lambda x: (abs(x-a), x)):
            if prime(n) == want_prime and isqrt(n)**2 != n:
                assert n % 8 == 1 and n % 81 == sign*a % 81
                return n
    raise ValueError('No match within range')


def anchors():
    selected = {}
    for p in range(2001, 3001, 2):
        if prime(p):
            selected.setdefault(p*p % 81, p*p)
    assert set(selected) == set(range(1, 81, 3))
    return sorted(selected.values())


def plus(x, n, rule, a, M=81):
    if rule == 'opposite':
        # For B, choose a nearly balanced even sign function
        # given by a centered interval. The choice at zero adjusts parity.
        b = M // 3
        u = (x//3) % b
        return (min(u, b-u) <= b//4 if x % 3 == 0 else (x*x-2*n) % 9 == 0)
    r = 4*(a if rule == 'frozen' else n)-x*x
    return r % 3 == 1 or r % 27 == 18 or r % 81 == 0


def theory(n, rule, a, M=81):
    counts = Counter({(0, 0): 1})
    for _ in range(4):
        nxt = Counter()
        for x in range(M):
            bit = plus(x, n, rule, a, M)
            for (total, j), c in counts.items():
                nxt[(total+x*x) % M, j+bit] += c
        counts = nxt
    bins = [counts[4*n % M,j] for j in range(5)]
    assert sum(bins) == 8*M**3//9
    return bins


def direct(n, rule, a):
    """Small independent ordered quartet enumeration."""
    K = (isqrt(4*n-3)+1)//2
    t = [k*(k+1)//2 for k in range(K)]
    case = [int(plus(2*k+1, n, rule, a)) for k in range(K)]
    hist = [0]*5
    for i,x in enumerate(t):
        for j,y in enumerate(t):
            for k,z in enumerate(t):
                for l,w in enumerate(t):
                    if x+y+z+w == n//2:
                        hist[case[i]+case[j]+case[k]+case[l]] += 1
    return hist


def matched_bins(values, rule, a):
    """Share pair tables over targets using identical signs, never over labels."""
    limit = max(values)//2
    k = np.arange((isqrt(8*limit+1)+1)//2, dtype=np.int32)
    assert len(k) < 3200 and len(k)**4 < 2**63
    t = k*(k+1)//2
    n = values[0]
    assert all(v % 81 == n % 81 for v in values)
    bits = np.array([int(plus(2*int(i)+1, n, rule, a)) for i in k])
    # A pair sum has at most len(k) ordered representations (fixed first mode).
    # Use int16 for storage and int64 for the final inner products.
    pairs = np.zeros((3,limit+1), dtype=np.int16)
    for i,x in enumerate(t):
        stop = np.searchsorted(t, limit-x, side='right')
        pairs[bits[i]+bits[:stop],x+t[:stop]] += 1  # second indices are distinct
    for v in values:
        j = v//2
        result = [0]*5
        # Work in blocks so the reverse-coefficient product needs bounded scratch.
        for offset in range(0,j+1,32768):
            end = min(offset+32768,j+1)
            left = pairs[:,offset:end].astype(np.int64)
            right = pairs[:,j+1-end:j+1-offset][:,::-1].astype(np.int64)
            z = left @ right.T
            for u in range(3):
                for w in range(3):
                    result[u+w] += int(z[u,w])
        assert sum(result) == divisor_sum(v)
        yield v,result


def variance(hist):
    n = sum(hist)
    mu = F(sum((2*i-4)*c for i,c in enumerate(hist)), n)
    return F(sum((2*i-4)**2*c for i,c in enumerate(hist)), n) - mu*mu


def tv(h, prediction):
    return sum(abs(F(x,sum(h))-F(y,sum(prediction))) for x,y in zip(h,prediction))/2


def quick():
    for n in range(1,146,2):
        for rule in ('anchor','frozen','opposite'):
            assert next(matched_bins([n],rule,25))[1] == direct(n,rule,25)
    for M in (9,27,81):
        for n in range(2,M,3):
            assert variance(theory(n,'opposite',1,M)) == F(50,9)-F(18,M*M)
    print('Checked 219 small counts and all opposite classes at periods 9, 27 and 81.')


def experiment():
    seen = set()
    for a in anchors():
        for sign in (1,-1):
            value_type = {nearest(a,sign,True):'prime',nearest(a,sign,False):'nonsquare'}
            if sign==1:
                value_type[a] = 'square'
            assert not seen.intersection(value_type)
            seen.update(value_type)
            for rule in (('anchor',) if sign==1 else ('anchor','frozen','opposite')):
                h0 = theory(sign*a,rule,a)
                if sign==1:
                    assert h0 == [165680,115968,29184,70192,91368]
                for v,h in matched_bins(list(value_type),rule,a):
                    if sign==-1 and rule=='anchor':
                        assert h[2] == sum(h)
                    yield dict(anchor=a,n=v,kind=value_type[v],norm_mod_3=v%3,rule=rule,
                               **{f'N{i}':w for i,w in enumerate(h)},
                               **{f'M{i}':w for i,w in enumerate(h0)},
                               variance=f'{float(variance(h)):.10f}',
                               prediction=f'{float(variance(h0)):.10f}',
                               tv=f'{float(tv(h,h0)):.10f}')
    assert len(seen) == 135


def summarize(rows):
    groups = defaultdict(list)
    for row in rows:
        groups[row['norm_mod_3'],row['rule'],row['kind']].append(row)
    print('Group, size, min V, median V, max V, predicted V, max TV')
    for key,group in sorted(groups.items()):
        x = [float(r['variance']) for r in group]
        print(key,len(x),min(x),median(x),max(x),set(r['prediction'] for r in group),
              max(float(r['tv']) for r in group))
        assert len(x)==27
    print('Largest distance from anchor',max(abs(r['n']-r['anchor']) for r in rows))
    print('Largest relative distance',max(abs(r['n']/r['anchor']-1) for r in rows))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without -O')
    quick()
    if '--quick' not in sys.argv:
        results = list(experiment())
        summarize(results)
        path = Path(__file__).with_suffix('.csv')
        if '--write' in sys.argv:
            with path.open('w',newline='') as f:
                writer = csv.DictWriter(f,results[0],lineterminator='\n')
                writer.writeheader()
                writer.writerows(results)
        else:
            with path.open() as f:
                assert list(csv.DictReader(f)) == [dict((k,str(v)) for k,v in r.items()) for r in results]
            print('All archived rows match.')
