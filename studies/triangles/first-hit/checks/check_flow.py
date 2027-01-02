"""Exact finite checks for marginal propagation and isolation weights."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from math import comb, isqrt

S = 40
R = 3
K = 2
BOUND = 18 * S * S
spf = list(range(BOUND + 1))
for p in range(2, isqrt(BOUND) + 1):
    if spf[p] == p:
        for u in range(p*p, BOUND+1, p):
            if spf[u] == u:
                spf[u] = p

steps = [(c,d) for c in range(1,2*S+1) for d in range(1,2*S+1)
         if S*S < (h := c*c+3*d*d) <= 4*S*S and spf[h]==h]
assert len(steps) == len({c*c+3*d*d for c,d in steps})
J = len(steps)


def rows(c,d):
    for a in range(1,R+1):
        for b in range(-R,R+1):
            ns = tuple((a-3*r*d)**2+3*(b+r*c)**2 for r in (-1,1))
            if len(set(ns))==K and min(ns)>7 and c*c+3*d*d not in ns:
                yield ns


def check(mesh):
    # mesh has integer numerators, common denominator 60
    state = [list(rows(c,d)) for c,d in steps]
    stages = []
    for u in mesh:
        status = []
        for candidates in state:
            status.append([[spf[v]**60 > v**u for v in ns] for ns in candidates])
        stages.append(status)
    ns = [[sum(map(all, flags)) for flags in stage] for stage in stages]
    assert mesh[-1]==30
    for a, candidates in enumerate(state):
        assert ns[-1][a] == sum(all(spf[v]==v for v in row) for row in candidates)
    law = {n:F(ct,J) for n,ct in Counter(ns[0]).items()}

    def G(i):
        return sum((1-F(mesh[i],30))**n for n in ns[i])/J

    error = F(0)
    residual = F(0)
    tay = F(0)
    for i,(old,new) in enumerate(zip(stages,stages[1:])):
        B = [sum(f.count(False) for e,f in zip(before,after) if all(e))
             for before,after in zip(old,new)]
        buckets = Counter(ns[i])
        flags = Counter()
        for n,b in zip(ns[i],B):
            flags[n] += b
        nex = defaultdict(F)
        for n,v in law.items():
            drop = min(F(1),F(flags[n],buckets[n])) if n and buckets[n] else F(0)
            nex[n] += v*(1-drop)
            if drop:
                nex[n-1] += v*drop
        law = nex
        pairs = F(sum(comb(b,2) for b in B),J)
        error += 2*pairs

        true = Counter(ns[i+1])
        TV = sum(abs(law.get(n,0)-F(true[n],J)) for n in set(law)|set(true))/2
        assert TV <= error

        alpha = F(mesh[i+1],30)
        change = alpha-F(mesh[i],30)
        z = 1-alpha
        isolated = sum(alpha*n*z**(n-1) for n in ns[i] if n)/J
        joint = sum(alpha*b*z**(n-1)/K for n,b in zip(ns[i],B) if n)/J
        assert 0 <= joint <= isolated <= 1
        residual += K*joint - (change/alpha)*isolated
        tay += change**2 * F(sum(comb(n,2) for n in ns[i]),J)
        assert abs(G(i+1)-G(0)-residual) <= 3*error/2+tay
    print(f"intervals={len(mesh)-1}, count TV={float(TV):.6f}, "
          f"bound={float(error):.6f}, scalar remainder={float(abs(G(-1)-G(0)-residual)):.6f}, "
          f"bound={float(3*error/2+tay):.6f}")

print(f"prime scales={J}, depth=0, radius={R}")
for spacing in (5,2,1):
    check(list(range(20,31,spacing)))
