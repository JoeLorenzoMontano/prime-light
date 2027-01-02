"""Exploratory diagnostics chosen after the search, with no fitted constants."""
import csv,math
from collections import defaultdict
import numpy as np
from design import intensity
steps=defaultdict(list)
radii=defaultdict(list)
for line in open('bands.txt'):
    j,h,c,d=map(int,line.split())
    steps[j].append((h,c,d))
for line in open('first.txt'):
    j,h,k,cap,a,b=map(int,line.split())
    radii[j,k].append(max(a,abs(b)) or math.inf)
with open('predictions.csv') as f:rows=list(csv.DictReader(f))
with open('spread.csv','w') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow('j k multiplier radius successes n empirical integral32 integral64 discrete23'.split())
    for p in rows:
        j,k=map(int,[p['j'],p['k']])
        H=np.array(steps[j],float)
        n=len(H)
        for x in (.25,.5,.75,1,1.25,1.5):
            r=math.floor(x*float(p['integrated']))
            assert r<=int(p['cap'])
            m=sum(t<=r for t in radii[j,k])
            def frac(v):return round(float(-np.expm1(-v).mean()),6)
            c=float(p['C'])
            def prob(q):return frac(intensity(H,(k-2)//4,r,c,q))
            corr=''
            if k==2:
                # Replace area after p=2 and 3 survival by the exact
                # integer count. Keep the local factors for all other p.
                count=sum(a%3!=0 and (a+b)%2==0 for a in range(1,r+1) for b in range(-r,r+1))
                corr=frac(intensity(H,0,r,c,1)*3*count/(2*r*r))
            w.writerow([j,k,x,r,m,n,round(m/n,6),prob(32),prob(64),corr])
        f.flush()
