"""Exploratory two-reading predictions on the exact grid. No outcomes used."""
import csv
import math
import sys
from functools import lru_cache
from pathlib import Path

from sympy import sqrt_mod
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'sample'))
from intensity import forms, intensity_constant, primes

CAP = 500000
C = intensity_constant(forms(0), CAP)


def candidates(r):
    return [(a,b) for a in range(1,r+1) if a%3 for b in range(-r,r+1) if (a+b)%2==0]


@lru_cache(None)
def divisors(z):
    a,b = z
    n = a*a+3*b*b
    assert n>0 and n<=CAP
    return frozenset(p for p in small if p<=n and n%p==0)


def local_count(pts, p):
    """Count forbidden, nonzero residues in each residue field over p."""
    if p%3==1:
        return [len({sgn*(a+t*b)%p for a,b in pts for sgn in (1,-1)}-{0}) for t in roots[p]]
    return [len({(sgn*a%p,sgn*b%p) for a,b in pts for sgn in (1,-1)}-{(0,0)})]


def weight(z,v=None):
    if v is None:
        pts = (z,)
        bad = divisors(z)
    else:
        pts = (z,v)
        bad = (divisors(z)|divisors(v)|divisors((z[0]+v[0],z[1]+v[1]))|
               divisors((z[0]-v[0],z[1]-v[1])))
    m = 2*len(pts)
    w = base[m]
    for p in sorted(bad):
        q = p if p%3==1 else p*p
        for distinct in local_count(pts,p):
            w *= (q-1-distinct)/(q-1-m)
    return w


def generic(m):
    # Normalize the average over unit steps by m/2 copies of the single-start density.
    terms = []
    for p in moduli:
        q, e = (p,2) if p%3==1 else (p*p,1)
        terms.append(e*(math.log1p(-m/(q-1))-(m//2)*math.log1p(-2/q)))
    return (3*C)**(m//2)*math.exp(math.fsum(terms))


moduli = primes(CAP)[2:]
# The maximum norm of Z +/- Z' for grids of radius <=24 is 4*48^2.
small = [p for p in moduli if p<=4*48**2]
roots = {p:sqrt_mod(-3,p,all_roots=True) for p in small if p%3==1}
base = {m:generic(m) for m in (2,4)}


def direct_test():
    # Exhaust independent unit-step pairs for small p. Compare with field counts.
    for pts in [((1,1),), ((2,0),(1,-1)), ((2,0),(1,1)), ((7,7),(1,-1)), ((5,5),(2,0))]:
        for p in (5,7,11,13,19,31):
            units = [(c,d) for c in range(p) for d in range(p) if (c*c+3*d*d)%p]
            passed = sum(all(((a-3*r*d)**2+3*(b+r*c)**2)%p for a,b in pts for r in (1,-1))
                         for c,d in units)
            q = p if p%3==1 else p*p
            predicted = math.prod(q-1-v for v in local_count(pts,p))
            assert passed==predicted


def main():
    direct_test()
    hs = {}
    for row in Path('bands.txt').read_text().splitlines():
        j,h,c,d = map(int,row.split())
        hs.setdefault(j,[]).append(h)
    with open('predictions.csv') as f:
        tests = [row for row in csv.DictReader(f) if row['model']=='integrated' and row['k']=='2']
    points = sorted(candidates(24),key=lambda z:max(z[0],abs(z[1])))
    sums = {}
    singles = pairs = 0.
    idx = 0
    for rad in range(1,25):
        while idx<len(points) and max(points[idx][0],abs(points[idx][1]))<=rad:
            z = points[idx]
            singles += weight(z)
            pairs += math.fsum(weight(z,v) for v in points[:idx])
            idx += 1
        sums[rad] = (idx,singles,pairs)
    writer = csv.writer(sys.stdout,lineterminator='\n')
    writer.writerow('j multiplier radius candidates discrete23_scales grid_scales grid_starts grid_pairs'.split())
    for row in tests:
        j,r = int(row['j']),int(row['radius'])
        n,a,b = sums[r]
        logs = [1/math.log(3*h)**2 for h in hs[j]]
        def hits(x):
            return sum(-math.expm1(-x*v) for v in logs)
        writer.writerow([j,row['multiplier'],r,n,*[f'{x:.6f}' for x in
                         (hits(3*C*n),hits(a),a*sum(logs),b*sum(t*t for t in logs))]])


if __name__ == '__main__':
    main()
