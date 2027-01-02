"""Exploratory simultaneous screens within rows with four genuine readings."""
from fractions import Fraction
from math import prod
from pathlib import Path
import sys
from collections import defaultdict
from functools import reduce
from operator import or_
from energy import sample,HERE
from extract_halves import values


def run(trace):
    steps={h:(c,d) for h,c,d in sample()}
    rows=defaultdict(list)
    closed=set()
    with open(trace) as f:
        for line in f:
            h,a,*rest=map(int,line.split())
            assert h not in closed
            if not rest:
                closed.add(h)
                continue
            b,*ps=rest
            if any(ps[:4]):
                continue
            bits=[0]*8
            ns=values(h,*steps[h],a,b)
            assert max(ns)<2**48
            for i,(n,p) in enumerate(zip(ns[4:],ps[4:],strict=True)):
                if not p:
                    continue
                assert n%p==0 and 997<p<=n//p and p**3>n
                for fct in (p,n//p):
                    if 2**16<fct<=2**24:
                        j=(fct-1).bit_length()-17
                        assert 2**(16+j)<fct<=2**(17+j)
                        bits[j]|=1<<i
            bits.extend([reduce(or_,bits,0), sum((1<<i) for i,p in enumerate(ps[4:]) if p)])
            rows[h].append(bits)
    assert closed==set(steps)
    assert sum(map(len,rows.values()))==86808
    print('steps with a nonempty four-prime group',len(rows))
    actual=[0]*10
    predicted=[Fraction(0)]*10
    scores=[[] for _ in range(10)]
    with open(HERE.parent/'halves'/'counts.txt') as f:
        for line in f:
            h,_,_,_,x,*_=map(int,line.split())
            n=len(rows[h])
            assert n>=x
            if not n:
                continue
            for j,block in enumerate(zip(*rows[h],strict=True)):
                a=block.count(0)
                assert a>=x
                c=[sum((v>>i)&1==0 for v in block) for i in range(6)]
                e=Fraction(prod(c),n**5)
                assert a<=min(c) and e<=min(c)
                actual[j]+=a
                predicted[j]+=e
                if j==9:
                    assert a==x
                scores[j].append((a-e)**2/n**2)
    print('lower_power upper_power actual expected actual_minus_expected')
    for j,(v,e) in enumerate(zip(actual[:8],predicted[:8])):
        print(16+j,17+j,v,f'{float(e):.6f}',f'{float(v-e):.6f}')
    print('total passing row-window combinations',sum(actual[:8]),f'{float(sum(predicted[:8])):.6f}')
    print('observed minus expected pp',f'{float(100*(sum(actual[:8])-sum(predicted[:8]))/(86808*8)):.6f}')
    print('mean squared within-scale difference',f'{float(sum(map(sum,scores[:8]))/sum(map(len,scores[:8]))):.9f}')


    print('criterion actual expected actual_minus_expected mean_squared_difference')
    for j,label in [(8,'union'),(9,'prime')]:
        print(label,actual[j],f"{float(predicted[j]):.6f}",f"{float(actual[j]-predicted[j]):.6f}",
              f"{float(sum(scores[j])/len(scores[j])):.9f}")


if __name__=='__main__':
    assert __debug__
    run(sys.argv[1])
