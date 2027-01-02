"""Numerical illustration of the smoothed explicit formula on 2 through 50."""
from math import ceil, log, pi
import numpy as np
from plan import tones

D, M = 50,4
B = log(D)
U = 2*pi*M*D+B**2
K = ceil(4*B)
d = np.arange(2,D+1,dtype=float)
t,_ = tones()
t = t[t<=U]


def signal(t, n):
    # Trapezoidal integration in v=log(x/d). The endpoint weights are halved.
    v = np.linspace(-4.,4.,n+1)
    smooth = np.exp(-(B*v)**2)
    smooth[[0,-1]] *= 0.5
    test = np.sinc(((D//d)*d)[:,None]*v)**(2*M)*smooth*(8/n)
    main = d*(test@np.exp(v))
    j = -2*np.arange(1,K+1)
    trivial = np.sum(d[:,None]**j*(test @ np.exp(np.outer(v,j))),axis=1)
    spectral = np.zeros(len(d))
    for i in range(0,len(t),80):
        rho = .5+1j*t[i:i+80]
        integrals = test @ np.exp(np.outer(v,rho))
        spectral += 2*np.real(np.sum(integrals * np.exp(np.outer(np.log(d),rho)),axis=1))
    return main-trivial-spectral


def truth():
    # Only the reference labels use arithmetic.
    from sympy import primerange
    out=np.zeros(D+1)
    for p in primerange(2,D+1):
        v=p
        while v<=D:
            out[v]=log(p)
            v*=p
    return out[2:]


if __name__ == "__main__":
    assert __debug__
    z = signal(t,8192)
    zz = signal(t,16384)
    y = truth()
    print('max_input',D,'positive_heights',len(t),'height_cap',round(U,4))
    print('grid_difference_below_1e-9',max(abs(z-zz))<1e-9)
    assert max(abs(z-zz)) < 1e-9
    print('max_abs_error',f'{max(abs(zz-y)):.7g}')
    print('n wave reference')
    for i in (7,9,13,15,25,37,49,50):
        print(i,f"{zz[i-2]:.7f}",f"{y[i-2]:.7f}")
