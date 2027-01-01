"""Extract the small period-three imbalance without reading primes or divisor labels."""
import csv
from pathlib import Path
import sys
import math
import numpy as np
from scipy.fft import rfft,irfft

N=12_000_001
ROOT=Path(__file__).resolve().parent


def coefficients(n):
    # For k with x=2k+1 divisible by three, T_k ≡ 1 mod 3.
    # Track t=floor(T_k/3) in both groups. Three positives add one extra bin.
    top=(n-1)//6
    size=1<<(4*top+1).bit_length()
    k=np.arange((math.isqrt(4*n-3)+1)//2)
    t=k*(k+1)//2
    assert np.all(t%3==((2*k+1)%3==0))
    def spectrum(value):
        a=np.zeros(size)
        a[t[t%3==value]//3]=1
        return rfft(a)
    def take(a,count):
        approx=irfft(a,n=size,overwrite_x=True)[:count]
        rounded=np.rint(approx)
        assert np.max(np.abs(approx-rounded))<1e-5
        return rounded.astype(np.int64)
    a=spectrum(0)
    zero=take(a**4,top+1)
    b=spectrum(1)
    b**=3
    b*=a
    del a
    three=np.zeros(top+1,dtype=np.int64)
    three[1:]=4*take(b,top)
    assert zero.min()>=0 and three.min()>=0
    return zero,three


def exact_trace(top):
    # Euler times Jacobi. Each fixed k has distinct pentagonal indices.
    j=np.arange(-math.isqrt(top)-1,math.isqrt(top)+2,dtype=np.int64)
    indices=j*(3*j+1)//2
    signs=1-2*(j%2)
    result=np.zeros(top+1,dtype=np.int64)
    for k in range((math.isqrt(8*top+1)+1)//2):
        t=k*(k+1)//2
        mask=indices<=top-t
        result[indices[mask]+t]+=signs[mask]*((-1)**k*(2*k+1))
    return result


def labels(n):
    prime=np.ones(n+1,dtype=bool)
    prime[:2]=False
    for x in range(2,math.isqrt(n)+1):
        if prime[x]:
            prime[x*x::x]=False
    return prime


def lattice(n,prime):
    # Independent check. The sign is fixed by A ≡ 1 (mod 3).
    result=np.zeros((n-1)//6+1,dtype=np.int64)
    for b in range(1,math.isqrt(n//3)+1):
        a=np.arange(1,math.isqrt(n-3*b*b)+1,dtype=np.int64)
        p=a*a+3*b*b
        keep=prime[p]&(p%6==1)
        idx=p[keep]//6
        assert (result[idx]==0).all()
        result[idx]=np.where(a[keep]%3==1,2*a[keep],-2*a[keep])
    return result


def distance(x):
    values=np.sort(x)
    u=.5+np.arcsin(np.clip(values,-1,1))/math.pi
    i=np.arange(len(x))
    return max(((i+1)/len(x)-u).max(),(u-i/len(x)).max())


def trial(n=N):
    zero,three=coefficients(n)
    a=zero-2*three
    assert np.array_equal(a,exact_trace(len(a)-1))
    print('Exact integer trace comparison',len(a),'matches')
    m=6*np.arange(len(a))+1
    assert np.all((zero+three)>=m)
    prime=labels(n)
    split=prime[m]
    assert np.array_equal((zero+three)[split],m[split]+1)
    assert np.array_equal(a[split],lattice(n,prime)[split]) and np.all(a[split]!=0)
    roots=np.flatnonzero(prime[:math.isqrt(n)+1])
    roots=roots[roots>=5]
    # At 5 mod 6 every quartet has exactly two positive signs, so a(p)=0.
    ap=np.where(roots%6==1,a[roots//6],0)
    assert np.array_equal(a[roots**2//6],ap**2-roots)
    assert np.array_equal((zero+three)[roots**2//6],roots**2+roots+1)
    print('Square recurrence',len(roots),'checks, largest root',roots[-1])
    # Direct prime-power recurrences through the last power in range.
    checked=0
    for p,first in zip(roots.tolist(),ap.tolist()):
        last,now=1,first
        power=p
        while power*p<=n:
            power*=p
            last,now=now,first*now-p*last
            assert now==(int(a[power//6]) if power%6==1 else 0)
            checked+=1
    print('Prime powers (including squares)',checked)
    for lo,hi in [(1,n//2),(n//2,n),(1,n)]:
        group=(m>lo)&(m<=hi)
        sel=group&split
        comps=group&~split
        x=a[sel]/(2*np.sqrt(m[sel]))
        assert np.max(np.abs(x))<1
        counts=np.histogram(x,bins=np.linspace(-1,1,21))[0]
        assert sum(counts)==sum(sel)
        h=a[sel]/(m[sel]+1)
        prob=three[sel]/(m[sel]+1)
        var=36*prob*(1-prob)
        assert np.allclose(var,8-4*h-4*h*h,atol=1e-12,rtol=0)
        scaled=np.sqrt(m[sel])*(8-var)/8
        yield dict(start=lo+1,end=hi,primes=len(x),composites=int(comps.sum()),
            passing_size_nonzero=int((comps&(a!=0)&(a*a<4*m)).sum()),
            trace_distance=round(float(distance(x)),9),
            variance_distance=round(float(distance(scaled)),9),
            **{'bin'+str(i):int(c) for i,c in enumerate(counts)})
    if n==N:
        for p in [7,13,19,31,37,43,61,67,97,103,997,1009,1999, 3433]:
            assert prime[p] and p%6==1
            print('Prime / N0 / N3 / a(p) / a(square)',p,zero[p//6],three[p//6],a[p//6],a[p*p//6])


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Run without -O.')
    rows=list(trial(10001 if '--quick' in sys.argv else N))
    for row in rows:
        print(row)
    if '--write' in sys.argv:
        with (ROOT/'summary.csv').open('w',newline='') as f:
            out=csv.DictWriter(f,rows[0],lineterminator='\n')
            out.writeheader()
            out.writerows(rows)
    elif '--quick' not in sys.argv:
        with (ROOT/'summary.csv').open() as f:
            assert list(csv.DictReader(f))==[{k:str(v) for k,v in row.items()} for row in rows]
