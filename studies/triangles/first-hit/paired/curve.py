"""Retrospective coverage at the same dimensionless radius in every band."""
import csv
from collections import defaultdict
from math import floor,log,sqrt
import sys
import numpy as np
from norm import archived,current,rows as read_rows
from inputs import C,rates,HERE

def original():
    # Only first-hit coordinates were saved. A zero pair means no hit through cap.
    root=HERE.parent/"sample"
    steps={h:(j,c,d) for j,h,c,d in read_rows(root/"bands.txt")}
    for j,h,k,cap,a,b in read_rows(root/"first.txt"):
        if k!=10:continue
        band,c,d=steps[h]
        assert band==j and (a>0 or (a,b)==(0,0))
        yield j,h,c,d,cap,([(a,b)] if a else [])


def run():
    data=defaultdict(list)
    seen=set()
    for stream in (original(),archived(),current()):
        for j,h,c,d,cap,points in stream:
            r=floor(sqrt(log(2)/(2*C))*log(h)**5)
            assert 0<r<=cap and h not in seen
            seen.add(h)
            n=sum(0<a<=r and abs(b)<=r for a,b in points)
            data[j].append((h,c,d,r,n))
    w=csv.writer(sys.stdout,lineterminator="\n")
    w.writerow("j scales covered forecast sd z starts expected_starts central_covered min_radius max_radius".split())
    for j,band in sorted(data.items()):
        rows=[x[:3] for x in band]
        h=np.array([row[0] for row in band],float)
        r=np.array([row[3] for row in band])
        n=np.array([row[4] for row in band])
        lam=rates(rows,r,0)
        cen=2*C*r.astype(float)**2*(h-1)/(h-10)/np.log(3*h)**6/np.log(27*h)**4
        p=-np.expm1(-lam)
        sd=sqrt((p*(1-p)).sum())
        obs=int((n>0).sum())
        w.writerow((j,len(n),obs,f"{p.sum():.6f}",f"{sd:.6f}",f"{(obs-p.sum())/sd:.4f}",
                    ("" if j in {10,16,22,28} else int(n.sum())),f"{lam.sum():.6f}",f"{-np.expm1(-cen).sum():.6f}",r.min(),r.max()))
    assert len(seen)==17984

if __name__=="__main__":
    run()
