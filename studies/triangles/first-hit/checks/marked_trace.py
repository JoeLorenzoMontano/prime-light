"""Retrospective pooled moment comparison, using the archived endpoint replay."""
import sys
from collections import Counter
from fractions import Fraction as F
from math import prod
from pathlib import Path

# Run from the first-hit directory with the path to the full endpoint trace.
sys.path.insert(0, str(Path.cwd()/'isolation'))
from score import R, sample

rows = [
    (F(1,3), (2,3,4,5,7,8), (1,3,4,5,6,7,8)),
    (F(2,5), (2,3,5,6), (1,3,4,5,6)),
    (F(9,20), (2,3), (1,3,4)),
    (F(47,100), (), (1,)),
    (F(19,40), (), (1,)),
    (F(49,100), (), (1,)),
]
counts={beta:Counter() for beta,_,_ in rows}
starts={h:(c,d) for h,c,d in sample()}
table=Path('isolation/counts.txt').read_text().splitlines()
cutoffs=[F(x) for x in table[0].split()[2:]]
expected={int(h):dict(zip(cutoffs,map(int,cs))) for h,_,*cs in
          (line.split() for line in table[1:])}
seen={h:Counter() for h in starts}
witnesses={h:set() for h in starts}
assert set(starts)==set(expected)
forms=[(1,-1),(1,1)]+[(m,r) for m in (5,25) for r in (-3,-1,1,3)]
with open(sys.argv[1]) as stream:
    for line in stream:
        row=list(map(int,line.split()))
        if len(row)==2:
            continue
        h,a,b,*ps=row
        assert len(ps)==10
        assert 0<a<=R and abs(b)<=R
        c,d=starts[h]
        ns=[(m*a-3*r*d)**2+3*(m*b+r*c)**2 for m,r in forms]
        assert len(set(ns))==10 and h not in ns and min(ns)>7
        pairs=[(p,n) for p,n in zip(ps,ns) if p]
        assert all(p>997 and n%p==0 and p**2<=n and p**3>n for p,n in pairs)
        if not pairs:
            witnesses[h].add((a,b))
        for beta,_,_ in rows:
            if any(p**beta.denominator<=n**beta.numerator for p,n in pairs):
                break
            counts[beta][len(pairs)]+=1
            seen[h][beta]+=1

for line in Path('isolation/starts.txt').read_text().splitlines():
    h,k,*data=map(int,line.split())
    assert witnesses[h]==set(zip(data[9::2],data[10::2]))
    assert len(witnesses[h])==k==expected[h][F(1,2)]
for h in starts:
    for beta,_,_ in rows:
        if beta in expected[h]:
            assert seen[h][beta]==expected[h][beta]
print('Checked five common cutoffs and genuine coordinates across',len(starts),'scales.')

def lagrange(b,nodes,r=0):
    return sum(v*prod((F(d-j,r-j) for j in nodes if j!=r), start=F(1))
               for d,v in enumerate(b))

for beta,rs,ms in rows:
    b=[counts[beta][d] for d in range(11)]
    print(str(beta),sum(b),b)
    u=(0,)+rs
    v=(0,)+ms
    cap=1+b[0]/(lagrange(b,u)-b[0])
    w=[cap*x for x in b]
    for r in u:
        w[r]-=(cap-1)*lagrange(b,u,r)
    assert w[0]==0 and all(0<=x<=cap*y for x,y in zip(w,b))
    for j in range(len(rs)+1):
        assert sum(x*i**j for i,x in enumerate(w))==sum(x*i**j for i,x in enumerate(b))
    lower=lagrange(b,v)
    print(f'  cap={float(cap):.6f}  lower={lower}  ratio={float(lower/b[0]):.6f}')
    if beta==F(47,100):
        quadratic=lagrange(b,(0,1,10))
        assert quadratic==lower+sum(x*F(i*(i-1),10) for i,x in enumerate(b))
        print(f'  quadratic lower={quadratic}  ratio={float(quadratic/b[0]):.6f}')
