"""Finite checks for notes/scaled.md. Python 3.10+, SymPy, assertions enabled."""
from fractions import Fraction as F
from itertools import combinations,product
from pathlib import Path
from sympy import isprime

root=Path(__file__).resolve().parents[1]
forms=[(1,-1),(1,1)]+[(m,r) for m in (5,25) for r in (-3,-1,1,3)]

def mul(a,b):
    x,y=a
    u,v=b
    return x*u-3*y*v,x*v+y*u

def norm(z):
    return z[0]**2+3*z[1]**2

def readings(H,A,Z):
    c,d=H
    a,b=mul(A,Z)
    return [(m*a-3*r*d)**2+3*(m*b+r*c)**2 for m,r in forms]

def local():
    tests=0
    for p in (2,3,5,7,11,13,19):
        units={z for z in product(range(p),repeat=2) if norm(z)%p}
        def red(z):
            return tuple(x%p for x in z)
        def inverse(z):
            u=pow(norm(z),-1,p)
            return red((z[0]*u,-z[1]*u))
        inverses={z:inverse(z) for z in units}
        for x in units:
            assert red(mul(x,inverses[x]))==(1,0)
            assert {red(mul(x,inverses[y])) for y in units}==units
            assert {red(mul(y,inverses[x])) for y in units}==units
        for H,A in product(units,repeat=2):
            U=red(mul(H,inverses[A]))
            for Z in ((1,0),(5,-7),(14,0),(0,0)):
                assert all((v-norm(A)*w)%p==0 for v,w in
                           zip(readings(H,A,Z),readings(U,(1,0),Z)))
                tests+=1
    print('Ten-position unit identities',tests)

def rank():
    tests=0
    def dp(a,b,i,j):
        return mul(a[i],b[j])!=mul(a[j],b[i])
    # Two copies at different depths, with two noncollinear starts each.
    for shared in ('H','A'):
        rows=[[(int(i==j),0) for i in range(3)] for j in range(3)]
        for i,q in enumerate((1,2),1):
            for a,b in ((1,2),(2,-1)):
                for m,r in forms[:4*q+2]:
                    row=[(0,0)]*3
                    row[0 if shared=='H' else i]=(0,r)
                    row[i if shared=='H' else 0]=(m*a,m*b)
                    rows.append(row)
        for u,v in combinations(rows,2):
            assert any(dp(u,v,i,j) for i,j in combinations(range(3),2))
            tests+=1
    for i,j in combinations(range(1,7),2):
        for m,r in forms:
            for n,s in forms:
                assert (r*n*j==s*m*i)==(F(m*i,r)==F(n*j,s))
    print('Two-copy nonzero minor tests',tests)

def examples():
    # Look for existing, independently verified ten-prime points on a
    # proper sublattice. These are selected examples, not a sampling test.
    import sys
    sys.path.insert(0,str(root/'rank'))
    from plan import sample
    anchors=[(a,b) for a in range(1,28) for b in range(1,15)
             if isprime(norm((a,b))) and 7<norm((a,b))<800]
    count=0
    for (h,c,d),line in zip(sample(),(root/'rank/follow.txt').read_text().splitlines()[1:]):
        h0,n,x,k,_,*xy=map(int,line.split())
        assert h0==h==norm((c,d)) and isprime(h)
        for z in zip(xy[::2],xy[1::2]):
            for e,f in anchors:
                p=norm((e,f))
                a,b=mul(z,(e,-f))
                if a<=0 or a%p or b%p:continue
                Z=a//p,b//p
                assert mul((e,f),Z)==z
                values=readings((c,d),(e,f),Z)
                assert len(set(values))==10 and h not in values
                assert all(v>7 and isprime(v) for v in values)
                if not count: print('First selected example h, H, A, N(A), Z, AZ',h,(c,d),(e,f),p,Z,z)
                count+=1
                break
    assert count>0
    print('Distinct archived hits with a tested multiplier',count)

if __name__=='__main__':
    if not __debug__:raise SystemExit('Enable assertions')
    rank()
    local()
    examples()
