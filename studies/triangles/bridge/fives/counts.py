"""Fixed-radius hit counts in the square shell beyond the seed region."""
from pathlib import Path
from statistics import mean,pvariance
from collections import Counter
from math import exp
import csv
from verify14 import check,read_rows

HERE=Path(__file__).resolve().parent
def main():
    with (HERE/'expected.csv').open() as f:
        pred={int(r['h']):r for r in csv.DictReader(f)}
    with (HERE/'corrected.csv').open() as f:
        first={int(r['h']):int(r['r_corrected']) for r in csv.DictReader(f)}
    for depth,table,limits in [(2,'all10.txt',[107520,215040]),(3,'third.txt',[331968,663936])]:
        rows=read_rows(HERE/table)
        if rows!=sorted(set(rows)): raise ValueError('duplicate or unordered')
        least={}
        for row in rows:
            check(row,depth)
            h,a,b,_,_=row
            r=max(a,abs(b))
            least[h]=min(least.get(h,r),r)
        if depth==2:
            for h in pred:
                if first[h]>3360 and least.get(h)!=(first[h] if first[h]<=limits[-1] else None):
                    raise ValueError(('minimum mismatch',h))
        for cutoff in limits:
            hits=Counter(h for h,a,b,_,_ in rows if max(a,abs(b))<=cutoff)
            for lo,hi in [(7,10000),(10000,50000)]:
                tests=[h for h in pred if lo<h<=hi]
                obs=[hits[h] for h in tests]
                lam=[float(pred[h][f'lambda_{2+4*depth}_{cutoff}']) for h in tests]
                print(f'{2+4*depth} readings, ({lo},{hi}], R={cutoff}')
                print(f'  Hits {sum(obs)} vs {sum(lam):.3f} expected. Scales {sum(n>0 for n in obs)} vs {sum(1-exp(-v) for v in lam):.3f} expected.')
                print(f'  Variance/mean {pvariance(obs)/mean(obs):.4f}' if sum(obs) else '  Zero hits')
                print('  Distribution (hits, scales)',sorted(Counter(obs).items()))
    print('PASS: checked all recorded hits, and matched the ten-reading minima outside the seed box.')
if __name__=='__main__': main()
