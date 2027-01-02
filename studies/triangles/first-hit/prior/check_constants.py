"""Outward bounds by exact rational arithmetic for Section 4 of BOUNDED_FACTORS.md."""
from fractions import Fraction as F
from math import factorial,comb,prod
from itertools import combinations
def exp_hi(x,n=128):
    # Positive Taylor series with tail dominated by a geometric series.
    assert 0<=x<n+2
    return sum(x**i/factorial(i) for i in range(n+1)) + (x**(n+1)/factorial(n+1))/(1-x/(n+2))
def log_hi(x):
    # Normalize to [1,2] before taking a positive artanh series with bounded tail.
    x=F(x)
    assert x>=1
    def small(v):
        z=(v-1)/(v+1)
        assert 0<=z<=F(1,3)
        return 2*(sum(z**(2*i+1)/(2*i+1) for i in range(20))+z**41/41/(1-z**2))
    a=0
    while x>2:x/=2;a+=1
    return small(x)+a*small(F(2))
def up(x,scale=10**14):
    return F(-(-x.numerator*scale//x.denominator),scale)
def check(j,B,r,d,m,lo,gu,du):
    n=24
    assert B>10*j*log_hi(2)
    assert d+F(4*r+4,360)<F(995,1000)
    rem=F(B*B,(2*r+1)*(2*r+2))
    assert 0<rem<1
    g=up(exp_hi(F(20*B,19))*F(B**(2*r),factorial(2*r))/(1-rem))
    u=log_hi(360*d)-1+1/(360*d)
    b=1-F(2*m,n)/d
    assert b>0
    loss=up(10*j*u**m/(prod(range(n-m+1,n+1))*b))
    assert g<gu and loss<du
    a=up(exp_hi(g,n=12))
    lower=1-a*(g+loss)
    assert lower>=lo and a<F('1.00001')
    print('order',j,'g upper',float(g),'D upper',float(loss),'moment ratio bounds',float(lower),float(a))
    # Check subset inequality and deterministic weight reduction on rational inputs.
    for k in range(1,8):
        data=[F(i,k*240) for i in range(1,25)]
        assert sum(data)<2
        # Sum of linear terms over all m-subsets, with each element appearing equally often.
        assert comb(n,m)-comb(n-1,m-1)*sum(data)/d>=comb(n,m)*b
    for seq in combinations([F(i,10) for i in range(12)],4):
        assert max(0,1-sum(seq))<=prod(max(0,1-x) for x in seq)
if __name__=='__main__':
    if not __debug__: raise RuntimeError('assertions required')
    check(1,7,16,F('0.80'),9,F('0.99963'),F('0.0000070'),F('0.000354'))
    check(2,14,29,F('0.65'),7,F('0.9959'),F('0.0000034'),F('0.003922'))
    a=F('0.99963')
    lower=a*a/(F('1.00001')+a/10000)
    assert lower>F('0.999')
    print('coverage lower bound',float(lower),'at mu=10000')
