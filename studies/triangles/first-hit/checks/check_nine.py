"""Arithmetic of the ten-point obstruction in notes/nine.md."""
from fractions import Fraction as F
from itertools import product
from math import gcd, prod
from check_exceptions import positions

if not __debug__:
    raise RuntimeError("Enable assertions.")

rows=positions(2)
slopes=[F(m,r) for m,r in rows]
c=[s*v for v in (19531250,500500,-13030875,11,-37908) for s in (1,-1)]
assert len(set(slopes))==10 and gcd(*c)==1
assert sum(abs(x) for x in c)==66201088
for power in range(9):
    assert sum(t**power*v for t,v in zip(slopes,c))==0
# Lagrange interpolation denominators give the unique relation up to scale.
assert len({v*prod(t-u for u in slopes if u!=t) for v,t in zip(c,slopes)})==1
assert sum(t**9*v for t,v in zip(slopes,c))!=0
print('Exact relation through degree 8, failing at 9. Primitive coefficients:', *c)
for a in (1,2):
    tags=[int((-m*a*(1 if r>0 else -1))%3==1) for m,r in rows]
    offset=sum(t*v for v,t in zip(c,tags))
    assert abs(offset)==32023728
    assert sum(t and abs(v)==19531250 for t,v in zip(tags,c))==1
    print(f'a mod 3 = {a}, weighted shift = {offset}.')
alphabets={j:{abs(v) for v,(_,r) in zip(c,rows) if abs(r)==j} for j in (1,3)}
assert [len(alphabets[j]) for j in (1,3)]==[3,2]
possible=[]
for f0 in {0}|alphabets[1]|{-x for x in alphabets[1]}:
    mult=F(f0,c[0])
    if all(mult*v==0 or abs(mult*v) in alphabets[abs(r)] for v,(_,r) in zip(c,rows)):
        possible.append(mult)
assert sorted(possible)==[-1,0,1]
print('Nonconstant surviving frequencies are precisely the two signed multiples with absolute multiplier one.')
seen=0
for a,b in product(range(1,40),range(-21,22)):
    if a%3==0:
        continue
    u,v=2111,1733
    for (m,r),t in zip(rows,slopes):
        j=abs(r)
        x,y=abs(m*a-3*r*v),abs(m*b+r*u)
        assert (3*x//j,3*y//j)==(9*v-3*a*t,3*u+3*b*t)
        assert x%3==(-m*a*(1 if r>0 else -1))%3
        seen+=1
print(f'{seen} position and tag checks using integer coordinates.')
