"""Exact rational checks for the positive margin of the Chen switch."""
from fractions import Fraction as Q


def bounds(x):
    """Bound log(x) by the positive atanh series and a geometric tail."""
    assert x >= 1
    t=(x-1)/(x+1)
    s=2*sum(t**(2*j+1)/(2*j+1) for j in range(10))
    return s,s+2*t**21/(21*(1-t*t))


def main():
    # Product interval after enlarging each side by three mesh factors.
    m=Q(10001,10000)
    assert Q(1,2)/m**3>Q(499,1000) and m**3<Q(1001,1000)
    # log(2-3u) decreases and u*(1-u) increases from 1/8 to 1/3.
    # The left sum with every height rounded upward is an upper bound.
    n=4096
    h=(Q(1,3)-Q(1,8))/n
    units=10**12
    total=0
    for i in range(n):
        u=Q(1,8)+i*h
        value=bounds(2-3*u)[1]/(u*(1-u))
        total+=-((-value*units)//1)
    I=total*h/units
    assert I<Q(364,1000)
    assert Q(1004,1000)*I<Q(37,100)
    theta=Q(499,1000)
    margin=bounds((8*theta-1)*(3*theta-1))[0]/2-Q(185,1000)
    assert margin>Q(13,1000)
    print('Verified I < 0.364, switched factor < 0.37, margin > 0.013.')


if __name__=='__main__':
    main()
