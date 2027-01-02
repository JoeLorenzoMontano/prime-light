"""Prepare complete short checks and a retrospective, rank-stratified long check."""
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
for (j,k),rows in sorted(by.items()):
    rows.sort()
    n=len(rows)
    hit=[r for r in rows if r[-2]]
    miss=[r for r in rows if not r[-2]]
    if k==10:
        rows=[hit[q] for q in [0,len(hit)//4,n//2-1,n//2,3*len(hit)//4,len(hit)-1]]+[miss[0],miss[-1]]
        assert len(set(rows))==8
    for rank,h,c,d,R,a,b in rows:
        print(j,h,c,d,k,R,a,b)
