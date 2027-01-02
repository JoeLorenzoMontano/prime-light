"""Verify two leave-two-out identities and optionally replay columns/replay.sh's trace."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from math import comb, exp, fsum
from sys import argv

NEG = (0,2,3,6,7)
POS = (1,4,5,8,9)


def weights(a,b,c):
    m = min(b,c)
    q = [F(0)]*(m+1)
    if b+c>a:
        return F(0),q
    denom = comb(a,c)
    tail = denom
    first = comb(a-b,c)
    p0 = F(first,denom)
    for j in range(m+1):
        mass = comb(b,j)*comb(a-b,c-j)
        tail -= mass
        if j<m:
            q[j] = p0*F(tail,mass*(b-j)*(c-j))
            assert 0<q[j] and a*(j+1)*q[j]<=1
            assert j==0 or q[j]<=q[j-1]
    assert tail==0
    return p0,q


def J(k,t):
    # Positive series for the integral, expanding exp(t*(1-v)).
    if k<0:
        return 0.
    y = out = 1/(k+1)
    for j in range(k+2,k+500):
        y *= t/j
        out += y
        if y<=out*1e-18:
            return exp(-t)*out
    raise ValueError("outside the tested range")


def check(a,b,c,x,p0,q):
    up = (b-x)*(c-x)
    down = x*(a-b-c+x)
    positive = up*q[x]
    negative = down*q[x-1] if x else F(0)
    assert positive-negative==(x==0)-p0
    for cap in (1,3,5):
        partial = positive*(x<cap)-negative*(x<=cap)
        rest = (x==0)-p0-partial
        assert rest == positive*(x==cap)-p0*(x>cap)
    lam = b*c/a if a else 0.
    u,v = J(x,lam),J(x-1,lam)
    d = (up*u-down*v)/a if a else 0.
    corr = x*(b+c-x)*(v-u)/a if a else 0.
    assert abs(d-corr-((x==0)-exp(-lam)))<1e-12
    assert -1e-12<=corr<=(b+c)/(2*max(1,a))+1e-12
    return positive,negative,d,corr,exp(-lam)


def synthetic():
    count = 0
    for a in range(21):
        for b in range(a+1):
            for c in range(a+1):
                p0,q = weights(a,b,c)
                for x in range(max(0,b+c-a),min(b,c)+1):
                    check(a,b,c,x,p0,q)
                    count += 1
    print('exact and integral tests through A=20',count)


def replay(path):
    data=defaultdict(Counter)
    done=set()
    with open(path) as source:
        for line in source:
            h,_,*rest=line.split()
            assert h not in done
            if not rest:
                done.add(h)
                continue
            ps=rest[1:]
            assert len(ps)==10
            data[h][all(ps[i]=='0' for i in NEG),all(ps[i]=='0' for i in POS)] += 1
    totals = []
    levels=defaultdict(lambda: [0,F(0),F(0)])
    for h in sorted(done):
        C=data[h]
        a=sum(C.values())
        x=C[True,True]
        b=x+C[True,False]
        c=x+C[False,True]
        p0,q=weights(a,b,c)
        pos,neg,d,corr,e=check(a,b,c,x,p0,q)
        totals.append((a,b,c,x,int(x>0),float(1-p0),1-e,d,corr))
        levels[x][0]+=1
        levels[x][1]+=pos
        if x:
            levels[x-1][2]+=neg
    assert done==set(data)
    sums=list(map(fsum,zip(*totals)))
    print("steps rows left right hits covered",len(done),*map(int,sums[:5]))
    print("expected_covered hypergeom poisson signed_integral correction",
          *(f'{x:.9f}' for x in sums[5:]))
    print("other_hits boxes_with_this_many_hits split_weight aligned_weight difference")
    residual=F(0)
    for i,(n,birth,death) in sorted(levels.items()):
        residual+=birth-death
        print(i,n,*(f'{float(z):.9f}' for z in (birth,death,birth-death)))
    assert abs(float(residual)-(sums[5]-sums[4]))<1e-10
    print('total_empty_minus_hypergeom',f'{float(residual):.9f}')


if __name__=='__main__':
    assert __debug__
    synthetic()
    if len(argv)>1:
        replay(argv[1])
