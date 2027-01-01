"""Frozen predictions for the forward (small to large) test. No input data."""
import json
import math
import numpy as np

LO, HI = 20_000_000, 100_000_000
DS = range(3, 101)
CAP = 1_000_000
SCREENS = [3, 13, 31, 97, 997, 9973]


def primes(limit):
    f = np.ones(limit+1, dtype=bool)
    f[:2] = False
    for p in range(2, math.isqrt(limit)+1):
        if f[p]:
            f[p*p::p] = False
    return np.flatnonzero(f)[2:]


def forms(m, k):
    return [(1,0), (1,1)] + [(m,i) for i in range(1,k+1)]


def nu(d, terms, l):
    # Each form has numerator m²t² + 3(m(d−2)+4i)². For l=m the
    # interiors never vanish. Otherwise count distinct forbidden squares.
    sq = {((d-2+4*i*pow(m,-1,l)) % l)**2 % l for m,i in terms if m%l}
    return (0 in sq) + (2*len(sq-{0}) if l%3==1 else 0)


def constants():
    ps = primes(CAP)
    # For a single m the nonzero coefficients m(d-2)+4i are at most
    # 7*98+28 = 714. No collisions between their squares above 719.
    small = ps[ps<=719].tolist()
    large = ps[ps>719].astype(float)
    chi = np.where(large%3==1,1.,-1.)
    tails = {n:(6*math.sqrt(3)/math.pi)**n *
             math.exp(np.sum(np.log1p(-n*(1+chi)/large)
                     -n*np.log1p(-1/large)-n*np.log1p(-chi/large)))
             for n in range(2,9)}
    return small,tails


def factor(d, terms, small, tails):
    n = len(terms)
    c = tails[n]
    for l in small:
        chi = 1 if l%3==1 else -1
        c *= (1-nu(d,terms,l)/l)/((1-1/l)*(1-chi/l))**n
    return c


def forecast():
    small, tails = constants()
    x, w = np.polynomial.legendre.leggauss(128)
    t = (LO+HI+(HI-LO)*x)/2
    rows = []
    for d in DS:
        p = (t*t+3*(d-2)**2)/4
        q = p+6*d
        for m in (7,5):
            weight = w*(HI-LO)/2/(3 if d%2 else 6)/np.log(p)/np.log(q)
            expected = []
            for k in range(m):
                if k:
                    weight /= np.log(m*m*p+6*m*k*(d-2)+12*k*k)
                c = factor(d,forms(m,k),small,tails)
                expected.append(float(c*weight.sum()))
            rows.append((d,m,expected))
    return rows


def summary():
    rows = forecast()
    def total(m, r=None):
        return [round(sum(z[k] for d,b,z in rows if b==m and
                          (r is None or d%13==r)),5) for k in range(m)]
    return {'t_excluded':LO,'t_included':HI,'d_inclusive':[min(DS),max(DS)],
            'predicted7':total(7),'predicted5':total(5),
            'predicted7_by_d_mod13':[total(7,r)[-1] for r in range(13)]}


if __name__=='__main__':
    print(json.dumps(summary(),indent=2))
