"""Fixed-input benchmark, not a theorem. See the recovery note for interpretation.
Python 3.10+, numpy. Run before the 14-reading sweep. No outcome data read.
"""
from math import sqrt, pi, log, exp, log1p, isqrt
from pathlib import Path
import csv
import numpy as np

HERE = Path(__file__).resolve().parent
CAP = 500000
RADII = {2: (107520, 215040, 591745), 3: (331968, 663936)}


def primes(n):
    mask = np.ones(n+1, dtype=bool)
    mask[:2] = False
    for i in range(2, isqrt(n)+1):
        if mask[i]:
            mask[i*i::i] = False
    return list(map(int, np.flatnonzero(mask)))


def steps():
    pairs = {c*c+3*d*d: (c,d) for c in range(1,224) for d in range(1,130)}
    return [(p,*pairs[p]) for p in primes(50000) if p > 7 and p % 6 == 1]


def forms(depth):
    return [(1,-1), (1,1)] + [(5**j,r) for j in range(1,depth+1)
                            for r in (-3,-1,1,3)]


def intensity_constant(pattern, cutoff):
    # Unit-step product in TYPICAL.md §4. Account for the index-two lattice at 2.
    k = len(pattern)
    result = k*log(3*sqrt(3)/pi)
    result += k*log(4/3)+log(1/2) + k*log(3/2)+log(2/3)
    for p in primes(cutoff)[2:]:
        if p <= 6 * max(m for m,r in pattern):
            nu = len({r*pow(m,-1,p) % p for m,r in pattern if m % p})
        else:  # no slope can collide
            nu = k
        q, power = (p,2) if p%3==1 else (p*p,1)
        result += power * (log1p(-nu/q) - k*log1p(-1/q))
    return exp(result)


def means(pattern, rows, upper, const, order=10):
    # Integrate da db over a>0, 3360 < max(a, |b|) <= upper.
    # Four triangle sectors. r=exp(t), so da db=r^2 dt du.
    t, wt = np.polynomial.legendre.leggauss(order)
    u = (t+1)/2
    span = log(upper/3360)
    r = 3360*np.exp(span*u[:,None])
    w = np.outer(wt,wt) * (span/4) * r*r
    profiles = [(r + 0*u, r*u), (r*u, r + 0*u)]
    a = np.concatenate([x.ravel() for x,y in profiles])
    b = np.concatenate([y.ravel() for x,y in profiles])
    weights = np.tile(w.ravel(),4)
    a,b = np.r_[a,a],np.r_[b,-b]
    out = []
    for i in range(0,len(rows),96):
        batch = rows[i:i+96]
        h,c,d = np.asarray(batch).T[:,:,None]
        prob = np.ones((len(batch),len(a)))
        for m,k in pattern:
            prob /= np.log((m*a-3*k*d)**2+3*(m*b+k*c)**2)
        # At p=h exactly one coordinate of H is zero. Replace the unit factor.
        adjust = [(p-1)/(p-len({k*pow(m,-1,p)%p for m,k in pattern})) for p,_,_ in batch]
        out.extend(const*np.asarray(adjust)*(prob*weights).sum(axis=1))
    return np.array(out)


def main():
    rows = steps()
    assert len(rows)==2555 and rows[610][0]==10009
    prec = {}
    for depth,caps in RADII.items():
        spec = forms(depth)
        c = intensity_constant(spec,CAP)
        print(f'{len(spec)} readings. C = {c:.7f} at cutoff {CAP}')
        for r in caps:
            lam = means(spec,rows,r,c)
            print(f'  R={r:,}   old/fresh')
            for subset in [lam[:610],lam[610:]]:
                print(f'    mean count {subset.sum():.5f}, Poisson coverage {(-np.expm1(-subset)).sum():.5f}')
            prec[f'lambda_{len(spec)}_{r}'] = lam
    with (HERE/'expected.csv').open('w',newline='') as f:
        w = csv.writer(f,lineterminator='\n')
        w.writerow(['h','c','d',*prec])
        for i,row in enumerate(rows):
            w.writerow([*row,*[f'{v[i]:.12g}' for v in prec.values()]])

if __name__ == '__main__':
    main()
