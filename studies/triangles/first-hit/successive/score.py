"""Rebuild forecasts from published training flags and evaluation counts."""
from fractions import Fraction
from math import prod, sqrt
from statistics import mean, stdev
from sympy import isprime
from design import HERE, N, sample
import sys
sys.path.insert(0,str(HERE.parent/'halves'))
from extract_halves import values


def forecast():
    q = Fraction(1)
    last = 86808
    with open(HERE/'train.txt') as fh:
        for stage,row in zip(range(1,9),fh,strict=True):
            j,n,y,*flags,pairs = map(int,row.split())
            assert stage==j and n==last and len(flags)==6
            assert max(flags)<=n-y<=sum(flags)<=n-y+pairs
            q *= Fraction(prod(n-f for f in flags),n**6)
            last = y
    assert last==3685
    return q


def run():
    q = forecast()
    rows = []
    with open(HERE/'counts.txt') as file, open(HERE/'witnesses.txt') as w:
        for (h,c,d),line,wit in zip(sample(),file,w,strict=True):
            step,a,n,m,x = map(int,line.split())
            assert h==step and a>=n>=m>=x>=0
            cc,dd,*coords = map(int,wit.split())
            assert (c,d)==(cc,dd) and len(coords)==2*x
            hits = set(zip(coords[::2],coords[1::2]))
            assert len(hits)==x
            for i,j in hits:
                assert all(map(isprime,values(h,c,d,i,j)))
            rows.append((a,n,m,x))
    assert len(rows)==N
    counts = [sum(col) for col in zip(*rows)]
    prob = {n:float(1-(1-q)**n) for n in {r[1] for r in rows}}
    errors = [int(x>0)-prob[n] for a,n,m,x in rows]
    print('trained_completion_probability',f'{float(q):.12f}')
    print('scales initial four_prime half_way complete',N,*counts)
    covered = sum(x>0 for a,n,m,x in rows)
    expected = sum(prob[n] for a,n,m,x in rows)
    print('coverage_observed_expected',covered,f'{expected:.6f}')
    print('coverage_pct_observed_expected',f'{100*covered/N:.6f}',f'{100*expected/N:.6f}')
    print('observed_minus_forecast_pp',f'{100*mean(errors):.6f}')
    print('paired_se_pp_conditional_on_training',f'{100*stdev(errors)/sqrt(N):.6f}')
    print('hits_observed_expected',counts[-1],f'{float(counts[1]*q):.6f}')
    print('ordered_pairs',sum(x*(x-1) for a,n,m,x in rows))


if __name__=='__main__':
    assert __debug__
    run()
