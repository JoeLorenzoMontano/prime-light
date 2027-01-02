"""Small exact checks for the single-reading proof. Run with Python 3.10+."""
from itertools import product
from math import factorial, isqrt
from fractions import Fraction


def primes(n):
    flag = bytearray([1])*(n+1)
    flag[0:2] = b'\x00\x00'
    for p in range(2,isqrt(n)+1):
        if flag[p]:
            flag[p*p::p] = bytes((n-p*p)//p+1)
    return flag


def shell():
    S=500
    cap=5
    flag=primes(4_000_000)
    shifts=[(a,b) for a,b in product(range(-cap,cap+1),repeat=2)
            if a%3 and (a+b)%2==0]
    scales={}
    for c in range(1,2*S+1):
        for d in range(1,isqrt((4*S*S-c*c)//3)+1):
            h=c*c+3*d*d
            if h>S*S and flag[h]:
                assert h not in scales
                scales[h]=(c,d)
    assert len(scales)==sum(flag[h] for h in range(S*S+1,4*S*S+1) if h%6==1)
    empty=[0]*cap
    for c,d in scales.values():
        first=cap+1
        for a,b in shifts:
            n=(a-3*d)**2+3*(b+c)**2
            if flag[n]:
                first=min(first,max(abs(a),abs(b)))
        for r in range(1,first):
            empty[r-1]+=1
    print("Eligible prime scales in (250000, 1000000]:",len(scales))
    print("No prime in the full square at radii 1 through 5:",*empty)


def deletion():
    # Approximate an arbitrary symmetric function by symmetric cell values
    # on positive grid boxes. Cell side is 1/M and total allowed volume
    # is bounded by the unit simplex. Verify (7) for test functions on
    # the maximal boxes which fit inside the simplex.
    from collections import defaultdict
    M=10
    examples=0
    for k,n in ((2,2),(2,3),(2,4),(3,2),(3,3),(4,2)):
        def cells(d,budget):
            if not d:
                yield ()
            for a in range(1,budget-d+2) if d else ():
                for tail in cells(d-1,budget-a):
                    yield (a,*tail)
        for family in range(3):
            table={}
            for cell in cells(n*k,M):
                vals=sorted(sum(cell[j:j+k]) for j in range(0,n*k,k))
                table[cell]=[1,sum(t*t for t in vals),
                             sum((-1)**j*t for j,t in enumerate(vals))][family]
            norm=Fraction(sum(v*v for v in table.values()),M**(n*k)*factorial(n))
            for r in range(1,n+1):
                smaller=defaultdict(int)
                for cell,v in table.items():
                    smaller[cell[:-k*r]]+=v
                actual=Fraction(sum(v*v for v in smaller.values()),
                                M**(k*(n+r))*factorial(n-r))
                upper=norm/((k-1)**r*factorial((k-1)*r))
                assert actual<=upper
                examples+=1
    print("Symmetric block-deletion inequalities checked:",examples)


def euler():
    count=0
    for p in (5,7,11,13,17,19):
        # For multiplicities 1 through 4, verify the local numerator
        # from the independent residue average in the divisor expansion.
        for r in range(1,5):
            weights=[Fraction(i+1,p) for i in range(r)]
            for targets in product(range(4),repeat=r):
                direct=Fraction()
                for u in range(1,p):
                    val=Fraction(1)
                    for i,a in enumerate(targets):
                        if u==a:
                            val*=1-weights[i]
                    direct+=val/(p-1)
                cluster=Fraction(1)
                for a in set(targets)-{0}:
                    val=Fraction(1)
                    for i,b in enumerate(targets):
                        if b==a:
                            val*=1-weights[i]
                    cluster+=(val-1)/(p-1)
                assert direct==cluster
                count+=1
    print("Local Euler identities checked:",count)


if __name__=='__main__':
    shell()
    euler()
    deletion()
