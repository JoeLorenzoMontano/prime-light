"""Exact checks of the four moment obstructions and the extra-order tests."""
from fractions import Fraction as F
from math import comb, prod

ROWS = [
    (F(1,3), (2,3,4,5,7,8), (1,3,4,5,6,7,8)),
    (F(2,5), (2,3,5,6), (1,3,4,5,6)),
    (F(9,20), (2,3), (1,3,4)),
    (F(19,40), (), (1,)),
]


def log_bounds(beta):
    # q = 2 atanh(1-2 beta)
    x = 1-2*beta
    lo = 2*sum(x**j/j for j in range(1,41,2))
    return lo, lo+2*x**41/(41*(1-x*x))


def lagrange(nodes,r):
    return [prod((F(d-j,r-j) for j in nodes if j!=r), start=F(1))
            for d in range(11)]


def bounds(p,lo,hi):
    terms=[(v*comb(10,d)*lo**d,v*comb(10,d)*hi**d) for d,v in enumerate(p)]
    return sum(min(t) for t in terms),sum(max(t) for t in terms)


def enclosure(lo,hi):
    # Certified six-decimal outward bounds.
    base=10**6
    l=lo*base//1
    h=-((-hi*base)//1)
    assert h-l==1
    return f'({l//base}.{l%base:06d},{h//base}.{h%base:06d})'


for beta,rs,ms in ROWS:
    lo,hi=log_bounds(beta)
    assert lo>0 and hi-lo<F(1,10**18)
    # Simultaneous estimates for all mixing radii in [q-10^-6,q].
    a=lo-F(1,10**6)
    nodes=(0,)+rs
    p=lagrange(nodes,0)
    assert p[0]==1 and min(p)>=0
    assert all((v==0)==(d in rs) for d,v in enumerate(p))
    left,right=bounds(p,lo,hi)
    assert left>1
    cap=enclosure(1+1/(right-1),1+1/(left-1))
    amin=bounds(p,a,hi)[0]-1
    assert amin>0
    if beta!=F(9,20):
        assert amin>1  # density cap below two for all mixing radii
    for r in rs:
        bottom,top=bounds(lagrange(nodes,r),a,hi)
        assert 0<bottom<=top<(1+amin)*comb(10,r)*a**r
    # The degree k+1 minorant attains the exact optimum at the comparison point.
    nodes=(0,)+ms
    m=lagrange(nodes,0)
    assert len(ms)==len(rs)+1 and m[0]==1 and max(m[1:])==0
    for r in nodes:
        assert bounds(lagrange(nodes,r),lo,hi)[0]>0
    print(f'{str(beta):>5}  k={len(rs)}  cap={cap}  lower={enclosure(*bounds(m,lo,hi))}')
print('Verified the strict interpolation inequalities, including mixed radii.')
