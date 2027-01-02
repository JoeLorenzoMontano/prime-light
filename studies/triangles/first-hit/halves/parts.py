"""Exploratory decomposition after the main sign comparison."""
from collections import defaultdict
from fractions import Fraction as F
from math import comb, prod, fsum
from pathlib import Path
import sys

BLOCKS=((0,2,3),(6,7),(1,4,5),(8,9))


def margins(path,out):
    tables=defaultdict(lambda:[0]*8)
    done=set()
    with open(path) as f:
        for line in f:
            h,_,*rest=line.split()
            row=tables[int(h)]
            assert h not in done
            if not rest:
                done.add(h)
                continue
            flags=[all(rest[i+1]=='0' for i in group) for group in BLOCKS]
            for i,v in enumerate([1,all(flags[:2]),all(flags[2:]),all(flags),*flags]):
                row[i]+=v
    assert len(done)==len(tables)
    with open(out,'w') as data,open('counts.txt') as src:
        for line in src:
            h,a,b,c,x,*_=map(int,line.split())
            A,B,C,X,*m=tables.pop(h)
            assert (a,b,c,x)==(A,B,C,X)
            print(h,*m,file=data)
    assert not tables


def hyper(a,l,r):
    return {i:F(comb(l,i)*comb(a-l,r-i),comb(a,r))
            for i in range(max(0,l+r-a),min(l,r)+1)}


def finite():
    cases=0
    for a in range(13):
        for l in range(a+1):
            for r in range(a+1):
                pi=hyper(a,l,r)
                assert sum(pi.values())==1
                for j in range(a+1):
                    f={i:F(comb(a-i,j),comb(a,j)) for i in pi}
                    mu=sum(pi[i]*f[i] for i in pi)
                    q=defaultdict(F)
                    run=F(0)
                    for i in pi:
                        up=(l-i)*(r-i)
                        down=i*(a-l-r+i)
                        run+=pi[i]*(f[i]-mu)
                        if up:
                            q[i]=run/(pi[i]*up)
                            assert 0<=a*a*q[i]<=j
                        assert up*q[i]-down*q[i-1]==f[i]-mu
                        cases+=1
                    assert run==0
    print('rational balance cases',cases)


def cover(a,sizes):
    return fsum((-1)**(k+1)*prod(comb(j,k) for j in sizes)/comb(a,k)**(len(sizes)-1)
                 for k in range(1,min(sizes)+1))


def evaluate():
    finite()
    stats=[]
    with open('counts.txt') as src,open('parts.txt') as margins:
        for i,(row,margin) in enumerate(zip(src,margins,strict=True)):
            h,a,b,c,x,*_=map(int,row.split())
            k,l,r,p,q=map(int,margin.split())
            assert h==k and max(0,l+r-a)<=b<=min(l,r) and max(0,p+q-a)<=c<=min(p,q)
            y2=cover(a,(b,c))
            y3=cover(a,(l,r,c))
            y4=cover(a,(l,r,p,q))
            if i<12:
                # Exact nested expectation, independent of inclusion-exclusion.
                left=hyper(a,l,r)
                right=hyper(a,p,q)
                def empty(u,v):
                    return F(comb(a-u,v),comb(a,v))
                e3=sum(t*empty(j,c) for j,t in left.items())
                e4=sum(t*s*empty(j,k) for j,t in left.items() for k,s in right.items())
                assert abs(y3-float(1-e3))<1e-11 and abs(y4-float(1-e4))<1e-11
            stats.append([int(x>0),y2,y3,y4])
    sums=list(map(fsum,zip(*stats)))
    print('covered actual sign_halves split_negative split_both')
    print(*(f'{x:.9f}' for x in sums))
    print('excess_empty between_signs within_negative within_positive total')
    print(*(f'{x:.9f}' for x in [sums[j+1]-sums[j] for j in range(3)]+[sums[3]-sums[0]]))


if __name__=='__main__':
    assert __debug__
    if len(sys.argv)>1:
        margins(sys.argv[1],Path(sys.argv[2]))
    else:
        evaluate()
