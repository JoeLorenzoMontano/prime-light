"""Exact orbit numerators, finite examples and tests. Standard library only."""
from collections import Counter, defaultdict
from decimal import Decimal as D, getcontext
from itertools import product
from math import isqrt
from fractions import Fraction as F
if not __debug__:
    raise RuntimeError("Enable assertions")
getcontext().prec=60
INFTY=100
def void(schedule,C,O,b):
    # b = inverse probability of a successful unscreened PAIR.
    # The row denominator is b*b. Bit i=0 blocks the corresponding pair.
    T={INFTY:1}
    for i,depth in enumerate(schedule):
        U=defaultdict(int)
        c=(C>>i)&1
        o=(O>>i)&1
        for n,x in T.items():
            U[INFTY]+=x*(b-c)*b
            U[depth]+=x*c*(b-o)
            U[min(depth,n-1 if n!=INFTY else n)]+=x*c*o
        U.pop(0,None)
        T={j:x for j,x in U.items() if x}
    return sum(T.values())

def sched(depths,j,N):
    return [min((q for q in depths if i<=j[q]),default=INFTY) for i in range(N)]
def dp_check():
    # Compare against independent weighted enumeration of all 2^12 outcomes.
    N=6
    schedules=[]
    for j in [(0,2,3),(1,3,3),(-1,1,3)]:
        for mask in range(1,8):
            depths=[q for q in range(3) if (mask>>q)&1]
            row=sched(depths,j,N)
            # Use every window, rather than just the minimum.
            tests=set()
            for q in depths:
                bits=sum(1<<(2*i) for i in range(q+1))
                bits+=sum(2<<(2*i) for i in range(1,q+1))
                tests.update(bits<<(2*i) for i in range(j[q]+1))
            schedules.append((row,tests))
    cases=0
    for C,O,b in [(63,63,3),(63,47,2),(47,59,8)]:
        permitted=sum(((C>>i)&1)<<(2*i) | ((O>>i)&1)<<(2*i+1) for i in range(N))
        weights=[((b-1)**(2*N-x.bit_count()),x&permitted) for x in range(1<<(2*N))]
        for row,tests in schedules:
            direct=sum(w for w,state in weights if all((state&t)!=t for t in tests))
            assert direct==void(row,C,O,b)
            cases+=1
    print("Recursion matched explicit enumeration:",cases,"cases of",1<<(2*N),"assignments")

def check_local():
    # Verify the 25/23 and 49/25 adjustments for full residue boxes.
    cases=0
    for p in (5,7):
        for c,d in product(range(p),repeat=2):
            if not (c*c+3*d*d)%p: continue
            def passed(q,t):
                return sum(all(((5**i*t*a-3*r*d)**2+3*(5**i*t*b+r*c)**2)%p
                    for i in range(q+1) for r in ((-1,1) if i==0 else (-3,-1,1,3)))
                    for a,b in product(range(p),repeat=2))
            if p==5:
                for q in (0,1,2):
                    assert (passed(q,1),passed(q,5),passed(q,35))==(23,25,25)
            else:
                assert (passed(0,1),passed(0,5),passed(0,35))==(25,25,49)
                assert all(passed(q,t)==1 for q in (1,2) for t in (1,5))
            cases+=1
    print("Local density factors verified for",cases,"unit steps")

c,d=26655850,8030323
h=c*c+3*d*d
def last(t):
    j=-1
    while t>0:
        t//=5
        j+=1
    return j

