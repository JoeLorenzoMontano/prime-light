"""Exact finite identities behind notes/divisors.md. No estimate for prime tuples."""
from fractions import Fraction as F
from itertools import product
from math import prod, exp

if not __debug__:
    raise RuntimeError("Enable assertions")

# Pairs represent A+B exp(-lambda), using exact rational coefficients.
def scale(v,s):
    return (s*v[0],s*v[1])


def add(v,w):
    return (v[0]+w[0],v[1]+w[1])


def kernel(lam,n):
    out=[(1/lam,-1/lam)]
    for i in range(1,n+1):
        a,b=out[-1]
        out.append((i*a/lam,(i*b-1)/lam))
    for j,(a,b) in enumerate(out):
        assert add(scale(out[j],lam),scale(out[j-1],-j))==(int(j==0),-1)
    return out


# Model five starts of two labels each, including two pairs that share a label.
starts=[{0,1},{1,2},{3,4},{4,5},{6,7}]
units=(10,12,16)
b=[F(2,n) for n in units]
weights=[prod(1-x for x in b[i+1:]) for i in range(len(b))]
total=prod(1-x for x in b)
tests=0
for initial in [(1,1,1,1,1),(1,0,1,0,1)]:
    G=kernel(total*sum(initial),len(starts))
    centered=[[(F(0),F(0)) for _ in units] for _ in starts]
    for residues in product(*(range(n) for n in units)):
        failed=[{j for j,x in enumerate(residues) if x in s} for s in starts]
        hits=[int(ok and not bad) for ok,bad in zip(initial,failed)]
        for i,s in enumerate(starts):
            competitors=[w for w,c in enumerate(starts) if not c&s]
            before=initial[i]
            telescope=0
            for j in range(len(units)):
                omitted=sum(initial[w] and failed[w]<={j} for w in competitors)
                if j in failed[i]:
                    assert omitted==sum(hits[w] for w in competitors)
                term=weights[j]*before*(int(j in failed[i])-b[j])
                centered[i][j]=add(centered[i][j],scale(G[omitted],term))
                telescope+=term
                before*=int(j not in failed[i])
            assert telescope==total*initial[i]-hits[i]
            tests+=1
    assert all(x==(0,0) for row in centered for x in row)
print(f'{tests} marked-start tests with rational arithmetic. Every independent centered average is zero.')
# Euler's constant rounded to 16 decimals, used for the illustration only.
c=(2*exp(-0.5772156649015329))**10
print(f'At T=log(2), c10={c:.8f}, baseline={2**(-c):.8f}, required correction={.5-2**(-c):+.8f}.')
