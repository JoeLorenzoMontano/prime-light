"""Read the scanner trace. Release only the first .49 candidate on each
scale and the result for the nominated slot. Do not count genuine starts."""
from math import comb
from pathlib import Path
import sys
from sympy import isprime
from design import R, sample

FORMS = [(1,-1),(1,1)]+[(m,r) for m in (5,25) for r in (-3,-1,1,3)]


def readings(a,b,c,d):
    return [(m*a-3*r*d)**2+3*(m*b+r*c)**2 for m,r in FORMS]


def collect(trace):
    rows=sample()
    by_key={h:(c,d) for h,c,d in rows}
    first={}
    headers=set()
    with open(trace) as f:
        for line in f:
            h,a,*rest=map(int,line.split())
            assert h in by_key
            if not rest:
                assert h not in headers
                headers.add(h)
                continue
            b,*ps=rest
            assert 0<a<=R and abs(b)<=R and len(ps)==10
            order=(max(a,abs(b)),a,b)
            if h in first and order>=first[h]:
                continue
            ns=readings(a,b,*by_key[h])
            if all(p==0 or p**100>n**49 for p,n in zip(ps,ns)):
                first[h]=order
    assert headers==set(by_key)
    slots=list(map(int,Path("slots.txt").read_text().split()))
    assert len(slots)==len(rows)
    for (h,c,d),i in zip(rows,slots):
        r,a,b=first.get(h,(R+1,0,0))
        flag=-1 if not a else int(not isprime(readings(a,b,c,d)[i]))
        print(h,a,b,i,flag)


def bound(f,b):
    # Exact inversion of the binomial lower tail at 1%.
    def keep(m):
        return 100*sum(comb(m,j)*9**(m-j) for j in range(min(b,m)+1))>=10**m
    lo,hi=0,f+1
    while hi-lo>1:
        m=(lo+hi)//2
        if keep(m):
            lo=m
        else:
            hi=m
    assert keep(lo) and (lo==f or not keep(lo+1))
    return lo


def report(path):
    rows=sample()
    slots=list(map(int,Path("slots.txt").read_text().split()))
    records=Path(path).read_text().splitlines()
    assert len(records)==len(slots)==len(rows)
    f=bads=0
    for line,(h,c,d),slot in zip(records,rows,slots):
        u,a,b,i,flag=map(int,line.split())
        assert u==h and i==slot
        if flag==-1:
            assert a==b==0
            continue
        assert 0<a<=R and abs(b)<=R
        assert flag==int(not isprime(readings(a,b,c,d)[i]))
        f+=1
        bads+=flag
    u=bound(f,bads)
    print("Scales",len(records))
    print("Occupied at 0.49",f)
    print("Probes finding a composite",bads)
    print("99% upper bound on false first candidates",u)
    print("99% lower bound on genuine first candidates",f-u)
    print("99% lower bound as share of all scales",f"{(f-u)/len(records):.4%}")


if __name__=="__main__":
    if len(sys.argv)>1:
        collect(sys.argv[1])
    else:
        report('masked.txt')
