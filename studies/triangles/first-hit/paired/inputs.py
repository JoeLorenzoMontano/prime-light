"""Draw the paired study and integrate each region before looking for hits."""
import hashlib
import csv
import math
import random
import sys
from pathlib import Path

import numpy as np
from sympy import isprime

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent/"sample"))
from design import rule
from intensity import forms, intensity_constant

DESIGN = {21:(4096,196000), 25:(384,434000)}
SEED = 20270101671
C = intensity_constant(forms(2),500000)


def sample():
    rng = random.Random(SEED)
    for j,(n,r) in DESIGN.items():
        s = 1<<j
        rows = {}
        while len(rows)<n:
            c = rng.randint(1,2*s)
            d = rng.randint(1,math.isqrt(4*s*s//3))
            h = c*c+3*d*d
            if s*s<h<=4*s*s and isprime(h):
                rows[h]=(c,d)
        yield j,r,[(h,*rows[h]) for h in sorted(rows)]


def jobs(j,r,rows):
    return "".join(f"{j} {h} {c} {d} 0 0 {2*r}\n" for h,c,d in rows)


def radii(rows,r):
    # Each element holds the half-height (also width) and the horizontal shift.
    leading = np.array([math.floor(math.sqrt(math.log(2)/(2*C))*math.log(h)**5)
                        for h,c,d in rows])
    assert max(leading)<r
    return {"full":(2*r,0),"origin":(r,0),"adjacent":(r,r),"leading":(leading,0)}


def rates(rows,r,shift,order=64):
    u,v,w = rule(order)
    out=[]
    rr=np.broadcast_to(np.asarray(r,dtype=float),(len(rows),))
    for start in range(0,len(rows),48):
        h,c,d = np.array(rows[start:start+48],float).T[:,:,None]
        rad=rr[start:start+48,None]
        a=rad*u+shift
        b=rad*v
        prob=np.ones_like(a)
        for m,t in forms(2):
            prob/=np.log(np.maximum((m*a-3*t*d)**2+3*(m*b+t*c)**2,11.))
        out.extend((2*C*rad**2*(h-1)/(h-10)).ravel()*np.sum(w*prob,axis=1))
    return np.array(out)


def produce():
    writer=csv.writer(sys.stdout,lineterminator="\n")
    writer.writerow("j n r input_sha256 region starts64 hits64 starts32 hits32".split())
    for j,r,rows in sample():
        sha=hashlib.sha256(jobs(j,r,rows).encode("ascii")).hexdigest()
        for name,(rad,shift) in radii(rows,r).items():
            results=[]
            for order in (64,32):
                lam=rates(rows,rad,shift,order)
                results.extend([lam.sum(),-np.expm1(-lam).sum()])
            writer.writerow([j,len(rows),r,sha,name,*[f"{v:.6f}" for v in results]])


def verified():
    with (HERE/"forecast.csv").open() as f:
        forecast=list(csv.DictReader(f))
    for j,r,rows in sample():
        sha=hashlib.sha256(jobs(j,r,rows).encode("ascii")).hexdigest()
        selected=[t for t in forecast if int(t["j"])==j]
        assert len(selected)==4 and all(t["input_sha256"]==sha for t in selected)
        yield j,r,rows


if __name__=="__main__":
    if sys.argv[1:] == ["forecast"]:
        produce()
    elif sys.argv[1:] == ["jobs"]:
        for j,r,rows in reversed(list(verified())):
            sys.stdout.write(jobs(j,r,rows))
    else:
        raise SystemExit("Choose forecast or jobs")
