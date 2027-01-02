"""Exact arithmetic for the explicitly truncated last interval. No search data."""
from fractions import Fraction as Q
from math import factorial


def bound(j, s, width):
    # log(1/(1-2w)) <= 2w/(1-2w).
    q=10*j+1
    return (q-1)*4**q*factorial(q)*s**j*2*width/(1-2*width)


def main():
    assert __debug__
    B=2**11*factorial(11)
    print('small mean parameter numerator denominator',1,4*B)
    print('s=2 truncated moment error upper bounds in units of 1e-6, rounded up')
    for e in (20,42):
        width=Q(1,10**e)
        for j in (1,2):
            x=bound(j,2,width)
            print('width 10^-',e,'moment',j,'<=',-((-10**6*x)//1))
    u=bound(1,2,Q(1,10**20))
    v=bound(2,2,Q(1,10**42))
    assert u<Q(68,10**6) and v<Q(1,10**6)
    assert Q(5001,10000)-u>Q(1,2)
    assert Q(49,100)+u<Q(1,2)
    m=Q(18,10)-u
    f=Q(43,10)
    # Sharp lower bound with j=3.
    assert (6*m-f)/12>Q(1,2)
    print('coverage, signed crossing and two-moment thresholds passed')


if __name__=='__main__':
    main()
