"""Check the prime witnesses and score the precommitted diagnostics."""
import csv
import math
import sys
from collections import Counter, defaultdict
from fractions import Fraction as F
from pathlib import Path

import numpy as np
from sympy import isprime
from design_holdout import BANDS, HERE, forms, rates

sys.path.insert(0, str(HERE.parent/"checks"))
from occupancy import occupancy, check

if not __debug__:
    raise RuntimeError("Leave assertions enabled.")
check()
with (HERE/"forecast.csv").open() as f:
    predictions = {(int(r["j"]),r["cutoff"]):r for r in csv.DictReader(f)}
bands = defaultdict(list)
scales = {}
for row in (HERE/"scales.txt").read_text().splitlines():
    j,h,c,d = map(int,row.split())
    assert c*c+3*d*d==h and isprime(h) and h%6==1 and min(c,d)>0
    assert 4**j<h<=4**(j+1) and h not in scales
    scales[h] = j,c,d
    bands[j].append((h,c,d))
assert {j:len(rows) for j,rows in bands.items()}==BANDS

def cap(j,key):
    return int(predictions[j,key]["radius"])

def read(lines,key):
    boxes = {}
    for line in lines:
        j,h,k,r,n,*coords = map(int,line.split())
        assert k==10 and j==scales[h][0] and r==cap(j,key)
        points = set(zip(coords[::2],coords[1::2]))
        assert len(points)==n and len(coords)==2*n and h not in boxes
        assert all(0<a<=r and abs(b)<=r for a,b in points)
        boxes[h] = points
    assert boxes.keys()==scales.keys()
    return boxes

boxes = read((line for j in BANDS for line in
              (HERE/f"hits{j}.txt").read_text().splitlines()), "double")
if len(sys.argv)>1:
    independent = read(Path(sys.argv[1]).read_text().splitlines(), "median")
    for h,(j,c,d) in scales.items():
        assert independent[h]=={(a,b) for a,b in boxes[h] if max(a,abs(b))<=cap(j,"median")}
    print("Second enumeration agrees in all 2,048 median boxes.",file=sys.stderr)

all_values = Counter()
restricted = Counter()
for h,points in boxes.items():
    j,c,d = scales[h]
    for a,b in points:
        ns = [(m*a-3*r*d)**2+3*(m*b+r*c)**2 for m,r in forms(2)]
        assert ns==[m*m*(a*a+3*b*b)+3*r*r*h+6*m*r*(b*c-a*d) for m,r in forms(2)]
        assert len(set(ns))==10 and min(ns)>7 and max(ns)<2**64 and h not in ns
        assert all(isprime(n) for n in ns)
        all_values.update(ns)
        if min(ns)>10**9:
            restricted[h]+=1
print(f"Verified {len(scales)} scales, {sum(all_values.values())//10} starts, "
      f"{sum(all_values.values())} readings, {len(all_values)} distinct.",file=sys.stderr)

w = csv.writer(sys.stdout,lineterminator="\n")
w.writerow("order cutoff band n hits starts forecast_starts z_starts empty forecast_empty sd_empty z_raw conditional_empty sd_conditional z_conditional pairs forecast_pairs conditional_pairs sd_pairs z_pairs".split())

def show(nodes,key,j,s):
    n,m,l,e,f,v,ec,vc,p,pf,pc,vp = s
    def z(n,v):
        return n/math.sqrt(v) if v>0 else None
    def fmt(x):
        return "NA" if x is None else f"{x:.6f}"
    w.writerow([nodes,key,j,int(n),int(n-e),int(m),fmt(l),fmt(z(m-l,l)),int(e),
                *map(fmt,(f,np.sqrt(v),z(e-f,v),ec,np.sqrt(vc),z(e-ec,vc))),int(p),
                *map(fmt,(pf,pc,np.sqrt(vp),z(p-pc,vp)))])

for nodes in (32,64):
    for key in ("leading","half","median","onehalf","double"):
        totals = np.zeros(12)
        for j,rows in bands.items():
            r = cap(j,key)
            counts = [sum(max(a,abs(b))<=r for a,b in boxes[h]) for h,c,d in rows]
            m = sum(counts)
            lam = rates(rows,r,nodes)
            p = np.exp(-lam)
            suffix = "" if nodes==32 else "64"
            for col,x in [("starts",lam.sum()),("empty",p.sum())]:
                assert abs(float(predictions[j,key][col+suffix])-x)<1.e-6
            ec,vc,pc,vp = occupancy(lam,m)
            s = np.array([len(rows),m,lam.sum(),counts.count(0),p.sum(),(p*(1-p)).sum(),
                          ec,vc,sum(math.comb(n,2) for n in counts),(lam**2).sum()/2,pc,vp])
            show(nodes,key,j,s)
            totals+=s
        show(nodes,key,"all",totals)

if (HERE/"histogram.txt").exists():
    seen=set()
    tables=defaultdict(lambda:np.zeros((2,11),dtype=np.int64))
    for row in (HERE/"histogram.txt").read_text().splitlines():
        j,h,*raw = map(int,row.split())
        assert j==scales[h][0] and j in (17,20) and h not in seen
        x=np.array(raw).reshape((2,11))
        assert (x[0]>=x[1]).all() and x.min()>=0
        assert x[0,0]==x[1,0]==restricted[h]
        tables[j]+=x
        seen.add(h)
    assert seen=={h for h,(j,c,d) in scales.items() if j in (17,20)}
    print("Restricted counts agree at all",len(seen),"scales.",file=sys.stderr)
    for j,table in [*sorted(tables.items()),("all",sum(tables.values()))]:
        for row,roots in zip(table,((1,3,4,5,6,7,8),(1,3,4,5,6))):
            v=sum(int(x)*math.prod(F(r-d,r) for r in roots) for d,x in enumerate(row))
            assert v<=int(row[0])
            print("Band",j,"degree",len(roots),"D=0..10",*row,"bound",v,
                  "ratio",round(float(v)/row[0],6),"odd",row[0]-row[10],file=sys.stderr)
