"""Finite checks on the change of center in the reading-incidence argument."""
from fractions import Fraction as F
from itertools import product
from math import isqrt


def mul(u, v):
    a,b = u
    c,d = v
    return a*c-3*b*d, a*d+b*c


def add(u, v):
    return u[0]+v[0], u[1]+v[1]


def scale(k, v):
    return k*v[0], k*v[1]


def reading(m,r,Z,H):
    return add(scale(m,Z), scale(r,mul((0,1), H)))


positions = [(m,r) for m in [1,5,25] for r in ([1,-1] if m==1 else [1,-1,3,-3])]
slopes = {F(m,r) for m,r in positions}
assert len(slopes)==10
n = k = 0
for m,r in positions:
    centers = {F(m)} | {m-r*t for t in slopes if t != F(m,r)}
    assert len(centers) == 10 and 0 not in centers
    for p in range(7,1000,6):
        if any(p%d==0 for d in range(2,isqrt(p)+1)):
            continue
        original = {0}|{t.numerator*pow(t.denominator,-1,p)%p for t in slopes}
        shifted = {0}|{t.numerator*pow(t.denominator,-1,p)%p for t in centers}
        assert shifted == {(m-r*t)%p for t in original}
        k += 1
    for a,b,c,d in product(range(1,5),range(-3,4),range(1,5),range(1,5)):
        Z,H = (a,b),(c,d)
        P=reading(m,r,Z,H)
        assert add(P,scale(-m,Z)) == scale(r,mul((0,1),H))
        for u,v in positions:
            assert scale(r,reading(u,v,Z,H)) == add(scale(v,P),scale(r*u-m*v,Z))
            n += 1
print(f"Verified {n:,} reading identities and {k:,} split-prime coordinate changes.")
