"""Rational checks of the two- and three-position comparison thresholds."""
from fractions import Fraction as Q
from math import comb


def gap(u):
    return 2-30*u+180*u*u-720*u**3


def exp_bounds(q):
    assert 0<q<1
    t = total = Q(1)
    for i in range(1,30):
        t *= q/i
        total += t
    return total, total + t*q/30/(1-q/31)


def beta(lo,hi):
    left = 1/(1+exp_bounds(hi/(1-hi))[1])
    right = 1/(1+exp_bounds(lo/(1-lo))[0])
    a = (left*10**12)//1
    assert Q(a+1,10**12)>right>left>=Q(a,10**12)
    return f'({a}/10^12, {a+1}/10^12)'


def mixed(u,p,bad,good,order):
    # Conditional rows are iid with uniform placement of d marks.
    # Each partition of the probe budget gives an all-marked probability.
    for law in (bad,good):
        assert sum(law)==1 and min(law)>=0
    assert bad[0]==0 and good[0]>0 and 0<p<1
    def prob(law,k):
        return sum(Q(w)*comb(d,k) for d,w in enumerate(law))/comb(10,k)
    for ks in [(1,),(2,),(1,1),(3,),(2,1),(1,1,1)]:
        if sum(ks)>order:
            continue
        a,b = p,1-p
        for k in ks:
            a *= prob(bad,k)
            b *= prob(good,k)
        assert a+b==u**sum(ks)


def law(u,k):
    h = [Q(0)]*(k+2)
    h[k+1] = (720*u**3-(k-2)*90*u**2)/(k*(k+1))
    h[k] = ((k-1)*90*u**2-720*u**3)/(k*(k-1))
    h[1] = 10*u-k*h[k]-(k+1)*h[k+1]
    h[0] = 1-sum(h)
    return h


def check(u,k):
    h = law(u,k)
    mu = 10*u
    assert min(h)>=0 and h[0]>0
    P = (k-1)*h[1]/(k-mu)
    B = (k*h[1]+h[k])/(k+1-mu)
    assert (P<=B)==(u<=Q(k-1,9 if k==2 else 12))
    p = min(P,B)
    if P<=B:
        bad = [Q(0)]*len(h)
        bad[1],bad[k] = h[1],p-h[1]
        good = [x-y for x,y in zip(h,bad)]
    else:
        good = [Q(0)]*len(h)
        good[0],good[k+1] = h[0],1-p-h[0]
        bad = [x-y for x,y in zip(h,good)]
    assert (p<=Q(1,2))==(gap(u)>=0)
    mixed(u,p,[w/p for w in bad],[w/(1-p) for w in good],3)


def main():
    assert __debug__
    start = Q(1,10)
    mixed(start,Q(1,2),[0,1],[Q(6,10),Q(1,10),0,Q(3,10)],2)
    print('two-position beta',beta(start,start))
    lo,hi = Q(105063058182000,10**15),Q(105063058182100,10**15)
    assert gap(lo)>0>gap(hi)
    print('cubic u in (0.1050630581820, 0.1050630581821)')
    print('three-position beta',beta(lo,hi))
    left,right = Q(1,5),Q(21,100)
    for _ in range(64):
        mid = (left+right)/2
        if law(mid,3)[0]>0:
            left=mid
        else:
            right=mid
    assert law(left,3)[0]>0>law(right,3)[0]
    print('positive coverage beta',beta(left,right))
    for k,a,b in [(2,start,Q(1,8)),(3,Q(1,8),left)]:
        for d in range(11):
            f = d*(d-k)*(d-k-1)
            g = d*(d-k-1)**2
            assert min(f,g)>=0
            if d:
                assert f>=k*(k-d) and g>=k*(k+1-d)
        for i in range(101):
            check(a+(b-a)*i/100,k)
    for u in (lo,hi,Q(1,9),Q(1,6)):
        check(u,2 if u<=Q(1,8) else 3)
    print('dual inequalities and 206 mixed projection tests passed')
    # q=2*atanh(1/48). Bound the positive series tail geometrically.
    x = Q(1,48)
    q0 = 2*sum(x**(2*i+1)/(2*i+1) for i in range(8))
    q1 = q0+2*x**17/17/(1-x*x)
    m0 = 2*(1+q0)**9*(1-9*q1)
    m1 = 2*(1+q1)**9*(1-9*q0)
    d0 = 2*(1+q0)**8*(1-8*q1+81*q0*q0)
    d1 = 2*(1+q1)**8*(1-8*q0+81*q1*q1)
    assert 0<m0<m1 and 0<d0<d1
    for name,l,r in [('mean',m0,m1),('diagonal',d0,d1),
                     ('coverage floor',(7*m0-m1*m1-d1)/12,(7*m1-m0*m0-d0)/12),
                     ('excess cross budget',7*m0-m1*m1-d1-6,7*m1-m0*m0-d0-6)]:
        n = (l*10**6)//1
        assert Q(n,10**6)<l<r<Q(n+1,10**6)
        print('s=2',name,'between',n,'and',n+1,'millionths')


if __name__=='__main__':
    main()
