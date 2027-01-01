"""Exact finite parts of the singular series, with the same tail for each fixed tuple size."""
from fractions import Fraction
from math import comb, prod
from itertools import combinations, product

# The largest slot difference is 33. All integer shifts are sixty times their slot.
SMALL = (2,3,5,7,11,13,17,19,23,29,31)


def tuples(m,k):
    mandatory = tuple(range(m-1,7*m-1,m))
    optional = [tuple(i for i in range(c,7*m-1,m) if i%7 != 6) for c in range(m-1)]
    assert len(mandatory)==6 and all(len(t)==6 for t in optional)
    for chosen in combinations(optional,k):
        for indices in product(*chosen):
            yield tuple(sorted(60*i for i in mandatory+indices))


def partial(offsets):
    """For primes p>31, the remaining factor is (1-d/p)/(1-1/p)^d, d=len(offsets)."""
    d = len(offsets)
    return prod(Fraction(p-len({j%p for j in offsets}),p)*Fraction(p,p-1)**d for p in SMALL)


def coefficients():
    output = {}
    for m in (4,5):
        for k in range(m):
            choices = list(tuples(m,k))
            assert len(choices)==len(set(choices))==comb(m-1,k)*6**k
            assert all(len(set(t))==6+k and t[-1]-t[0]<=60*33 for t in choices)
            values = [partial(t) for t in choices]
            assert min(values)>0
            output[m,k] = sum(values)
    assert output[4,0] == output[5,0]
    return output


if __name__=='__main__':
    c = coefficients()
    for k in range(4):
        ratio = c[5,k]/c[4,k]
        print(f'k = {k}, ratio of conditional leading constants {ratio} = {float(ratio):.9f}')
