"""Compare both searches and reproduce the extra primitive match from the waves."""
import csv, sys
from math import gcd, isqrt
from pathlib import Path
from sympy import factorint, isprime

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent/'tones'))
from spacing import signed
assert __debug__

def inputs():
    with (here.parents[1]/'data/full_range.csv').open() as stream:
        return {int(s['h']): tuple(int(s[key]) for key in ('c','d','first_radius'))
                for s in csv.DictReader(stream)}

def verify_counts():
    scales=inputs()
    text=(here/'compare.txt').read_text().splitlines()
    data=text[text.index('scale first_radius_if_hit other_first_if_different')+1:]
    labels={}
    mismatch=[]
    for line in data:
        h,r,*flags=line.split()
        h,r=int(h),int(r)
        assert h not in labels
        labels[h]=r
        found=dict(p.split('=') for p in flags)
        if 'primitive' in found:
            mismatch.append((h,int(found['primitive'])))
    expected={h:r if r<=512 else 0 for h,(c,d,r) in scales.items()}
    assert all(h in expected for h in labels)
    assert {h:labels.get(h,0) for h in expected} == expected
    print('archived censored radii matched',len(expected))
    table=(here/'parity.txt').read_text().splitlines()
    parity={}
    for line in table[5:]:
        h,r,raw=map(int,line.split())
        assert h not in parity and h in expected
        parity[h]=r
    assert {h:parity.get(h,0) for h in expected} == expected
    print('combined wave radii matched',len(expected))
    return mismatch

def coords(a,b,c,d):
    for m in (1,5,25):
        for r in ((-1,1) if m==1 else (-3,-1,1,3)):
            x,y=m*a-3*r*d,m*b+r*c
            yield m,r,x,y,x*x+3*y*y

def verify_false(h,R):
    c,d,real=inputs()[h]
    print('scale c d false_radius archived_radius',h,c,d,R,real)
    count=0
    for a in range(1,R+1):
        for b in (range(-R,R+1) if a==R else (-R,R)):
            values=list(coords(a,b,c,d))
            ns={n for m,r,x,y,n in values}
            if len(ns)!=10 or h in ns or min(ns)<=7:continue
            if any(n%6!=1 or gcd(x,y)!=1 for m,r,x,y,n in values):continue
            if not all(signed(n)==2*x*(1 if x%3==1 else -1)
                       for m,r,x,y,n in values):continue
            count+=1
            print('a b',a,b)
            print('m r x y n T prime primitive_positive_count')
            for m,r,x,y,n in values:
                reps=[]
                for j in range(1,isqrt(n//3)+1):
                    i=isqrt(n-3*j*j)
                    if i and i*i+3*j*j==n and gcd(i,j)==1:reps.append((i,j))
                print(m,r,x,y,n,signed(n),int(isprime(n)),len(reps))
                if not isprime(n):
                    print('composite',factorint(n),'primitive_reps',reps)
    assert count==1

if __name__=='__main__':
    assert signed(49)==9
    print('49 signed_count',signed(49),'predicted',2)
    for h,R in verify_counts():verify_false(h,R)