def profile(c,d,radii):
    # Every nonzero log ratio considered involves a depth >=1 on this orbit.
    # So 7 divides both primitive coordinates, their sum is even and 3 does
    # not divide the first one. Compute residual tests on orbits modulo 5,13,19.
    M=last(max(radii))+4
    def table(p):
        res={}
        for a,b in product(range(p),repeat=2):
            C=O=0
            for i in range(M):
                x,y=7*a*5**i,7*b*5**i
                def pair(r):
                    return all(((x-3*s*d)**2+3*(y+s*c)**2)%p for s in (r,-r))
                C+=int(pair(1))<<i
                O+=int(pair(3))<<i
            res[a,b]=C,O
        return res
    A,B,E=table(5),table(13),table(19)
    patterns=Counter()
    cap=radii[1]//7
    for a in range(1,cap+1):
        if a%3==0: continue
        for b in range(-cap+(cap+a)%2,cap+1,2):
            if a%5==0 and b%5==0: continue
            r=7*max(a,abs(b))
            low=last(radii[0]//r)
            mid=last(radii[1]//r)
            high=last(radii[2]//r)
            n=high+3
            C,O=A[a%5,b%5]
            X,Y=B[a%13,b%13]
            U,V=E[a%19,b%19]
            C&=X&U&((1<<n)-1)
            O&=Y&V&((1<<n)-1)
            if low<0 and not (C&((C&O)>>1)&((1<<(mid+1))-1)): continue
            patterns[(low,mid,high),C,O]+=1
    return patterns

def finite(b,patterns):
    sets=[(0,),(1,),(2,),(0,1),(0,2),(1,2),(0,1,2)]
    logratios=Counter()
    A=Counter()
    B=Counter()
    for (j,C,O),mult in patterns.items():
        N=j[2]+3
        z={Q:void(sched(Q,j,N),C,O,b) for Q in sets}
        den=b**(2*N)
        for q,k in [(0,1),(0,2),(1,2)]:
            if j[q]<0:continue
            logratios[q,k]+=D(mult)*(D(z[q,k]*den)/D(z[q,]*z[k,])).ln()
            def freq(t,lastindex):
                f=C&((1<<(lastindex+1))-1)
                for l in range(1,t+1):
                    f&=(C&O)>>l
                return f.bit_count()
            A[q,k]+=mult*freq(k,j[q])
            B[q,k]+=mult*freq(k+1,j[q]-int(q>0))
        if j[0]>=0:
            logratios[0,1,2]+=D(mult)*(D(z[0,1,2]*z[1,])/D(z[0,1]*z[1,2])).ln()
    print("Probability per eligible position = 1/"+str(isqrt(b)))
    for q,k in [(0,1),(0,2),(1,2)]:
        first=D(A[q,k])/D(b**(2*k+1))
        second=D(B[q,k])/D(b**(2*k+3))
        val=logratios[q,k]
        assert val>=0
        print("depths",q,k,"inner/extension counts",A[q,k],B[q,k],
              "log ratio %.12g, two terms %.12g minus %.12g, residual %.4g"%
              (val,first,second,val-first+second))
    print("Three-depth log residual %.8g"%logratios[0,1,2])

if __name__=="__main__":
    dp_check()
    check_local()
    radii=(48,4800,537600)
    assert h==903992601675487 and all(h%p for p in range(2,isqrt(h)+1))
    patterns=profile(c,d,radii)
    print("h =",h,"radii",radii,"small factors excluded through 19")
    for inv in (6,12,24):
        finite(inv**2,patterns)

def test_sign():
    N=8
    m=(1<<N)-1
    states=[(m,m),(m-1,m)]
    for i in range(N):
        for j in range(N):
            states.append((m-2**i,m-2**j))
    checks=0
    positive=negative=0
    for e in (2,3):
        for start in (0,1):
            for end in range(start,N-1-e):
                j=[-1]*(e+1)
                j[0]=start
                j[1]=end
                j[e]=N-1-e
                for C,O in states:
                    def V(*Q):
                        return void(sched(Q,j,N),C,O,5)
                    delta=V(0,1,e)*V(1)-V(0,1)*V(1,e)
                    possible=((C>>start)&1) and all((C&O)>>i &1 for i in range(start+1,end+2+e))
                    assert (delta>0)-(delta<0)==(-1)**(end-start+1)*int(possible)
                    checks+=1
                    positive+=delta>0
                    negative+=delta<0
    print("Sign rule:",checks,"cases,",positive,"positive,",negative,"negative,",checks-positive-negative,"zero")

if __name__=='__main__':
    test_sign()

def depth_sieve_check():
    """Check (k excluded coordinates)^2 counting for all noncolliding examples."""
    checked=0
    for p in (7,13,19,31,37,43,61,73,97):
        roots=[u for u in range(p) if (u*u+3)%p==0]
        assert len(roots)==2
        for depth in range(5):
            forms=[(5**j,s) for j in range(depth+1) for s in ((-1,1) if not j else (-3,-1,1,3))]
            k=4*depth+3
            for a,b in ((1,0),(1,1),(7,-7),(91,28)):
                if any(len({3*m*pow(s,-1,p)*(a+b*u)%p for m,s in forms}|{0})!=k for u in roots): continue
                count=sum((x*x+3*y*y)%p!=0 and all(((m*a-3*s*y)**2+3*(m*b+s*x)**2)%p for m,s in forms)
                          for x in range(p) for y in range(p))
                assert count==(p-k)**2
                checked+=1
    print("Direct counts of noncolliding split residues:",checked,"cases")
def association_check():
    # Directed fixed-point bounds for C_10 C_2 / C_6^2.
    M=1_000_000
    flags=bytearray([1])*(M+1)
    for i in range(2,isqrt(M)+1):
        if flags[i]: flags[i*i::i]=b'\x00'*((M-i*i)//i+1)
    L=U=scale=10**24
    for p in range(7,M+1):
        if not flags[p]: continue
        K,a=(p,2) if p%3==1 else (p*p,1)
        def nu(j):
            if p>150: return 4*j+2
            return len({s*pow(5**i,-1,p)%p for i in range(j+1)
                        for s in ((-1,1) if not i else (-3,-1,1,3))})
        n,d=((K-2)*(K-nu(2)))**a,(K-nu(1))**(2*a)
        L=L*n//d
        U=(U*n+d-1)//d
    error=F(32,6*(M-(M-1)%6-6))+F(64,3*M**3)
    lo,hi=F(L,scale)*(1-error),F(U,scale)
    assert F(22033898,10**6)<lo<=hi<F(22034017,10**6)
    assert F(881355,10**6)<lo/25<=hi/25<F(881361,10**6)
    print("Verified association intervals by directed integer products through",M)
if __name__=='__main__':
    depth_sieve_check()
    association_check()
