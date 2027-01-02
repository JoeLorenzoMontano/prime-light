"""Finite tests of the field, mark-truncation and rank identities, not the analytic limits."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb


def local():
    cases = 0
    for p in (5,7,11,13,19):
        for depth in (0,1,2):
            forms = [(1,-1),(1,1)]+[(5**i,r) for i in range(1,depth+1) for r in (-3,-1,1,3)]
            units = [(c,d) for c,d in product(range(p),repeat=2) if (c*c+3*d*d)%p]
            def good(a,b,c,d):
                return all(((m*a-3*r*d)**2+3*(m*b+r*c)**2)%p for m,r in forms)
            base = sum(good(a,b,1,0) for a,b in product(range(p),repeat=2))
            for c,d in units:
                assert sum(good(a,b,c,d) for a,b in product(range(p),repeat=2)) == base
            # The exact average for j-tuples, including all repeats, follows
            # by tensor powers. Check the pair case by reversing the summation.
            masks = [sum(1<<i for i,(c,d) in enumerate(units) if good(a,b,c,d))
                     for a,b in product(range(p),repeat=2)]
            assert sum((m&n).bit_count() for m in masks for n in masks) == len(units)*base**2
            cases += len(masks)**2
    print('Full ordered residue pairs at five primes and three depths',cases)


def truncation():
    # For an arbitrary function bounded by 1, compute the exact worst
    # truncated error by summing absolute coefficients of the function.
    count = 0
    for n in range(1,41):
        for b in range(1,n+1):
            loss = 1+sum(comb(n,j)*abs(sum((-1)**(i-j)*comb(n-j,i-j)
                        for i in range(j,b))) for j in range(b))
            assert loss<=3**b*comb(n,b)
            count += 1
    print('Subset expansion bounds',count)


def ranks():
    # m is allowed to be nonintegral. Include a mass at infinity.
    laws = 0
    for m in (F(3,2),F(2),F(17,3)):
        for atoms in combinations(range(1,10),4):
            probs = {a:F(i,10) for i,a in enumerate(atoms,1)}
            # Rank 9 represents infinity on the tested horizon.
            err, prev = [], []
            for n in range(9):
                q = sum((v for a,v in probs.items() if a>n),F(0))
                d = sum((v*((a<=n)-F(min(a,n),1)/m) for a,v in probs.items()),F(0))
                assert q-(1-1/m)**n == -d-sum(err)/m
                err.append(q-(1-1/m)**n)
                prev.append(d)
                assert max(map(abs,err)) <= (1+1/m)**n*max(map(abs,prev))
                assert max(map(abs,prev)) <= (1+n/m)*max(map(abs,err))
            laws += 1
    print('Rank laws checked through eight horizons',laws)


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    local()
    truncation()
    ranks()
