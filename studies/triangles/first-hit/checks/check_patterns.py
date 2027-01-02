"""Elementary checks of the numerical illustration and finite algebra. Python 3."""
import csv
import math
from pathlib import Path
from fractions import Fraction as F
from itertools import combinations, product
if not __debug__: raise RuntimeError('Please run with assertions enabled.')
def isprime(n):
    return n>1 and all(n%i for i in range(2,math.isqrt(n)+1))
def positions(q):
    return [(1,r) for r in (1,-1)]+[(5**i,r) for i in range(1,q+1) for r in (1,-1,3,-3)]
def readings(a,b,c,d,q):
    return [(m*a-3*r*d)**2+3*(m*b+r*c)**2 for m,r in positions(q)]
h,c,d=1051459,1024,31
assert isprime(h) and c*c+3*d*d==h
def ok(v):
    return h not in v and len(set(v))==len(v) and all(p>7 and isprime(p) for p in v)
for a in range(1,4):
    for b in range(-3,4):
        assert not ok(readings(a,b,c,d,0))
pair=readings(4,0,c,d,0)
assert ok(pair)
print('Pair first radius 4 confirmed by trial division for scale',h,pair)
# In the dth expansion of Part IV, show the two first-order operators
# have only the two pure real directions left at level d. Work over Q.
def rank(matrix):
    m=[r[:] for r in matrix]
    i=0
    for col in range(len(m[0])):
        p=next((k for k in range(i,len(m)) if m[k][col]),None)
        if p is None:continue
        m[i],m[p]=m[p],m[i]
        m[i]=[F(z,m[i][col]) for z in m[i]]
        for j in range(i+1,len(m)):
            if m[j][col]:
                m[j]=[x-m[j][col]*y for x,y in zip(m[j],m[i])]
        i+=1
    return i
for d in range(2,41):
    rows=[]
    for a in range(d):
        b=d-1-a
        r=[0]*(2*d+1)
        r[a+1],r[d+1+a]=a+1,a
        rows.append(r)
        r=[0]*(2*d+1)
        r[a],r[d+1+a]=b+1,b
        rows.append(r)
    assert rank(rows)==2*d-1
    for idx in range(1,d):
        assert rank(rows+[[int(x==idx) for x in range(2*d+1)]])==2*d-1
print('Part IV coefficient equations through degree 40 force every homogeneous mixed term to vanish in the zero-error case.')
# Compute local densities in two ways, with direct enumeration of residues.
nchecks=0
for p in range(2,62):
    if not isprime(p):continue
    for j in range(6):
        pos=positions(j)
        s=len({F(r,m) for m,r in pos})
        assert s==len(pos)
        actual=sum(all(x%p for x in readings(a,b,1,0,j)) for a,b in product(range(p),repeat=2))
        if p==2:expected=2
        elif p==3:expected=6
        else:
            roots=len({(r*pow(m,-1,p))%p for m,r in pos if m%p})
            expected=(p-roots)**2 if p%3==1 else p*p-roots
        assert actual==expected
        nchecks+=1
print('Local counts agree for',nchecks,'combinations of prime modulus and depth.')
# Compare finite forecast and outcomes using saved data, no curve fitting.
base=Path(__file__).resolve().parents[1]/'sample'
with (base/'results.csv').open() as f:
    data=[z for z in csv.DictReader(f) if z['k']=='10']
n=sum(int(z['n']) for z in data)
success=sum(int(z['count_at_floor']) for z in data)
print('At the integrated forecasts for the four ten-reading bands:', success,'/',n)
assert (success,n)==(1505,3008)
for x in (.5,1,1.5,2):
    print('Limiting prediction at',x,'times the median:',format(1-2**(-x*x),'.6%'))
