"""Proposed fresh-range comparison only. No search results used."""
import csv
from math import exp
from pathlib import Path
import numpy as np
from intensity import CAP,forms,means,intensity_constant,primes

def main():
    lo,hi=50000,250000
    pairs={c*c+3*d*d:(c,d) for c in range(1,501) for d in range(1,290)}
    rows=[(p,*pairs[p]) for p in primes(hi) if p>lo and p%6==1]
    print(len(rows),'eligible scales in (50000,250000]. No observations here.')
    results={}
    for depth,r in ((2,107520),(3,663936),(4,663936)):
        fs=forms(depth)
        C=intensity_constant(fs,CAP)
        lam=means(fs,rows,r,C)
        comp=means(fs,rows[::50],r,C,order=16)
        print('Integration check on every 50th row, max relative change at order 16',max(abs(comp/lam[::50]-1)))
        results[f'lambda_{2+4*depth}_{r}']=lam
        print(2+4*depth,'readings, R',r,': expected hits',float(lam.sum()),'scales with hits',sum(1-exp(-x) for x in lam))
    path=Path(__file__).resolve().with_name('future.csv')
    with path.open('w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(['h','c','d',*results])
        for i,row in enumerate(rows):
            w.writerow([*row,*[f'{v[i]:.12g}' for v in results.values()]])
if __name__=='__main__': main()
