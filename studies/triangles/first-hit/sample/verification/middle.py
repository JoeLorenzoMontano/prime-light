"""Generate negative boxes proving the two middle ranks and fixed-cutoff coverage."""
from pathlib import Path
from collections import defaultdict
import sys
root=Path(__file__).resolve().parent.parent
if not __debug__:raise RuntimeError("Assertions must be enabled")
steps={}
for row in (root/'bands.txt').read_text().splitlines():
    j,h,c,d=map(int,row.split())
    assert h not in steps and h==c*c+3*d*d and h%7 and 2**(2*j)<h<=2**(2*j+2)
    steps[h]=j,c,d
seen=set()
by=defaultdict(list)
for row in (root/'first.txt').read_text().splitlines():
    j,h,k,R,a,b=map(int,row.split())
    jj,c,d=steps[h]
    assert j==jj and k in (2,6,10) and (h,k) not in seen
    assert 0<R<=1_350_000 and ((a==b==0) or (0<a<=R and abs(b)<=R))
    seen.add((h,k))
    by[j,k].append((max(a,abs(b)) or R+1,h,c,d,R,a,b))
assert len(seen)==3*len(steps)==9024
# Verify both middle ranks and the exact counts at the fixed predictions.
import csv
with open(root/'predictions.csv') as f:
 thresholds={int(s['j']):int(float(s['integrated'])) for s in csv.DictReader(f) if s['k']=='10'}
for (j,k),rows in sorted(by.items()):
    if k!=10:continue
    rows.sort()
    n=len(rows)
    lo,hi=(rows[i][0] for i in (n//2-1,n//2))
    floor=thresholds[j]
    for rank,h,c,d,R,a,b in rows:
        # Use positive witness for the upper bound. Reject all points below
        # each relevant rank boundary and up to the forecast when required.
        t=max([0]+[x-1 for x in [lo,hi] if rank>=x]+([floor] if rank>floor else []))
        assert t<rank
        if t: print(j,h,c,d,k,t,0,0)
