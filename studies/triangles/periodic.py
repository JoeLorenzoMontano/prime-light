"""A fixed residue rule for generating phase stress cases on larger prime squares."""
import math
import csv
import sys
import numpy as np
from phase_bracket import CASES


def phases(m,k,period):
    d=4*m-(2*k+1)**2
    positive = d%3==1
    if period>=27:
        positive |= d%27==18
    if period>=81:
        positive |= d%81==0
    return positive


def first(counts,p):
    # The squared magnitude decreases up to pi/8 (all pair differences <= 8 eps).
    B=p*p+1
    def mag(x):
        return abs(sum(v*complex(math.cos(2*i*x),math.sin(2*i*x))
                       for i,v in enumerate(counts)))
    lo,hi=0.,math.pi/8
    assert mag(lo)>B>mag(hi)
    for _ in range(52):
        mid=(hi+lo)/2
        if mag(mid)>B:
            lo=mid
        else:
            hi=mid
    return (lo+hi)/2


def evaluate(p):
    k=np.arange(p,dtype=np.int64)
    m=p*p
    t=k*(k+1)//2
    j=(m-1)//2
    a,b=np.nonzero((t[:,None]+t)<=j)
    ij=t[a]+t[b]
    row={'p':p}
    for period in (3,27,81):
        v=phases(m,k,period).astype(np.int64)
        r=v[a]+v[b]
        bins=np.bincount(ij+(j+1)*r,minlength=3*(j+1)).reshape(3,-1)
        assert p**4 < 2**63
        x,y,z=bins
        N=[x@x[::-1],2*(x@y[::-1]),2*(x@z[::-1])+y@y[::-1],2*(y@z[::-1]),z@z[::-1]]
        assert sum(N)==m+p+1
        row['scaled_'+str(period)]=round(first(N,p)*math.sqrt(p),10)
        if p==997:
            assert list(N)=={3:[663039,0,0,331968,0],27:[413559,207732,38184,188136,147396],81:[348531,243888,62316,147624,192648]}[period]
        if period==81:
            row.update({'N'+str(i):int(v) for i,v in enumerate(N)})
    return row


def prime(p):
    return p>=2 and all(p%d for d in range(2,math.isqrt(p)+1))


def experiment():
    for p,b,t,mask,_ in CASES:
        v=phases(p*p,np.arange(p),81)
        print('Fitted mask differences',p, sum(bool(mask>>k&1)!=bool(v[k]) for k in range(p)))
        print(evaluate(p))
    rows=[evaluate(p) for p in range(1001,2001,2) if prime(p)]
    for period in (3,27,81):
        col='scaled_'+str(period)
        v=np.array([x[col] for x in rows])
        print(period,len(v),v.min(),np.median(v),v.max(),
              'better than period 3',sum(x[col]<x['scaled_3'] for x in rows))
    assert all(row["scaled_81"]<row["scaled_27"]<row["scaled_3"] for row in rows)
    return rows


if __name__=='__main__':
    data=experiment()
    if '--check' in sys.argv:
        from pathlib import Path
        with Path(__file__).with_suffix('.csv').open() as f:
            for expected,got in zip(csv.DictReader(f),data,strict=True):
                for key,x in got.items():
                    assert abs(float(expected[key])-x)<2e-10
    else:
        with open(sys.argv[1],'w',newline='') as out:
            writer=csv.DictWriter(out,data[0],lineterminator='\n')
            writer.writeheader()
            writer.writerows(data)
