"""Check the mod-six rule through a billion at higher powers and audit all
possible extra rows inside the archived radius-512 search.
"""
from csv import DictReader
from math import isqrt
from pathlib import Path
import sys
from sympy import isprime, primerange

TRI = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(TRI/'first-hit'/'tones'))
from spacing import signed

N, R = 10**9,512
forms = [(m,r) for m in [1,5,25] for r in ((-1,1) if m==1 else (-3,-1,1,3))]

def powers():
    count=0
    possible=set()
    for p in primerange(7,isqrt(N)+1):
        if p%6!=1:
            continue
        n,j=p*p,2
        while n<=N:
            t=signed(n)
            assert t%6==(j+1)%6
            count+=1
            if t%6==2:
                print('passing higher power',p,j,n,t)
                possible.add(n)
            n*=p
            j+=1
    print('higher powers checked',count)
    return possible

def positions(possible):
    points=set()
    for n in possible:
        for y in range(-isqrt(n//3),isqrt(n//3)+1):
            x=isqrt(n-3*y*y)
            if x*x+3*y*y==n:
                points.update([(x,y),(-x,y)])
    return sorted(points)

def extra_rows(possible,points):
    with (TRI/'data'/'full_range.csv').open() as src:
        steps={int(row['h']):(int(row['c']),int(row['d'])) for row in DictReader(src)}
    assert len(steps)==10996
    assert (50*R+2600)**2<=N
    labels=extras=after=0
    for h,(c,d) in steps.items():
        assert isprime(h) and h==c*c+3*d*d and h<=250000
        candidates=set()
        for m,r in forms:
            for x,y in points:
                a,t=divmod(x+3*r*d,m)
                if t!=0 or not (0<a<=R):
                    continue
                b,t=divmod(y-r*c,m)
                if t!=0 or abs(b)>R:
                    continue
                candidates.add((a,b))
                labels+=1
        for a,b in candidates:
            ns=[(m*a-3*r*d)**2+3*(m*b+r*c)**2 for m,r in forms]
            assert max(ns)<=N and set(ns)&possible
            if len(set(ns+[h]))!=11 or min(ns)<=7:
                continue
            if all(n in possible or isprime(n) for n in ns):
                extras+=1
                print('extra row',h,a,b,sorted(set(ns)&possible))
                after+=all(n%7 for n in ns)
    print('scales radius matching_sites extra_rows extra_rows_clear_of_7',len(steps),R,labels,extras,after)

if __name__=='__main__':
    assert __debug__
    possible=powers()
    points=positions(possible)
    print('oriented points',len(points))
    extra_rows(possible,points)
