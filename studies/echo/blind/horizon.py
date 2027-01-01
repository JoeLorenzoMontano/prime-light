"""Locate the first failure of the 0.001 separation guarantee for the golden design."""
from bounds import (Q,PI,U,PHI,geometry,audit_constants,translation,asin_upper,
                    remainder,lower_test)
from math import floor

LOW, HIGH = Q('14476.35788'), Q('14476.35791')


def certify():
    if not __debug__:
        raise RuntimeError('Use Python without -O')
    audit_constants()
    d = Q('.001')
    lam = Q('.1')
    b,v,r,_,_,_ = geometry(True)
    phase,_ = lower_test(True,lam,d)
    a,c = translation((Q(2),Q(2)),U,d)
    A,C = translation(b,v,d)
    y = (a+2*A)/(2-lam-lam*c-2*C)
    # For any offending pair, the 2 phase of the first root must be tiny.
    assert (2*PI[0]*1597-asin_upper(lam*y))/U[1] > LOW
    assert phase < Q('.001818')
    for i in range(1,1597):
        j = floor(i*PHI[0]+Q(1,2))
        assert j == floor(i*PHI[1]+Q(1,2))
        assert i*PHI[0]>j or i*PHI[1]<j
        assert 2*PI[0]*min(abs(i*t-j) for t in PHI)>Q('.002846')
    # The next phase return has a positive angular residual. The sign
    # lets us bound the top height of each disk using a downward shift.
    m,n=1597,2584
    lo,hi = 2*PI[0]*(m*PHI[0]-n),2*PI[1]*(m*PHI[1]-n)
    assert 0<lo<hi<Q('.00176')
    rho=hi*hi/4
    slopes=[]
    for j in (lam,2):
        L = U[0]+j*(b[0]-1)*v[0]
        R = U[1]+j*(b[1]-1)*v[1]
        slopes.append(L)
        shift = j*(b[1]-1)*hi/L
        lower = j*(b[0]-1)*lo/R
        assert 10<2*PI[0]*m/U[1]-shift-rho
        assert 2*PI[1]*m/U[0]-lower+rho < HIGH
        assert 3*remainder(U[1]*(shift+rho))+j*(1+b[1])*remainder(U[1]*hi/L+v[1]*rho)<L*rho
    upper=hi*(b[1]-1)*U[1]*(2-lam)/(slopes[0]*slopes[1])+2*rho
    assert upper<Q('.000974')<d


if __name__=='__main__':
    certify()
    print(f'First loss of 0.001 filter separation is between {float(LOW)} and {float(HIGH)}.')
