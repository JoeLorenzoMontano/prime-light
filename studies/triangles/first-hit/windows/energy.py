"""Exact finite arithmetic and retrospective application on the sign study."""
from collections import Counter,defaultdict
from fractions import Fraction as F
from itertools import combinations,product
from math import comb
from pathlib import Path
import sys

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'halves'))
from plan import sample


def check_examples():
    # On uniform independent bits use tests 2*bit-1. Gram row sum is row count.
    m=4
    bits=list(product((0,1), repeat=m))
    n=len(bits)
    for mask in range(1<<n):
        hits=[0]*m
        for i,row in enumerate(bits):
            if mask>>i&1:
                for j,v in enumerate(row):
                    hits[j]+=2*v-1
        assert sum(x*x for x in hits)<=n*mask.bit_count()
    print('common 0/1 selectors checked on four bits',1<<n)
    # Changing the selector to bit j each time violates the same bound.
    m=8
    n=2**m
    assert m*(n//2)**2>n*n
    print('adaptive selector squared sum vs even the full-mass bound',m*(n//2)**2,n*n)
    # Keep just odd-parity rows. With even m the all-pass row disappears.
    rows=[row for row in product((0,1), repeat=m) if sum(row)%2]
    for deleted in range(m):
        assert len({row[:deleted]+row[deleted+1:] for row in rows})==2**(m-1)
    assert not any(all(row) for row in rows)
    print('odd parity projections of size seven uniform, all-pass count',0)
    tests=0
    for m in range(1,13):
        for b in range(1,m+1):
            a=set(range(b))
            for K in (2,5,64):
                exact=sum(K**len(a.intersection(c))-1 for c in combinations(range(m),b))
                by_overlap=sum((K-1)**j*comb(b,j)*comb(m-j,b-j) for j in range(1,b+1))
                assert exact==by_overlap
                assert F(exact,comb(m,b))<=(1+F((K-1)*b,m))**b-1
                tests+=1
    print('overlap checks',tests)


def load_rows(path):
    pool={h:(c,d,[]) for h,c,d in sample()}
    done=set()
    with open(path) as f:
        for line in f:
            h,a,*rest=map(int,line.split())
            assert h not in done and h in pool
            if not rest:
                done.add(h)
                continue
            c,d,rows=pool[h]
            b,*ps=rest
            assert len(ps)==10
            pre=next((i for i,p in enumerate(ps) if p),10)
            n=(25*a-9*d)**2+3*(25*b+3*c)**2
            assert n<2**48
            p=ps[-1]
            if p:
                assert n%p==0 and p*p<=n
            factors=(p,n//p) if p else ()
            # Mark failure if either prime factor is in the specified band.
            fail=tuple(sorted({(v-1).bit_length()-1-16 for v in factors
                               if 2**16<v<=2**24}))
            rows.append((pre,fail))
    assert done==set(pool)
    return pool


def replay(path):
    pool=load_rows(path)
    summaries=defaultdict(Counter)
    witness_count=0
    with open(HERE.parent/'halves'/'counts.txt') as f:
        for line in f:
            h,a,_,_,x,*rest=map(int,line.split())
            rows=pool[h][2]
            assert len(rows)==a and sum(k==10 for k,_ in rows)==x and a>0
            assert sum(k>=1 for k,_ in rows)==rest[0]
            witness_count+=x
            m=[0]*8
            overlap=[[0]*8 for _ in range(8)]
            for _,I in rows:
                for j in I:
                    m[j]+=1
                    for i in I:
                        overlap[i][j]+=1
            # Integer Gram of tests a*failure_j - m_j divided by a.
            K=max(sum(abs(a*overlap[i][j]-m[i]*m[j]) for j in range(8))
                  for i in range(8))
            for d in range(4,10):
                count=sum(k>=d for k,_ in rows)
                labels=Counter(j for k,I in rows if k>=d for j in I)
                gap=[a*labels[j]-count*m[j] for j in range(8)]
                lhs=sum(g*g for g in gap)
                rhs=K*count*(a-count)
                assert lhs<=rhs
                summaries[d].update(anchors=count,flags=sum(labels.values()),
                    expected=F(count*sum(m),a),energy=F(lhs,a**4),bound=F(rhs,a**4))
    print('scales rows complete',len(pool),sum(len(x[2]) for x in pool.values()),witness_count)
    print('prefix eligible_rows flags proportional_flags energy_sum upper_sum')
    for d,v in sorted(summaries.items()):
        print(d,v['anchors'],v['flags'],*(f"{float(v[j]):.9f}" for j in ('expected','energy','bound')))
    assert summaries[9]['anchors']==sum(sum(k>=9 for k,_ in row[2]) for row in pool.values())
    print('exact scale and prefix inequalities',6*len(pool))


if __name__=='__main__':
    assert __debug__
    check_examples()
    if len(sys.argv)>1:
        replay(sys.argv[1])
