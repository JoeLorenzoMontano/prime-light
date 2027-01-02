"""Small exact tests for two-marks.md and the two first-hit corrections."""
from itertools import product,combinations
from collections import Counter
from fractions import Fraction as F
from math import comb
import numpy as np


def local():
    n,m=0,0
    for p in (7,13,19,31,37,43,61,73,97):
        # Both images of the integral basis element have the needed separation.
        roots=[b for b in range(p) if (b*b-b+1)%p==0]
        assert len(roots)==2
        for b in roots:
            for s in range(1,p):
                for x,y in product((s,s-p),((b*s)%p,(b*s)%p-p)):
                    assert x*x-x*y+y*y>=p and (x*x-x*y+y*y)%p==0
                    n+=1
        # Each excluded nonzero product removes exactly p-1 pairs.
        for M in range(2,min(p-1,22)):
            forbidden=set(range(1,M+1))
            allowed=sum(bool(x*y and (x*y)%p not in forbidden) for x,y in product(range(p),repeat=2))
            assert allowed==(p-1)*(p-M-1)
            assert F(allowed**2,p**4)==((1-F(1,p))*(1-F(M+1,p)))**2
            m+=1
    print('Frequency differences checked',n)
    print('Split local factors checked',m)


def energy():
    for p in (7,13,19,31,37,43,61,73,97):
        v=[(x,pow(x,-1,p)) for x in range(1,p)]
        sums=Counter(((a+c)%p,(b+d)%p) for (a,b),(c,d) in product(v,repeat=2))
        E=sum(x*x for x in sums.values())
        assert E<=3*p*p
        assert E==(p-1)**2+2*(p-1)**2-3*(p-1)
        A=np.zeros((p,p))
        for x,y in v:
            A[x,y]=1
        # The combinatorial checks above are exact. The FFT is a numerical check.
        mag=abs(np.fft.fft2(A))**4
        assert abs(mag.sum()/(E*p*p)-1)<1e-10
        mag[0,0]=0
        assert mag.max()*(p-1)<=3*p**4
    print('Inverse-graph fourth moments checked',9)


def deletion():
    n=0
    rowtypes=list(combinations(range(4),2))
    for rows in product(rowtypes,repeat=3):
        used=set().union(*rows)
        for mask in range(1<<len(used)):
            bad={x for j,x in enumerate(sorted(used)) if mask>>j&1}
            def first(portion):
                return next((j for j,row in enumerate(rows) if portion.isdisjoint(row)),3)
            target=first(bad)
            first_bad=[x for x in rows[0] if x in bad]
            proxy=first(set(first_bad[:1]))
            assert proxy<=target
            assert int(proxy!=target)<=comb(len(bad),2)
            # Expected signed correction from one of the two first-row labels.
            corrected=Counter({0:F(1)})
            for x in first_bad:
                corrected[0]-=1
                corrected[first({x})]+=1
            exact=Counter({target:1})
            total=sum(abs(corrected[j]-exact[j]) for j in range(4))
            assert sum(corrected.values())==1
            assert total<=4*comb(len(bad),2)
            for j in range(4):
                signed=0
                for x in rows[0]:
                    position=first({x}) if x in bad else 0
                    signed+=F(2*int(position==j)-int(j==0),2)
                assert signed==corrected[j]
            n+=1
    print('Overlapping candidate cases checked',n)


if __name__=='__main__':
    assert __debug__
    local()
    energy()
    deletion()
