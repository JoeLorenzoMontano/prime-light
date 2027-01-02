"""Exact local tests in notes/shifted.md. No asymptotic inference."""
from fractions import Fraction as F
from itertools import product,combinations
from math import comb
from sympy import Matrix
from check_exceptions import positions

if not __debug__:
    raise RuntimeError("Enable assertions.")
forms=positions(2)

def matrix(s,mode):
    # Inputs in the basis 1,delta. Outputs in the basis 1,(1+delta)/2.
    count=1 if mode=="one step" else s
    matrices=[]
    for i in range(count):
        a=Matrix.zeros(2,2*s+2)
        a[:,2*i:2*i+2]=Matrix([[1,-1],[0,2]])
        matrices.append(a)
    for j in range(s):
        z,h=(1+j,0) if count==1 else (s,j)
        for m,r in forms:
            a=Matrix.zeros(2,2*s+2)
            a[:,2*z:2*z+2]=Matrix([[m,-m],[0,2*m]])
            a[:,2*h:2*h+2]=Matrix([[-r,-3*r],[2*r,0]])
            matrices.append(a)
    for x,y in combinations(matrices,2):
        assert x.col_join(y).rank()==4
    print(mode,s,len(matrices),"forms,",comb(len(matrices),2),"pairs of rank four")

for mode in ("one step","one translation"):
    for s in (1,2):
        matrix(s,mode)

for p in (2,3,5,7,13,19):
    pts=list(product(range(p),repeat=2))
    units=[(c,d) for c,d in pts if (c*c+3*d*d)%p]
    def survives(a,b,c,d):
        return all(((m*a-3*r*d)**2+3*(m*b+r*c)**2)%p for m,r in forms)
    v=F(sum(survives(*z,1,0) for z in pts),p*p)
    assert v>0
    assert all(sum(survives(*z,*h) for z in pts)==p*p*v for h in units)
    b={z:F(sum(survives(*z,*h) for h in units),len(units)) for z in pts}
    # Average two independent offsets by their difference.
    expected=sum(b[x,y]*b[(x+a)%p,(y+c)%p] for x,y in pts for a,c in pts)/p**4
    assert expected==v*v
    print("p",p,"one-copy fraction",v,"averaged two-copy fraction",expected)
