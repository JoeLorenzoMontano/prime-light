"""Reconstruct radial scores using density/replay.sh rough's TRACE_ROUGH stream."""
from collections import defaultdict
from itertools import product
from math import comb
import sys

if not __debug__:
    raise RuntimeError("Leave assertions enabled.")

# Each retained start contributes one minus its number of semiprime readings.
def inspect(rows, width):
    bucket=defaultdict(lambda:[0,0,0])
    for radius,d in rows:
        item=bucket[(radius-1)//width]
        item[0]+=1
        item[1]+=int(d==0)
        item[2]+=1-d
    actual=sum(d==0 for _,d in rows)
    recovered=sum(max(score,0) for _,_,score in bucket.values())
    risk=sum(hits*(n-1) for n,hits,_ in bucket.values())
    ties=sum(comb(n,2) for n,_,_ in bucket.values())
    assert 0<=actual-recovered<=risk
    first=min(((r-1)//width for r,d in rows if d==0),default=None)
    seen=min((r for r,(_,_,score) in bucket.items() if score>0),default=None)
    assert seen is None or first is not None and seen>=first
    assert first==seen or risk>0
    return (actual,recovered,int(actual>0),int(recovered>0),int(first!=seen),risk,ties)

# Exact small cases. Also exercise ties with multiple primes and extreme scores.
for entries in product((0,1,2,10),repeat=6):
    for w in (1,2,3):
        inspect(list(zip((1,1,2,2,3,3),entries)),w)
print("Passed 12288 small radial comparisons.")
if len(sys.argv)==1:
    sys.exit()
tables=[defaultdict(list),defaultdict(list)]
with open(sys.argv[1]) as f:
    for line in f:
        if line.startswith("Finished "):
            continue
        tag,h,a,b,d,both=line.split()
        assert tag=="ROW" and both in ("0","1")
        pair=(max(int(a),abs(int(b))),int(d))
        tables[0][int(h)].append(pair)
        if int(both):
            tables[1][int(h)].append(pair)

print("gate width starts recovered covered confirmed first_bin_mismatches ordered_risk_pairs all_unordered_pairs")
for label,table,total in zip(("1/3","2/5"),tables,(502279,78612)):
    assert len(table)==1152 and sum(map(len,table.values()))==total
    for w in (1,14,70,700,7000,70000):
        totals=tuple(map(sum,zip(*(inspect(rows,w) for rows in table.values()))))
        assert totals[0]==2550 and totals[2]==1030
        print(label,w,*totals)
