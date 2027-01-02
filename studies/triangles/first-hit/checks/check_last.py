"""Finite algebra and residue checks for last.md. No asymptotic tests."""
from fractions import Fraction
from itertools import combinations, product

def norm(x):
    return x[0]**2 + 3*x[1]**2

def plus(x,y):
    return x[0]+y[0], x[1]+y[1]

def times(m,x):
    return m*x[0], m*x[1]

sites = [((1,1),101), ((2,0),103), ((4,2),107), ((5,1),109)]
positions = [(1,1),(1,-1)] + list(product((5,25),(1,-1,3,-3)))
H = (2,3)
assert norm(H)==31
B=210
rows=[]
for site, d in sites:
    for m,r in positions:
        E=plus(times(m,site), times(r,(-3*H[1],H[0])))
        rows.append((E,m*d,r))
assert len({Fraction(a,r) for _,a,r in rows})==40
for E,a,r in rows:
    for u in product(range(9), repeat=2):
        assert (norm(plus(E,times(B*a,u)))-norm(E)) % B == 0
print("Small-prime congruences", len(rows)*81)

counts=[0,0,0]
for p in (11,13,17,19,23,29,31,37):
    forbidden=[]
    for E,a,r in rows:
        forbidden.append({u for u in product(range(p), repeat=2)
                          if norm(plus(E,times(B*a,u))) % p == 0})
    for i,j in combinations(range(len(rows)),2):
        E,a,r = rows[i]
        F,b,s = rows[j]
        assert a*s != b*r
        difference = plus(times(b,E), times(-a,F))
        good = p*p - len(forbidden[i] | forbidden[j])
        if norm(difference)%p:
            expected=(p-2)**2 if p%3==1 else p*p-2
            assert good==expected
            counts[0 if p%3==1 else 1]+=1
        else:
            counts[2]+=1
print("Generic split, generic inert, exceptional pairs", *counts)

cases=0
for masks in product(range(16),repeat=3):
    # Each row has two original and two donor bits.
    path=[[(v>>2)&3==3, (v&1)==1 and (v&8)==8, (v&3)==3] for v in masks]
    X=sum(x[-1] for x in path)
    for r in range(4):
        lhs=sum(int(x[j])-int(x[j-1]) for j in (1,2) for x in path if X-x[-1]>=r)
        rhs=X*(X>=r+1)-sum(x[0] for x in path if X-x[-1]>=r)
        assert lhs==rhs
        cases+=1
print("Single-position telescoping identities", cases)

cases=0
for weights in product(range(4),repeat=5):
    if not sum(weights):
        continue
    freq=[Fraction(x,sum(weights)) for x in weights]
    s=Fraction(3,2)
    residual=[sum(j*freq[j] for j in range(i+1,5))-s*sum(freq[i:]) for i in range(6)]
    assert sum(residual[1:])==sum(n*(n-1-s)*freq[n] for n in range(5))
    for i in range(4):
        assert residual[i]-residual[i+1]==(i+1)*freq[i+1]-s*freq[i]
    cases+=1
print("Tail-to-moment and adjacent-difference laws", cases)
