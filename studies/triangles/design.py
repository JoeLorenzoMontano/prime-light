"""Exact sphere moment checks and follow-up sweep. Run without -O."""
import csv
import math
import sys
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from run import SHAPES, N, answers, mean, field

POLYS = {
    'balanced': ([24,-96,96,-32,3], [0, .2, .5, 1, 3]),
    'A': ([80,-320,400,-160,17], [0,.2,1,1.7,2]),
    'B': ([150,-600,360,-40,1], [0,.05,.2,1,4]),
}
PAIR = {k:np.sqrt(np.sort(np.roots(POLYS[k][0]))) for k in ['A','B']}
ORDERS = {'equal':4,'balanced':8,'pair':12}


def powers(key):
    # The sign intervals prove that each polynomial has four distinct positive roots.
    poly, edges = POLYS[key]
    signs = [sum(v*Q(str(x))**(4-i) for i,v in enumerate(poly)) for x in edges]
    assert all(x*y<0 for x,y in zip(signs,signs[1:]))
    coef = [Q(a,poly[0]) for a in poly]
    p = [4]
    for k in range(1,6):
        p.append(-sum(coef[i]*p[k-i] for i in range(1,min(k,5))) -
                 (k*coef[k] if k<=4 else 0))
    return [p[1],p[2],p[3],p[4],p[2]**2,p[5],p[2]*p[3]]


def exact():
    if not __debug__:
        raise RuntimeError('Run without -O')
    goal = [4,8,20,56,Q(352,5),168,192]
    assert powers('balanced')[:3] == goal[:3]
    a,b = powers('A'), powers('B')
    assert [(8*x+5*y)/13 for x,y in zip(a,b)] == goal
    # Rational uniform certificate. F(R) decreases to 3.7 since the derivative
    # series divided by -R/4 has positive lower bound 1-u/3+u²/24-u³/360.
    for name, r in [('balanced',Q(2)),('pair',Q(37,10))]:
        u=r*r/4
        assert 1-u/3+u**2/24-u**3/360 > 0
        low = sum((-u)**i/(math.factorial(i)*math.factorial(i+1)) for i in range(10))
        e = bound(r,name)
        assert e*(2*N+2+1000)<low*1000
        print(name,'rigorous F lower bound',float(low),'absolute drift bound',float(e))


def bound(r,shape):
    m = ORDERS[shape]
    return r**m/(math.factorial(m)*2**(m-2))


def measure(limit,name,radius):
    if name!='pair':
        return field(limit,SHAPES[name],radius)
    return (8*field(limit,PAIR['A'],radius)+5*field(limit,PAIR['B'],radius))/13


def follow(limit=N):
    n = np.arange(3,limit+1,2)
    sigma, prime = answers(limit)
    for radius in [2,2.5,3,3.5,3.7,3.8,3.83]:
        f = mean(radius*np.sqrt(n/limit))
        assert np.min(f)>0
        for name in ORDERS:
            raw = measure(limit,name,radius)
            estimate = raw/f
            decision = estimate<n+1+np.sqrt(n)/2
            err = np.abs(estimate-sigma)
            drift = raw/sigma-f
            budget = bound(radius,name)
            # The full-range exact proofs are in exact(). This column is a numeric comparison.
            sufficient = budget < f[-1]*np.sqrt(limit)/(2*(limit+1)+np.sqrt(limit))
            assert np.max(np.abs(drift)) < budget+1e-8
            if sufficient:
                assert np.array_equal(decision,prime)
            yield dict(Rmax=radius,shape=name,false_primes=np.sum(decision&~prime),
                missed_primes=np.sum(prime&~decision),errors_rounding_sigma=np.sum(np.rint(estimate)!=sigma),
                max_sigma_error=err.max(),worst_n=n[np.argmax(err)],rms_drift=np.sqrt(np.mean(drift**2)),
                max_drift=max(abs(drift)),interpolation_bound=budget,sufficient=int(sufficient))


if __name__=='__main__':
    exact()
    if len(sys.argv)>1:
        with Path(sys.argv[1]).open('w',newline='') as f:
            for i,row in enumerate(follow()):
                if i==0:
                    writer = csv.DictWriter(f,row,lineterminator='\n')
                    writer.writeheader()
                writer.writerow(row)
                f.flush()
