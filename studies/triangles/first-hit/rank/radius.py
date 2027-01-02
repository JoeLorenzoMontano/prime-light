"""Descriptive first-radius comparison on the fixed follow-up. No fitted parameters."""
from math import floor, log, sqrt
from pathlib import Path
import sys
import numpy as np
from plan import R, sample

root = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'paired'))
from inputs import C,rates

rows = sample()
lines = Path(__file__).with_name('follow.txt').read_text().splitlines()[1:]
assert len(rows)==len(lines)
radii = []
for (h,c,d),line in zip(rows,lines):
    scale,_,x,_,_,*xy = map(int,line.split())
    assert h==scale and 2*x==len(xy)
    radii.append([max(a,abs(b)) for a,b in zip(xy[::2],xy[1::2])])
ell = np.array([log(h) for h,c,d in rows])
leading = np.array([floor(sqrt(log(2)/(2*C))*l**5) for l in ell])
print('Post hoc, scales and observed first-radius median',len(rows),
      np.median([min(v,default=R+1) for v in radii]))
print('cutoff min_r max_r hits covered leading_covered integrated32_covered integrated64_covered integrated64_hits')
for name,rad in [('leading_median',leading),('half_cap',np.full(len(rows),R//2)),
                 ('full_cap',np.full(len(rows),R))]:
    assert max(rad)<=R
    actual = np.array([sum(z<=t for z in rs) for rs,t in zip(radii,rad)])
    main = 2*C*rad.astype(float)**2/ell**10
    mid = rates(rows,rad,0,32)
    high = rates(rows,rad,0,64)
    print(name,min(rad),max(rad),actual.sum(),(actual>0).sum(),
          *(f'{-np.expm1(-a).sum():.3f}' for a in (main,mid,high)),f'{high.sum():.3f}')
