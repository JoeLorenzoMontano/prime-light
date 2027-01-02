"""Generate input for the independent scans from the frozen cutoffs only."""
import csv
import sys
from pathlib import Path
from collections import Counter
here = Path(__file__).resolve().parent
mode, = sys.argv[1:]
assert mode in ("prime", "audit", "rough")
key = "median" if mode=="audit" else "double"
with (here/"forecast.csv").open() as f:
    caps = {int(r["j"]):int(r["radius"]) for r in csv.DictReader(f) if r["cutoff"]==key}
seen = Counter()
for line in reversed((here/"scales.txt").read_text().splitlines()):
    j,h,c,d = map(int,line.split())
    seen[j]+=1
    if mode=="rough" and j not in (17,20):
        continue
    k = (10,) if mode=="audit" else (0,0)
    print(j,h,c,d,*k,caps[j])
assert seen=={13:640,17:640,20:512,24:192,27:64}
