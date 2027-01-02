"""Finite algebra checks for early.md. No large-shell estimates."""
from fractions import Fraction as F
from itertools import product
from math import comb

# Choosing a marked row, then expanding the exclusion of all other
# survivors by inclusion-exclusion with weights u.
nchecks = 0
for n in range(1, 8):
    for labels in product(range(3), repeat=n):
        for u in (F(1, 13), F(2, 3)):
            mass = sum(labels) * u
            exact = mass * (1-u)**(n-1)
            partial = F(0)
            for j in range(n):
                next_term = mass * (-u)**j * comb(n-1, j)
                assert abs(exact-partial) <= abs(next_term)
                partial += next_term
                nchecks += 1
            assert partial == exact
print("Weighted inclusion-exclusion bounds", nchecks)

# Exactly one first hit per nonempty ordered set of ideal tests.
# There are two tests for each split rational prime.
probs = [F(1, p-1) for p in (7,13,19,31) for _ in range(2)]
nohit = F(1)
first = F(0)
for p in probs:
    first += nohit*p
    nohit *= 1-p
direct = F(0)
for hits in product((0, 1), repeat=len(probs)):
    w = F(1)
    seen = False
    first_hits = 0
    for bit,p in zip(hits,probs):
        w *= p if bit else 1-p
        if bit and not seen:
            first_hits += 1
            seen = True
    assert first_hits == int(any(hits))
    direct += w*first_hits
assert first == direct == 1-nohit
print("First-ideal union probability", direct)

# For a single split field coordinate, x != 0 and y avoids
# the step root in the larger sieve primes. At the smaller primes
# exclude zero for x, y, and another k distinct nonzero roots of xy.
nchecks = 0
for p in (13, 19, 31, 37, 43):
    for k in (2, 6, 10):
        roots = set(range(1,k+1))
        low = high = 0
        for x,y in product(range(p), repeat=2):
            high += x!=0 and x*y%p!=1
            low += x!=0 and y!=0 and x*y%p not in roots
        assert high==(p-1)**2
        assert low==(p-1)*(p-k-1)
        nchecks += 1
print("Pairs of split-field sieve fractions", nchecks)
