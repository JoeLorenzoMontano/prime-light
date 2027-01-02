"""Exact bounds for the moment frontier, with no numerical optimization packages."""
from fractions import Fraction as F
from itertools import combinations
from math import comb, prod

rows = [
    ('0.111111111111', (1,)),
    ('0.125000000000', (1,10)),
    ('0.264425467291', (1,3,4)),
    ('0.304144601227', (1,3,4,10)),
    ('0.459882358976', (1,3,4,6,7)),
    ('0.529935833983', (1,3,4,5,6,10)),
    ('0.707075389666', (1,3,4,5,6,7,8)),
]


def candidates(k):
    for roots in combinations(range(1,11),k):
        coefs=[comb(10,d)*prod(F(r-d,r) for r in roots) for d in range(11)]
        if max(coefs[1:])<=0:
            yield roots,coefs


def exp_bounds(x):
    assert 0<x<1
    term=s=F(1)
    for i in range(1,25):
        term*=x/i
        s+=term
    return s,s+term*x/25/(1-x/26)


def box(lo,hi):
    m=10**9
    a,b=lo*m//1,-((-hi*m)//1)
    assert 0<b-a<=2
    return f'({a//m}.{a%m:09d},{b//m}.{b%m:09d})'


for k,(center,winner) in enumerate(rows,1):
    qlo,qhi=F(center)-F(1,10**12),F(center)+F(1,10**12)
    sets=list(candidates(k))
    assert len(sets)>0 and winner in dict(sets)
    for roots,c in sets:
        assert sum(a*qhi**d for d,a in enumerate(c))<0
        assert (sum(a*qlo**d for d,a in enumerate(c))>0)==(roots==winner)
    blo=1/(1+exp_bounds(qhi)[1])
    bhi=1/(1+exp_bounds(qlo)[0])
    print(k,len(sets),winner,box(qlo,qhi),box(blo,bhi))
    if k==1:
        assert sum(v*F(1,9)**j for j,v in enumerate(dict(sets)[winner]))==0
        assert blo>F(47,100)
    if k==2:
        assert sum(v*F(1,8)**j for j,v in enumerate(dict(sets)[winner]))==0
        assert bhi<F(47,100)
    if k==7:
        assert bhi<F(1,3)

print('Verified all roots and all candidate signs over the indicated intervals.')
