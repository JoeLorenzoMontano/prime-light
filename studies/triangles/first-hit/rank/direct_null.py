"""Compute a conservative rigorous bracket on the fixed-cap comparison tail.
Usage: python direct_null.py /tmp/conditional-counts observed_hits exposure
"""
from fractions import Fraction as F
from subprocess import check_output
import sys

N,c,B=2048,231,1<<62
x,t=map(int,sys.argv[2:])
# 2 atanh(1/3) bounds for log(2), rounded to nearby rational bounds for p.
l=2*sum(F(1,i*3**i) for i in range(1,71,2))
u=l+2*F(1,71*3**71)*F(9,8)
M=10**28
plo=F(M//(1+u)**10,M)
phi=F(M//(1+l)**10+1,M)
qlo,qhi=1-phi,1-plo
rlo,rhi=1-qhi**c,1-qlo**c
alo,ahi=plo/rhi,phi/rlo
blo,bhi=alo*qlo**c,ahi*qhi**c
def node(v,w):
    assert v<w and round(v*B)==round(w*B)
    return round(v*B)
Q=node(qlo,qhi)
A=node(alo,ahi)
C=node(blo,bhi)
R=node(rlo,rhi)
def maximum_failures(h):
    k=h-x
    assert k//plo==k//phi
    return t+(k//plo)-c*(N-h)-h
data=[N,c,Q,A,C]+[maximum_failures(h) for h in range(N+1)]
out=list(map(int,check_output([sys.argv[1]],input=' '.join(map(str,data)).encode()).split()))
assert len(out)==N+1
den=B**N
weight=(B-R)**N
mass=num=0
for h,v in enumerate(out):
    num+=weight*v
    mass+=weight
    if h<N:weight=weight*(N-h)*R//((h+1)*(B-R))
assert mass==den
approx=F(num,B*den)
# q, a, b, rounding each contribute at most 1/(2B) times the relevant
# l1 norms (each <1.5) or length. Solve the causal residual via 1/p.
error=F((c-1)*N*(N+1)//2+N*6,2*B)/plo+F(N,2*B)
print('sum',float(approx),'error_bound',float(error))
print('rigorous interval x 1e9', (10**9*(approx-error))//1, -((-10**9*(approx+error))//1))
