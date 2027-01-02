"""Recompute the follow-up from recorded witnesses, or encode a fresh scan."""
import csv
import sys
import math
from collections import Counter
from pathlib import Path
import numpy as np
from sympy import isprime
from followup import model, cutoffs
sys.path.insert(0, str(model.HERE.parent/"checks"))
from occupancy import occupancy

if not __debug__:
    raise RuntimeError("Leave assertions enabled.")
with (model.HERE/"followup.csv").open() as f:
    forecast={int(row["j"]):row for row in csv.DictReader(f)}

def code(raw):
    # Archive one row per scale in generator order, storing actual coordinates.
    with open(raw) as f:
        for j,rows in model.draw():
            with open(f"repeat{j}.txt","w") as out:
                for h,c,d in rows:
                    a,x,k,r,n,*xy=map(int,next(f).split())
                    assert (j,h,10,cutoffs[j],2*n)==(a,x,k,r,len(xy))
                    print(h,*xy,file=out)
        assert not f.read().strip()

def measure():
    items=[]
    readings=Counter()
    for j,rows in model.draw():
        counts=[]
        r=cutoffs[j]
        lines=(model.HERE/f"repeat{j}.txt").read_text().splitlines()
        for (h,c,d),line in zip(rows,lines,strict=True):
            x,*xy=map(int,line.split())
            assert x==h==c*c+3*d*d and h%6==1 and isprime(h)
            points=set(zip(xy[::2],xy[1::2],strict=True))
            assert 2*len(points)==len(xy)
            counts.append(len(points))
            for a,b in points:
                assert 0<a<=r and abs(b)<=r
                ns=[m*m*(a*a+3*b*b)+3*t*t*h+6*m*t*(b*c-a*d) for m,t in model.forms(2)]
                assert len(set(ns))==10 and min(ns)>7 and max(ns)<2**64 and h not in ns
                assert all(isprime(n) for n in ns)
                readings.update(ns)
        lam=model.rates(rows,r,64)
        p=np.exp(-lam)
        assert abs(lam.sum()-float(forecast[j]["starts64"]))<1e-6
        assert abs(p.sum()-float(forecast[j]["empty64"]))<1e-6
        m=sum(counts)
        cond,var,_,_=occupancy(lam,m)
        items.append([m,lam.sum(),counts.count(0),p.sum(),cond,var])
        print(j,"starts",m,"forecast",round(lam.sum(),3),"empty",counts.count(0),
              "forecast",round(p.sum(),3),"conditional",round(cond,3))
    m,l,e,p,c,v=np.sum(items,axis=0)
    print("Readings",sum(readings.values()),"distinct",len(readings))
    print("Total starts",int(m),"empty",int(e),"expected empty",round(p,3),
          "conditional",round(c,3),"conditional SD",round(math.sqrt(v),3))
    for factor in (1,.97):
        mu=factor*l
        z=(m-mu)/math.sqrt(mu)
        print("Factor",factor,"expected starts",round(mu,4),"z",round(z,4),"flag",bool(abs(z)>2))
    print("Ratio",round(m/l,6))

if __name__=="__main__":
    if len(sys.argv)==2:
        code(sys.argv[1])
    else:
        measure()
