"""Validate old and new witness files, then emit one ordered comparison CSV."""
from pathlib import Path
from collections import Counter
from statistics import median
from math import exp
import csv
from sympy import primerange
import check_data

HERE=Path(__file__).resolve().parent
def load(name):
    return check_data.read_rows(HERE/name)

def rows():
    archived = [ (7,1340,100,2,1) ] + load('archived.txt') + load('fresh.txt')
    updated = [archived[0]] + load('revised/base.txt') + load('revised/fresh.txt')
    targets = [p for p in primerange(1,50001) if p%6==1]
    if [r[0] for r in archived]!=targets or [r[0] for r in updated]!=targets:
        raise ValueError('Coverage failure')
    for before,after in zip(archived,updated):
        old,_=check_data.verify(before,622475)
        new,values=check_data.verify(after,390866)
        if new>old or before[3:]!=after[3:]:
            raise ValueError((before,after))
        yield [*after,before[1],before[2],old,new,old-new,*values]

def main():
    data = list(rows())
    with (HERE/'corrected.csv').open('w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(['h','a','b','c','d','a_archived','b_archived','r_archived','r_corrected','reduction',
                    'n1_minus1','n1_plus1']+[f'n{m}_{i}' for m in (5,25) for i in ('minus3','minus1','plus1','plus3')])
        w.writerows(data)
    with (HERE/'expected.csv').open() as f:
        pred={int(r['h']):r for r in csv.DictReader(f)}
    for group in (data[1:611],data[611:],data):
        print('Range',group[0][0],'to',group[-1][0],len(group),'scales')
        print('Strict improvements',sum(bool(row[9]) for row in group))
        print('Old and corrected medians',median(row[7] for row in group),median(row[8] for row in group))
        print('Old and corrected largest radii',max(row[7] for row in group),max(row[8] for row in group))
        print('Largest revised reading',max(max(row[10:]) for row in group))
        print('R, archive, revised, model (anchor the inner square at observed coverage)')
        for r in (107520,215040,591745):
            forecast=sum(1 if row[8]<=3360 else 1-exp(-float(pred[row[0]][f'lambda_10_{r}'])) for row in group)
            print(r, sum(row[7]<=r for row in group),sum(row[8]<=r for row in group),round(forecast,3))
    print('PASS: each of the 2,556 revised and archived rows is a ten-prime witness.')
if __name__=='__main__': main()
