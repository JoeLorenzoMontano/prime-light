"""Finite checks for notes/correction.md. Requires Python 3.10+ and SymPy."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import prod
from pathlib import Path
from sympy import isprime

if not __debug__:
    raise RuntimeError("Enable Python assertions.")
data = Path(__file__).resolve().parents[2]/"data"


def positions(d):
    return [(1,1),(1,-1)] + [(5**i,r) for i in range(1,d+1) for r in (-3,-1,1,3)]


def labels(a,b,c,d,depth):
    return [(m*a-3*r*d)**2+3*(m*b+r*c)**2 for m,r in positions(depth)]


def test_adjacent():
    # All unit steps and starts modulo 7. Six positions suffice.
    cases = 0
    for c,d in product(range(7),repeat=2):
        if (c*c+3*d*d)%7:
            for a,b in product(range(7),repeat=2):
                assert all(v%7 for v in labels(a,b,c,d,1)) == (a==b==0)
                cases += 1
    left = set(positions(2))
    right = {(m*5,r) for m,r in left}
    assert len(left&right)==6 and left|right==set(positions(3))
    possible = []
    checked = 0
    for (m,r),(n,s),sig,tau in product(left-right,right-left,(-1,1),(-1,1)):
        checked += 1
        assert n==125
        ka,kb = 3*(r-sig*s),tau*s-r
        assert abs(ka)<abs(m-n*sig)  # excludes d=1, a>0
        if F(ka,m-n*sig)<=0:
            continue
        assert ka%7  # 7 | a forces 7 | d
        if kb%7:     # 7 | b would force 7 | c
            continue
        assert kb==0
        ratio = F(ka,m-n*sig)
        if ratio.numerator%3==0:  # then 3 | a
            continue
        possible.append((m,r,n,s,sig,tau,ratio))
    assert checked==64 and possible==[(1,1,125,1,-1,1,F(1,21))]
    for a,c in product(range(1,13), repeat=2):
        d=21*a
        assert (a-3*d)**2+3*c*c==(125*a-3*d)**2+3*c*c
    print(f'{cases} unit-step/start tests modulo 7. All {checked} sign and position cases checked.')
    print('Only possible extra equality has b=0, d=21a. This does not prove attainability.')
    # With b=0 the parity and 7 tests require a positive multiple of 14.
    min_a=next(a for a in range(1,15) if a%2==0 and a%7==0)
    floor=1+3*(21*min_a)**2
    assert floor==259309 and floor>250000
    print(f'Every possible exception has scale at least {floor}.')
    hits=0
    for file in ('inner14.txt','hits14.txt'):
        for row in (data/file).read_text().splitlines():
            h,a,b,c,d = map(int,row.split())
            assert a>0 and c>0 and d>0 and h==c*c+3*d*d and isprime(h)
            l = set(labels(a,b,c,d,2))
            r = set(labels(5*a,5*b,c,d,2))
            assert len(l)==len(r)==10 and len(l&r)==6
            assert l|r==set(labels(a,b,c,d,3)) and len(l|r)==14
            assert all(7<p<2**64 and p!=h and isprime(p) for p in l|r)
            assert not (b==0 and d==21*a)
            hits+=1
    assert hits==74
    print(f'{hits} actual fourteen-prime examples split into two ten-prime starts sharing six primes.')


def test_runs():
    # Each row may fail, pass its central pair only, or pass all four readings.
    cases=0
    for depth in (1,2,3,4):
        for rows in product(range(3),repeat=9):
            ok=[rows[i]>=1 and all(x==2 for x in rows[i+1:i+depth+1])
                for i in range(9-depth)]
            deeper=sum(rows[i]>=1 and all(x==2 for x in rows[i+1:i+depth+2])
                       for i in range(8-depth))
            ends=[i for i,v in enumerate(ok) if v and (i+1==len(ok) or not ok[i+1])]
            assert sum(ok)-deeper==len(ends)
            assert bool(ends)==any(ok)
            assert all(b-a>depth for a,b in zip(ends,ends[1:]))
            cases+=1
    print(f'{cases} finite orbit tests for run endings and disjointness.')


def test_local():
    # In a field absorb delta into the unit step. The inert field is F_p[delta].
    cases = 0
    for p,d in product((5,7,11,13,19),range(4)):
        Q=p if p%3==1 else p*p
        slopes={m*pow(r,-1,p)%p for m,r in positions(d)}-{0}
        v=F(Q-len(slopes),Q)
        pi=F(len(slopes),(Q-len(slopes))*(Q-1))
        def mul(t,x):
            return ((x//p*t)%p)*p+(x%p*t)%p
        bad=[{mul(t,x) for t in slopes}-{0} for x in range(Q)]
        w=[F(Q-1-len(s),Q-1)/v for s in bad]
        assert w==[1-pi+pi*Q*(x==0) for x in range(Q)]
        assert sum(w)==Q
        for x in range(Q):
            # Joint and separate factors have the same one-start marginal.
            joint=sum(Q-1-len(bad[x]|b) for b in bad)
            assert F(joint,Q*(Q-1))/v**2==w[x]
            cases+=Q
    print(f'{cases} field residue pairs for the variance argument.')


def test_grid():
    # Direct norm enumeration against the auxiliary random-ideal mixture (4).
    # Use one inert and two split primes. Each item gives p, root or None.
    fields=[(5,None),(7,2),(7,-2),(13,6),(13,-6)]
    local={}
    for p in (5,7,13):
        units=[(c,d) for c,d in product(range(p),repeat=2) if (c*c+3*d*d)%p]
        for depth in (0,1,2):
            counts=Counter()
            for a,b in product(range(p),repeat=2):
                counts[a,b]=sum(all(t%p for t in labels(a,b,c,d,depth)) for c,d in units)
            avg=F(sum(counts.values()),p*p)
            local[p,depth]={z:n/avg for z,n in counts.items()}
    cases=0
    for depth in (0,1,2):
        variants=[]
        for (p,root) in fields:
            Q=p if root is not None else p*p
            assert root is None or (root*root+3)%p==0
            v=len({m*pow(r,-1,p)%p for m,r in positions(depth)}-{0})
            pi=F(v,(Q-v)*(Q-1))
            variants.append(((1-pi,None),(pi*Q,(p,root))))
        for radius in (1,2,5,7,11,14,24):
            pts=[(a,b) for a in range(1,radius+1) for b in range(-radius,radius+1)
                 if a%3 and (a+b)%2==0]
            direct=sum(prod(local[p,depth][a%p,b%p] for p in (5,7,13)) for a,b in pts)
            mixture=0
            for choices in product(*variants):
                weight=prod(t for t,_ in choices)
                tests=[item for _,item in choices if item]
                count=sum(all((a%p==0 and b%p==0) if root is None
                              else (a-root*b)%p==0 for p,root in tests) for a,b in pts)
                mixture+=weight*count
            assert mixture==direct
            cases+=1
    print(f'{cases} grid totals match exact unit-step enumeration at 5, 7 and 13.')


if __name__=='__main__':
    test_adjacent()
    test_runs()
    test_local()
    test_grid()
