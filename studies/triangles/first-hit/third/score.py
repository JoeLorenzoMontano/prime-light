"""Reproduce the single locked test and descriptive tables from compact lists."""
from fractions import Fraction as F
from itertools import product
from math import ceil, comb, fsum, prod, sqrt
from pathlib import Path
from sympy import isprime
from plan import BANDS, sample


def load(j):
    src = Path(f'lists{j}.txt').read_text().splitlines()
    assert len(src)==1+BANDS[j][0]
    rows = []
    for line,(h,c,d) in zip(src[1:],sample(j)):
        z,A,x,rank,*fields = map(int,line.split())
        assert z==h and 0<=x<=A and len(fields)==22+3*x and min(fields[:22])>=0
        p = 17*A//50
        early,late = fields[:11],fields[11:22]
        assert (sum(early),sum(late),early[0]+late[0])==(p,A-p,x)
        assert rank==(fields[22] if x else 0)
        prev,key = 0,(0,0,0)
        for r,a,b in zip(fields[22::3],fields[23::3],fields[24::3]):
            radius = max(a,abs(b))
            assert prev<r<=A and key<(radius,a,b) and a>0 and radius<=BANDS[j][1]
            assert a%7==b%7==0
            ns = [(m*a-3*t*d)**2+3*(m*b+t*c)**2 for m in (1,5,25)
                  for t in (-3,-1,1,3) if m!=1 or abs(t)==1]
            assert len(set(ns))==10 and min(ns)>7 and h not in ns and all(map(isprime,ns))
            prev,key = r,(radius,a,b)
        assert early[0]==sum(r<=p for r in fields[22::3])
        chance = 1-F(comb(A-p,x),comb(A,x))
        rows.append((A,x,p,early[0],chance,early,late))
    return rows


def bound(ps,k):
    # Lower approximations to exact masses. Convolution has nonnegative
    # coefficients and preserves total mass before rounding.
    B = 1<<128
    mass = [B]
    for p in ps:
        if p:
            a,b = p.numerator,p.denominator
            mass = [((b-a)*x+a*y)//b for x,y in zip(mass+[0],[0]+mass)]
    lower = sum(mass[k:])
    loss = B-sum(mass)
    assert 0<=loss<=(len(ps)+1)**2
    return F(lower,B),F(lower+loss,B)


def report(tag,rows):
    n = len(rows)
    A,X,P,Y = (sum(r[i] for r in rows) for i in range(4))
    T = sum(y>0 for a,x,p,y,*_ in rows)
    E = fsum(r[4] for r in rows)
    sd = sqrt(fsum(q*(1-q) for *_,q,e,l in rows))
    print(f'{tag:>6} {n:4} {A:7} {P:7} {X:4} {sum(r[1]>0 for r in rows):4} '
          f'{Y:4} {T:4} {E:11.6f} {sd:9.6f} {100*(T-E)/n:+10.6f}')
    return T,E,Y


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    ps = [F(0),F(1),F(4,7),F(5,9),F(1,2)]
    for k in range(len(ps)+2):
        lo,hi = bound(ps,k)
        exact = sum(prod(p if v else 1-p for p,v in zip(ps,b))
                    for b in product((0,1),repeat=len(ps)) if sum(b)>=k)
        assert lo<=exact<=hi
    data = {j:load(j) for j in BANDS}
    rows = data[18]+data[19]
    assert len(rows)==3072
    print(' group    n  starts  prefix hits full    Y    T        E[T]     sd[T]  excess_pp')
    T,E,Y = report('all',rows)
    for j,s in data.items():
        report(j,s)
    for x in sorted(set(r[1] for r in rows)):
        report(f'x={x}',[r for r in rows if r[1]==x])
    lo,hi = bound([r[4] for r in rows],T)
    mul = 10**28
    print('Inclusive reference tail bounds, in units of 10^-28:',int(lo*mul),ceil(hi*mul))
    assert hi<F(1,20) or lo>F(1,20)
    print('One-sided p < 0.05:',hi<F(1,20))
    EY = fsum(F(x*p,a) for a,x,p,*_ in rows if a)
    print(f'Prefix hits observed {Y}, expected {EY:.6f}, excess {Y-EY:+.6f}')
    print(f'Prefix hits beyond the first observed {Y-T}, expected {EY-E:.6f}, excess {Y-T-EY+E:+.6f}')
    for i,name in [(5,'prefix'),(6,'rest')]:
        print(name,'by number of composite readings from 0 to 10:',*(sum(r[i][j] for r in rows) for j in range(11)))
    print('All verified reading labels:',10*sum(r[0] for r in rows))
