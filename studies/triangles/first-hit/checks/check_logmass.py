"""Exact constants and deterministic inequality on rational partitions."""
from fractions import Fraction as F

def partitions(n, cap):
    if n == 0:
        yield ()
    for i in range(min(n,cap),0,-1):
        for p in partitions(n-i,i):
            yield (i,)+p

for t,w,c in [(F(1,8),F(1,8),F(13,112)),(F(1,8),F(1,6),F(1,10)),
              (F(1,4),F(1,4),F(5,24)),(F(1,4),F(27,100),F(1,5))]:
    D = (t*t/2+(t-c)**2)/(1-c)**2+2*(w-t)/(1-c)-(w*w-t*t)/(2*(1-c)**2)
    assert w<=1-c and 1-10*D>0
    checks = 0
    for p in partitions(30,30):
        y = sum(F(i,30) for i in p if i<=30*t)
        z = [F(i,30)/(1-c) for i in p if 30*t<i<=30*w]
        U = ((y-c)/(1-c))**2+sum(2*x-x*x for x in z)
        assert U >= int(max(p)<=30*w)
        checks += 1
    print("w",w,"D",D,"lower",1-10*D,"partitions checked",checks)
