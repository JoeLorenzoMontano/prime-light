"""Local congruences, sharp mixed eigenvalue and corner losses."""
from fractions import Fraction as F
from itertools import product
from sympy import Matrix, Rational as Q
u=[(x,y) for x in range(9) if x%3 for y in range(9)]
def gate(k,A,B):
    a,b=A
    c,d=B
    s=b*pow(a,-1,9)%9
    t=d*pow(c,-1,9)%9
    if k==1:return (a+c)%3==0 and (s-t)%3!=0
    return (4*a-c)%9==0 and s!=t and (s-t)%3==0

def direct(k,A,B):
    a,b=A
    c,d=B
    e=3 if k==5 else 1
    return ((a-c)%e==0 and (a-c)%(3*e)!=0 and (b-d)%e==0 and
            (a*k+c)%(3*e)==0 and (b*k+d)%e==0 and (b*k+d)%(3*e)!=0)

kernels=[]
for k in (1,5):
    assert all(gate(k,A,B)==direct(k,A,B) for A,B in product(u,repeat=2))
    M=Matrix([[int(gate(k,A,B)) for B in u] for A in u])
    deg=sum(M.row(0))
    assert all(sum(M.row(i))==sum(M.col(i))==deg for i in range(len(u)))
    kernels.append(M/deg)
    print(k,'unit classes',len(u),'degree',deg)
W=(3*kernels[0]+2*kernels[1])/5
ev=((W+W.T)/2).eigenvals()
print('symmetric eigenvalues',sorted(ev.items()))
assert min(ev)==-Q(1,5) and ev[1]==1
slopes=[F(0),F(1),F(-1)]+[F(m,r) for m in (5,25) for r in (-3,-1,1,3)]
assert len(set(slopes))==11
assert max(abs((a-b).numerator) for a,b in product(slopes,repeat=2))<=100
edge=1+8*F(1,3)
assert 1+2*edge<10 and 4+4*edge<20
print('loss exponents',1+2*edge,4+4*edge)
print('lower limit of weighted average at least', (6-2/F(49,100))/5)
