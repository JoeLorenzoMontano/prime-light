"""Check formal translated overlaps for every choice of two context readings
and two endpoint readings. Suppress the redundant coordinates in the offsets.
"""
from collections import Counter
from itertools import combinations, product

# Three times each slope. The four selected readings can have either sign.
slopes = [3, -3] + [3*m//r for m in (5,25) for r in (-3,-1,1,3)]
assert len(set(slopes + [0])) == 11


def group(t, context):
    # Use the six independent context variables. The remaining two
    # coefficients are determined by t and are constant within a group.
    bits = [(0,) if k == t else (0,1) for k in context]
    points = set()
    for beta in product(*bits):
        a = [0]*6
        for i,(k,j) in enumerate(zip(context,beta)):
            a[2*i+j] = t-k
        points.add(tuple(a))
    return points


def matches(a,b):
    count = Counter(tuple(x-y for x,y in zip(u,v)) for u in a for v in b)
    return max(count.values())


sizes = Counter()
for pair in combinations(slopes,2):
    context = (0,) + pair
    groups = {j:group(j,context) for j in [0]+slopes}
    assert all(len(a)==(4 if j in context else 8) for j,a in groups.items())
    assert sum(map(len,groups.values()))==76
    for c,d in combinations([j for j in slopes if j not in context],2):
        # The maximum number of translated matches is the largest
        # multiplicity of a difference of the two formal offset vectors.
        m=matches(groups[c],groups[d])
        assert m<=2
        sizes[m]+=1
        assert sum(len(groups[j]) for j in (*context,c,d))==28
        # With X,Y rescaled as in the joint estimate, the external
        # coefficient pairs are (j-c,d-j) up to a fixed common factor.
        rays=[(j-c,d-j) for j in (*context,c,d)] + [(1,-1)]
        assert all(a*f!=b*e for (a,b),(e,f) in combinations(rays,2))

assert sum(sizes.values())==1260
print('assignments',sum(sizes.values()))
print('maximum matches and frequencies',sorted(sizes.items()))
print('new tests at rank zero, one external, one internal',28,28-8,16-max(sizes))
print('unmatched powers of L at ranks zero and one',28-20,16-max(sizes)-10)
# Size exponents for one fully passing entry as powers of R, d_y and d_x.
probability = (4,28,48)
operator = (-2,-20,-48)
integral = (-4,-28,-48)
def add(a,b):
    return tuple(x+y for x,y in zip(a,b))
assert add(probability,operator)==(2,8,0)
assert add(probability,integral)==(0,0,0)
print('operator and integral exponents',add(probability,operator),add(probability,integral))
