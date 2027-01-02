"""Make the small offline data file used in the existing Prime Light lab."""
import csv
import json

with open('results.csv') as f:
    rows = list(csv.DictReader(f))
out = {}
for r in rows:
    if r['model']!='integrated':
        continue
    out.setdefault(r['k'],{}).setdefault(r['band'],[]).append([
        float(r['multiplier']),int(r['n']),int(r['scales']),float(r['expected_scales']),
        int(r['radius']) if r['radius'] else None])
assert set(out)=={'2','6','10'}
for groups in out.values():
    assert set(groups)=={'12','18','23','26','all'}
    assert all([r[0] for r in group]==[0.5,1.,1.5,2.] for group in groups.values())
print('const firstHitData='+json.dumps(out,separators=(',',':'))+';')
