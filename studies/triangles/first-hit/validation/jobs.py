"""Build complete rectangular search limits from the frozen table."""
import csv

with open("predictions.csv") as f:
    caps = {(int(p["j"]),int(p["k"])): int(p["radius"]) for p in csv.DictReader(f)
            if p["model"]=="integrated" and p["multiplier"]=="2.0"}
assert len(caps)==12
with open("bands.txt") as f:
    for row in f:
        j,h,c,d = map(int,row.split())
        print(j,h,c,d,*(caps[j,k] for k in (2,6,10)))
