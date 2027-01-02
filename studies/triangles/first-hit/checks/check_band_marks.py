"""Finite checks of the interval comparison, exponent gap and score identity."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, factorial


def partitions(n, m=1):
    if not n:
        yield ()
    for i in range(m, n+1):
        for rest in partitions(n-i, i):
            yield (i,)+rest


def partition_count(sizes):
    x = factorial(sum(sizes))
    for i in sizes:
        x //= factorial(i)
    for i in set(sizes):
        x //= factorial(sizes.count(i))
    return x


sizes = [r for r in partitions(10) if len(r) > 1]
assert sum(map(partition_count, sizes)) == 115974
assert all(max(r) <= 9 and sum(r) == 10 for r in sizes)
print("Nontrivial partition shapes, labeled partitions", len(sizes), sum(map(partition_count, sizes)))

for epsilon in (F(1, 2), F(1, 10), F(1, 100)):
    for b in range(10):
        w = 1+b+(9-b)*(1-epsilon)
        assert (w < 10) == (b <= 8)
        if w == 10:
            continue
        n = max(4, 2*(int(4*(w-1)/(10-w))+1))
        assert all(w*r + (w-1 if 8*r >= n else 0) < 10*r for r in range(1,n))
    print("Sufficient even length with eight marks", epsilon, n)


def field_check(q, v, m):
    # One field and m distinct forbidden residues, with v other vertex exclusions.
    # The union of forbidden outcomes is disjoint in a single field.
    return sum((-1)**j*comb(m,j)*(1-F(j,q-v)) for j in range(m+1))


for q in (101,127):
    for v in range(11):
        for m in range(11):
            expected = [F(1), F(1,q-v)] + [F(0)]*9
            assert field_check(q,v,m) == expected[m]
print("Single-field exclusions checked")


def integral(p,m):
    # Integral of (1-a)^p a^m.
    return F(factorial(p)*factorial(m), factorial(p+m+1))


def score(values, edges):
    total = F(0)
    for i,value in enumerate(values):
        others = [v for j,v in enumerate(values) if i!=j and tuple(sorted((i,j))) not in edges]
        total += value * integral(others.count(1),others.count(-1))
    return total


count = 0
for n in range(5):
    pairs = list(combinations(range(n),2))
    for bits in product(range(2),repeat=len(pairs)):
        edges = [e for e,b in zip(pairs,bits) if b]
        for values in product((-1,0,1),repeat=n):
            delta = int(1 in values)-int(-1 in values)
            assert abs(delta-score(values,edges)) <= 2*sum(bool(values[i]*values[j]) for i,j in edges)
            count += 1
print("Score identity or overlap bound for all graphs through four rows",count)
