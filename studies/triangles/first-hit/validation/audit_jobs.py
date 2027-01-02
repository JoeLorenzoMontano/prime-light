"""No original search results are used in the second enumeration."""
import csv
from pathlib import Path

with open('predictions.csv') as f:
    caps = {(int(row['j']), int(row['k'])): int(row['radius'])
            for row in csv.DictReader(f) if row['model']=='integrated'
            and row['multiplier']==('1.0' if row['k']=='10' else '2.0')}
assert len(caps)==12
for line in Path('bands.txt').read_text().splitlines():
    j,h,c,d = map(int,line.split())
    for k in (2,6,10):
        print(j,h,c,d,k,caps[j,k])
