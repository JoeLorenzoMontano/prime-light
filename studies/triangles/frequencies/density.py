"""Independent enumeration of positive representations and nested fivefold screens."""
import argparse
import csv
import math
from fractions import Fraction
from pathlib import Path

import numpy as np

HOME=Path(__file__).resolve().parent
STEPS=((0,2),(3,1),(3,-1))
D=((-1,1),(-3,-1,1,3))
SMALL=(5,11,13,17,19)
CUTS=(10**6,10**7,10**8,10**9)


def survival(r):
    # Conditional on the chosen dot being prime and passing the 7 screen.
    prob=Fraction(23,25)
    for ell in SMALL[1:]:
        h=len({k*pow(5,-j,ell)%ell for j in range(r+1) for k in D[int(j>0)]})
        prob*=Fraction(ell*ell-h,ell*ell-1) if ell%3==2 else Fraction(ell-h,ell-1)**2
    return prob


def odd_sieve(n):
    odd=np.ones((n+1)//2,dtype=bool)
    odd[0]=False
    for j in range(3,math.isqrt(n)+1,2):
        if odd[j//2]:
            odd[j*j//2::j]=False
    return odd


def enumerate_hits(n):
    odd=odd_sieve(n)
    cuts=[x for x in CUTS if x<=n]
    totals={x:int(odd[6:(x+1)//2:3].sum()) for x in cuts} # 13,19,..., excludes 7
    width=3
    count=np.zeros((len(cuts),width,4),dtype=np.int64)
    examples={r:[] for r in range(1,width+1)}
    tables={}
    for r in examples:
        H=7*5**r
        table={((k*u*pow(2,-1,H))%H,(k*v*pow(2,-1,H))%H):(u,v,k)
               for u,v in STEPS for k in D[1]}
        assert len(table)==12
        tables[r]=table
    # Each split prime above 7 has exactly one positive representation.
    # Compare this enumeration with an independent count by residue mod 6.
    found=0
    for b in range(1,math.isqrt(n//3)+1):
        a=np.arange(1+b%2,math.isqrt(n-3*b*b)+1,2,dtype=np.int64)
        p=a*a+3*b*b
        keep=(p>7)&odd[p//2]
        a,p=a[keep],p[keep]
        found+=len(p)
        for r,table in tables.items():
            H=7*5**r
            keep=(p%H==3)|(p%H==27)
            a,p=a[keep],p[keep]  # higher norm filters are nested
            for idx,x in enumerate(cuts):
                count[idx,r-1,0]+=np.searchsorted(p,x,'right')
            for (ax,by),(u,v,k) in table.items():
                if b%H!=by:
                    continue
                take=a%H==ax
                if not take.any():
                    continue
                z=(2*a[take]-k*u)//5**r
                w=(2*b-k*v)//5**r
                pp=p[take]
                assert np.all(z%7==0) and w%7==0
                # Evaluate every ancestor and sibling, avoiding primality assumptions.
                norms=[]
                for j in range(r+1):
                    for c in D[int(j>0)]:
                        norms.append(((5**j*z+c*u)//2)**2+3*((5**j*w+c*v)//2)**2)
                vals=np.stack(norms)
                assert np.array_equal(vals[-4+D[1].index(k)],pp)
                local=np.all(np.gcd(vals,math.prod(SMALL))==1,axis=0)
                # Last siblings may slightly exceed the cap. Trial-divide those
                # separately. The filter counts dots, not distinct paths.
                prime=(vals>7)&(vals%2==1)&odd[np.minimum(vals,n-1)//2]
                for i,j in zip(*np.where(vals>n)):
                    t=int(vals[i,j])
                    prime[i,j]=all(t%f for f in range(3,math.isqrt(t)+1,2))
                complete=prime.all(axis=0)&(vals[0]!=vals[1])
                for idx,x in enumerate(cuts):
                    lim=np.searchsorted(pp,x,'right')
                    count[idx,r-1,1:]+=(lim,local[:lim].sum(),complete[:lim].sum())
                indices=[0]
                if complete.any():
                    indices.append(int(np.flatnonzero(complete)[0]))
                for ix in indices:
                    t=pp[ix]
                    examples[r].append((int(t),bool(complete[ix]),int(a[take][ix]),b,u,v,k))
    assert found==totals[n]
    for r,ls in examples.items():
        if ls:
            print('depth',r,'first prime dot',min(ls),'first full',min((e for e in ls if e[1]),default=None),
                  'conditional sieve survival',survival(r),float(survival(r)))
    for idx,x in enumerate(cuts):
        for j in range(width):
            yield (x,j+1,totals[x],*map(int,count[idx,j]))


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--limit',type=int,choices=CUTS,default=CUTS[-1])
    parser.add_argument('--write',action='store_true')
    args=parser.parse_args()
    path=HOME/'density.csv'
    rows=list(enumerate_hits(args.limit))
    for row in rows:
        print(*row)
    if args.write:
        assert args.limit==CUTS[-1]
        with path.open('w',newline='') as f:
            out=csv.writer(f,lineterminator='\n')
            out.writerow(['cap','depth','split','norm','position','sieve','complete'])
            out.writerows(rows)
    else:
        with path.open() as f:
            assert rows==[tuple(map(int,x)) for x in list(csv.reader(f))[1:len(rows)+1]]
