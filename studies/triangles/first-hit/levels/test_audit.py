"""Independent small examples for the threshold logic, including shared readings."""
from itertools import product
from random import Random
from math import comb
from audit import RES,FORMS,select,losses,upper,centre


def loop(rows):
    for i in range(RES):
        left=[r for r in rows if all(t>i for t in r[2])]
        if len(left)<=1:
            return i,len(left),left[0] if left else None
    return i,len(left),min(left,key=lambda z:(max(z[0],abs(z[1])),z[0],z[1]))


def direct(rows,n):
    old=rows
    out=[[int(len(old)>=k),0,0,0,0,0,0] for k in (1,2,3)]
    for j in range(1,n+1):
        partial=[set(centre(a,b,m,r) for (m,r),t in zip(FORMS,times) if t<=j*RES//n)
                 for a,b,times in old]
        new=[row for row,F in zip(old,partial) if not F]
        for k,rec in enumerate(out,1):
            raw=sum(map(len,partial))*(len(old)==k)
            groups=sum(sum(key not in F for F in partial)<k<=len(old)
                       for key in set().union(*partial))
            crossed=int(len(new)<k<=len(old))
            for i,x in enumerate((raw,groups,crossed,max(0,crossed-groups),
                                  max(0,groups-crossed),int(raw!=groups)),1):
                rec[i]+=x
        old=new
    return out


def main():
    assert __debug__
    rng=Random(18473)
    for count in range(6):
        for rep in range(20):
            coords=[(7,0),(35,0),(175,0),(14,7),(56,7)][:count]
            times={}
            rows=[]
            for a,b in coords:
                z=[times.setdefault(centre(a,b,m,r),rng.choice([1,64,255,511,512]+[513]*36))
                   for m,r in FORMS]
                rows.append((a,b,z))
            assert loop(rows)==select(rows)
            for n in (8,32,128,512):
                assert direct(rows,n)==losses(rows,n)
    for K,B in product((0,1,10,100,150),(0,1,10,100)):
        if B<=K:
            assert upper(K,B)==max(u for u in range(K+1) if 200*sum(
                comb(u,j)*9**(u-j) for j in range(min(B,u)+1))>=10**u)
    print('Audit stopping, shared centres, crossings and tail inversion passed.')


if __name__=='__main__':
    main()
