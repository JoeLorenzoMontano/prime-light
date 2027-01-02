"""Exact finite checks for notes/gap.md. Run with Python >= 3.10, assertions on."""
from collections import Counter
from itertools import product
from math import gcd, isqrt


def prime(n):
    return n >= 2 and all(n % p for p in range(2, isqrt(n) + 1))


def norm(x, y):
    return x*x+3*y*y


def mul(x,y,u,v):
    return x*u-3*y*v, x*v+y*u


def change():
    counts = [0, 0]
    for raw in product(range(-5,6), repeat=4):
        x, y, u, v = raw
        gap = norm(u,v)-norm(x,y)
        if gap <= 0:
            continue
        alpha = mul(x,y,u,v)
        rotated = abs(x-u) < abs(y-v)
        if rotated:
            x,y,u,v = -3*y,x,-3*v,u
            gap *= 3
            alpha = (-3*alpha[0],-3*alpha[1])
        a,b,c,d = u-x,u+x,v-y,v+y
        assert a and abs(a) >= abs(c) and a*b+3*c*d == gap
        g = gcd(a,3*c)
        A,C,J = a//g,3*c//g,gap//g
        assert gcd(A,C)==1 and (J-C*d) % A == 0
        assert (J-C*d)//A == b and 3*c == g*C
        assert mul(x,y,u,v) == alpha
        counts[int(rotated)] += 1
    print("Coordinate records (direct, rotated)", *counts)


def local():
    fibers = overlaps = points = 0
    for p in (7,13,19,31,37,43,61):
        root = next(r for r in range(1,p) if (r*r+3)%p==0)
        inv2 = pow(2,-1,p)
        for a in range(1,p) if p<=19 else (1,2,p//2,p-1):
            for k in range(1,p) if p<=19 else (1,3,p//2,p-1):
                inva = pow(a,-1,p)
                levels = [Counter(),Counter()]
                joint = Counter()
                for c,d in product(range(p), repeat=2):
                    b = (k-3*c*d)*inva % p
                    assert (a*b+3*c*d-k)%p==0
                    z = []
                    for i,s in enumerate((root,-root)):
                        w = (a+s*c)%p
                        value = (((b+s*d)**2-w*w)*inv2**2)%p
                        assert value == (((k+s*w*d)*inva)**2-w*w)*inv2**2 % p
                        if w:
                            levels[i][value] += 1
                            z.append(value)
                    if len(z)==2:
                        joint[tuple(z)] += 1
                    points += 1
                for cnt in levels:
                    assert cnt[0] == 2*(p-1)
                    for t in range(1,p):
                        assert cnt[t] == p-1-sum(x*x%p==t for x in range(p))
                    fibers += p
                assert max(joint.values())<=16
                overlaps += p*p
    print("Local residue points, levels and opposing level pairs",points,fibers,overlaps)


def energy():
    count = entries = 0
    for m in range(2,101):
        units = [u for u in range(m) if gcd(u,m)==1]
        tau = sum(m%d==0 for d in range(1,m+1))
        inv = {u:pow(u,-1,m) for u in units}
        pairs = Counter(((x+y)%m,(inv[x]+inv[y])%m) for x,y in product(units,repeat=2))
        assert sum(n*n for n in pairs.values()) <= 2*m*m*tau*tau
        for s in range(m):
            b0 = gcd(s,m)
            valid = sum(((x-z)*(s-x-z))%(m//b0)==0 for x,z in product(range(m),repeat=2))
            assert valid <= 2*m*b0*tau
        # The stabilizer size for the action (h,l) -> (uh,l/u).
        for h,l in product(range(m),repeat=2):
            g = gcd(h,l,m)
            if g==1:
                assert sum((u-1)*h%m==0 and (u-1)*l%m==0 for u in units)==1
                entries += 1
        count += 1
    print("Energy moduli and primitive frequency pairs",count,entries)


if __name__=='__main__':
    change()
    local()
    energy()
