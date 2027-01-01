"""Choose h first. Exact one-row experiment with an odd sieve and trial-division checks."""
import argparse
import json
from math import gcd, isqrt
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
OUT = HERE.parents[2] / "scales.js"
LABELS = [(1,-1),(1,1),(5,-3),(5,-1),(5,1),(5,3)]
LIMITS = [70,140,280,560,1120,2240,3360]


def prime(n):
    return n > 1 and all(n % p for p in range(2, isqrt(n)+1))


def multipliers():
    result = {}
    for d in range(1,58):
        for c in range(1,101):
            h = c*c+3*d*d
            if 7 < h <= 10000 and prime(h):
                assert h not in result and gcd(c,3*d) == 1 and (c+d)%2
                result[h] = (c,d)
    assert sorted(result) == [h for h in range(13,10001,6) if prime(h)]
    return sorted(result.items())


def sieve(bound):
    # Store all positive odd numbers 2i+1, including bound if odd.
    good = np.ones((bound+1)//2, dtype=bool)
    good[0] = False
    for p in range(3,isqrt(bound)+1,2):
        if good[p//2]:
            good[p*p//2::p] = False
    return good


def values(a,b,c,d):
    # Start at the left endpoint. Stretch the segment then step along it.
    x,y,u,v = a+3*d,b-c,-6*d,2*c
    def norm(x,y):
        return x*x+3*y*y
    return [norm(x,y),norm(x+u,y+v)] + [norm(5*x+j*u,5*y+j*v) for j in range(1,5)]


def compute():
    r = LIMITS[-1]
    # A,B divisible by 7 and same parity, 3 does not divide A.
    grid = np.arange(-r,r+1,7,dtype=np.int64)
    a,b = np.meshgrid(grid[grid>0],grid)
    keep = ((a+b)%2==0) & (a%3!=0)
    a,b = a[keep],b[keep]
    good = sieve((5*r+3*3*58)**2+3*(5*r+3*100)**2)
    rows = []
    second = []
    for h,(c,d) in multipliers():
        x,y = a,b
        for m,k in LABELS:
            n = (m*x-3*k*d)**2+3*(m*y+k*c)**2
            keep = good[n//2] & (n>7) & (n!=h)
            x,y = x[keep],y[keep]
        nums = np.sort(np.array(values(x,y,c,d)),axis=0)
        keep = np.all(nums[1:]>nums[:-1],axis=0)
        x,y = x[keep],y[keep]
        for aa,bb in zip(x.tolist(),y.tolist()):
            p,q = values(aa,bb,c,d)[3:5]
            more = [25*p+5*j*(q-p-12*h)+12*h*j*j for j in range(1,5)]
            if all(prime(n) and n>7 for n in more) and len(set([h]+values(aa,bb,c,d)+more))==11:
                second.append([h,aa,bb])
        size = np.maximum(x,abs(y))
        counts = [int((size<=r0).sum()) for r0 in LIMITS]
        pair = []
        if len(size):
            i = size.argmin()
            pair = [int(x[i]),int(y[i])]
        rows.append([h,c,d,counts,pair])
    return dict(limits=LIMITS, rows=rows, second=second)


def check(data):
    assert data['limits']==LIMITS
    rows = data['rows']
    assert [(h,(c,d)) for h,c,d,_,_ in rows]==multipliers()
    for h,c,d,counts,pair in rows:
        assert len(counts)==len(LIMITS) and counts==sorted(counts) and min(counts)>=0
        assert bool(counts[-1])==bool(pair)
        if pair:
            a,b = pair
            assert a>0 and all(bool(n)==(max(a,abs(b))<=r) for r,n in zip(LIMITS,counts))
            ns = values(a,b,c,d)
            assert h not in ns and len(set(ns))==6 and all(n>7 and prime(n) for n in ns)
        # Independent tiny-box scan, without the divisibility-by-seven filter, for a sample.
        if h<=199:
            total = 0
            for a in range(1,71):
                for b in range(-70,71):
                    ns = values(a,b,c,d)
                    if h not in ns and len(set(ns))==6 and all(n>7 and prime(n) for n in ns):
                        total += 1
            assert total==counts[0]
    scales = {h:(c,d) for h,c,d,_,_ in rows}
    for h,a,b in data["second"]:
        c,d = scales[h]
        ns = values(a,b,c,d) + [(25*a-3*k*d)**2+3*(25*b+k*c)**2 for k in (-3,-1,1,3)]
        assert all(prime(n) and n>7 for n in ns) and len(set([h]+ns))==11
    print("Second round",len(data["second"]),len(set(row[0] for row in data["second"])))
    for i,r in enumerate(LIMITS):
        x = [row[3][i] for row in rows]
        print(r,sum(v>0 for v in x),'of',len(rows),'total',sum(x),'range',min(x),max(x))


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions.')
    cli = argparse.ArgumentParser()
    cli.add_argument('--write', action='store_true')
    cli.add_argument('--rerun', action='store_true')
    args = cli.parse_args()
    prefix = 'const scaleData='
    if args.rerun or args.write:
        data = compute()
    else:
        data = json.loads(OUT.read_text().strip()[len(prefix):-1])
    check(data)
    content = prefix + json.dumps(data,separators=(',',':')) + ';\n'
    if args.write:
        OUT.write_text(content)
    assert OUT.read_text()==content
    print('Checked all saved six-prime witnesses and sampled small-box totals.')
