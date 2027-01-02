"""Check the cycle exponents and formal distinctness, not the analytic estimates."""
from fractions import Fraction as F
from itertools import combinations, product

# Slopes multiplied by three. Absorb T0/delta and r_j*T_j into independent
# variables, all invertible outside 2 and 3.
slopes = [3, -3] + [3*m//r for m in (5,25) for r in (-3,-1,1,3)]
assert len(set(slopes + [0])) == 11


def formal_check(chosen):
    """Use four vertices. Longer cycles only duplicate the edge types."""
    special = (0,) + chosen
    s = len(chosen) - 1
    seen = set()
    for a,b in product(range(2), repeat=2):
        for t in [0] + slopes:
            # Each endpoint is included only once per vertex.
            if (t == special[s] and a) or (t == special[s+1] and b):
                continue
            for bits in product(*[(0,) if j==t else (0,1) for j in special[:s]]):
                row = [0]*(2*s+4)
                for i,bit in enumerate(bits+(a,b)):
                    row[2*i+bit] = t-special[i]
                assert tuple(row) not in seen
                seen.add(tuple(row))
    assert max(map(abs, (u for row in seen for u in row))) <= 150
    return len(seen)


for s in (1,2):
    choices = list(combinations(slopes,s+1))
    v = 2**s
    k = s*2**(s-1)
    e = (9-s)*v
    size = 4*(v+k+e)
    for group in choices:
        assert formal_check(group) == size
    limit = F(10-v-k,e)
    assert limit == (F(7,16) if s == 1 else F(1,14))
    A = 2*v+k+e*limit
    loss = A-(s+2)-(9-s)*limit
    assert A < 20 and loss < 10 and 2*v < 10
    assert F(2*v+s*2**s,100) < F(1,2)
    # Sample exponents in the open ranges. Pick a sufficient even length
    # and test all possible positive ranks using exact arithmetic.
    alpha = F(2,5) if s == 1 else F(1,16)
    w = v+k+e*alpha
    n = max(4,2*(1+4*(w-v)//(10-w)))
    assert n%2 == 0 and (10-w)*n > 8*(w-v)
    for r in range(1,n):
        assert w*r+(w-v if n<=8*r else 0) < 10*r
    print('prime readings',s+1,'choices',len(choices),'four-vertex labels',size)
    print('alpha limit',limit,'bad context costs at boundary',A,loss)
    print('sample alpha',alpha,'cycle length',n,'ranks checked',n-1)

# Mixed intervals with two prime positions. The rank weight charges one
# exponent for each additional mark, including its own x-screen.
for b in (1,2,3):
    end=F(7-2*b,16-2*b)
    assert 5+2*b+2*(8-b)*end==12
    assert 2+b+(8-b)*end==F(11,2)
    alpha=end*F(9,10)
    w=3+2*b+2*(8-b)*alpha
    n=max(4,2*(1+4*(w-2)//(10-w)))
    assert n%2==0 and (10-w)*n>8*(w-2)
    for r in range(1,n):
        assert w*r+(w-2 if n<=8*r else 0)<10*r
    print("two primes plus marks",b,"alpha limit",end,"example",alpha,"length",n)
