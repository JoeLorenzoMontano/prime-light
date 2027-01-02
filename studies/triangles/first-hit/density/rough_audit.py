"""Check the full histogram and independently factor a deterministic subset."""
from collections import defaultdict
from math import prod
from pathlib import Path
from sympy import factorint, isprime
import sys
from design_holdout import HERE, forms
import csv

if not __debug__:
    raise RuntimeError("Leave assertions enabled.")

scales={h:(j,c,d) for j,h,c,d in (map(int,l.split()) for l in
          (HERE/"scales.txt").read_text().splitlines()) if j in (17,20)}
with (HERE/"forecast.csv").open() as f:
    caps={int(t["j"]):int(t["radius"]) for t in csv.DictReader(f) if t["cutoff"]=="double"}
hist=defaultdict(lambda:[0]*22)
seen=set()
first={}
subset=set()
prime_points=set()
for line in sys.stdin:
    if line.startswith("Finished "):
        continue
    tag,*tokens=line.split()
    assert tag=="ROW"
    h,a,b,d,both=map(int,tokens)
    j,_,_=scales[h]
    assert 0<a<=caps[j] and abs(b)<=caps[j] and 0<=d<=10 and both in (0,1)
    assert (h,a,b) not in seen
    seen.add((h,a,b))
    hist[h][d]+=1
    hist[h][11+d]+=both
    item=(a,b,h,d,both)
    first[h]=min(item,first.get(h,item))
    if d==10:
        subset.add(item)
    if d==0:
        prime_points.add((h,a,b))
subset.update(first.values())
print(len(seen),"distinct surviving starts across",len(first),"scales.")
assert set(hist)==set(scales)
for line in (HERE/"histogram.txt").read_text().splitlines():
    j,h,*row=map(int,line.split())
    assert hist.pop(h)==row
assert not hist

expected=set()
for j in (17,20):
    for line in (HERE/f"hits{j}.txt").read_text().splitlines():
        _,h,_,_,_,*raw=map(int,line.split())
        _,c,d=scales[h]
        for a,b in zip(raw[::2],raw[1::2]):
            if min((m*a-3*r*d)**2+3*(m*b+r*c)**2 for m,r in forms(2))>10**9:
                expected.add((h,a,b))
assert expected==prime_points
print(len(expected),"all-prime starts agree by position, after the minimum reading cutoff.")

for a,b,h,D,both in sorted(subset):
    j,c,d=scales[h]
    ns=[m*m*(a*a+3*b*b)+3*r*r*h+6*m*r*(b*c-a*d) for m,r in forms(2)]
    assert len(set(ns))==10 and min(ns)>10**9 and h not in ns
    counts=0
    strong=True
    for n in ns:
        f=factorint(n)
        assert prod(p**e for p,e in f.items())==n and all(isprime(p) for p in f)
        assert sum(f.values())<=2 and min(f)**3>n
        counts+=sum(f.values())==2
        strong &= min(f)**5>n**2
    assert counts==D and strong==bool(both)
print("Both classifications verified by independent factorization on",len(subset),"starts.")
