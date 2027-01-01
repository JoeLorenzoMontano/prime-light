"""Direct finite verification of the conditional densities for the 18 positions."""
from math import isqrt
import numpy as np

forms = [(1,-1),(1,1)] + [(m,k) for m in (5,25,125,625) for k in (-3,-1,1,3)]


def counts(p):
    a,b = np.indices((p,p),dtype=np.int64).reshape(2,-1)
    def survivors(c,d):
        ok = np.ones((len(c),len(a)),dtype=bool)
        for m,k in forms:
            norm = (m*a-3*k*d[:,None])**2+3*(m*b+k*c[:,None])**2
            ok &= norm%p!=0
        return ok.sum(axis=1)
    unit = (a*a+3*b*b)%p!=0
    z = int(survivors(np.array([1]),np.array([0]))[0])
    assert z>0
    totals = [0,0,0]
    for i in range(0,int(sum(unit)),128):
        hits = survivors(a[unit][i:i+128],b[unit][i:i+128])
        assert all(hits==z)
        for j in range(3):
            totals[j] += int(sum(hits**j))
    assert totals==[int(sum(unit))*z**j for j in range(3)]
    if p==2:
        assert totals[0]==2
    print(p,totals[0],z,*totals[1:])


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions.')
    for p in range(2,44):
        if all(p%i for i in range(2,isqrt(p)+1)):
            counts(p)
    print('Local identity verified at every prime through 43 for four rounds of fives.')
