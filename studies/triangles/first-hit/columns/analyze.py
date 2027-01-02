"""Coverage from separate column totals, conditional on each scale's list."""
from math import comb, exp, fsum, log, prod, sqrt
import sys
import numpy as np
from plan import HERE, ROOT, R, sample

sys.path.insert(0,str(ROOT/'paired'))
from inputs import C, rates


def forecast(n,c):
    # Probability that the intersection of ten uniform subsets is nonempty.
    if min(c)==0:
        return 0.,0.,0.
    moments=[prod(comb(a,j) for a in c)/comb(n,j)**(len(c)-1)
             for j in range(1,min(c)+1)]
    mu=moments[0]
    pairs=2*moments[1] if len(moments)>1 else 0.
    p=fsum(x if j%2==0 else -x for j,x in enumerate(moments))
    # Check the two finite inequalities in the note.
    assert -1e-11<=p<=1+1e-11
    assert -1e-11<=p-1+exp(-mu)<=(mu*mu-pairs)/2+1e-11
    return mu,pairs,min(1.,max(0.,p))


def positive_recurrence(n,c):
    # A check avoiding all cancellation, via successive hypergeometric draws.
    if n==0:
        return 0.
    a=np.zeros(n+1)
    a[n]=1.
    for b in c:
        y=np.zeros(n+1)
        for j in np.flatnonzero(a>0):
            j=int(j)
            for k in range(max(0,b+j-n),min(j,b)+1):
                y[k]+=a[j]*(comb(j,k)*comb(n-j,b-k)/comb(n,b))
        a=y
    return 1-a[0]


def law(ps):
    out=np.array([1.])
    for p in ps:
        out=np.convolve(out,[1-p,p])
    assert abs(sum(out)-1)<1e-11
    return out


def evaluate(source,parity):
    trials=[]
    for row in source:
        h,n,x,*p=row
        c=p[:10]
        if parity and len(p)>10:
            x+=p[10]
            c=[a+b for a,b in zip(c,p[11:],strict=True)]
        assert all(x<=a<=n for a in c)
        mu,pairs,pr=forecast(n,c)
        if len(trials)<8:
            assert abs(positive_recurrence(n,c)-pr)<1e-11
        trials.append((n,x,x*(x-1),int(x>0),mu,pairs,pr,1-exp(-mu)))
    n,x,y,u,m,d,p,b=np.array(trials).T
    print('parity' if parity else 'prime')
    print('steps candidates hits pairs covered',len(n),*(int(v.sum()) for v in (n,x,y,u)))
    print('shuffle_expected_hits_pairs_covered Poisson_given_mean',
          *(f'{v.sum():.6f}' for v in (m,d,p,b)))
    print('finite_bound_over_scales',f'{(m@m-sum(d))/2:.6f}')
    print('maximum_mean maximum_per_scale_Poisson_gap',f'{max(m):.6f}',f'{max(p-b):.6f}')
    if not parity:
        dist=law(p)
        k=int(u.sum())
        low=sum(dist[:k+1])
        high=sum(dist[k:])
        print('actual_minus_shuffle_pp sd_scales lower_inclusive upper_inclusive two_sided',
              *(f'{z:.9f}' for z in (100*(k-p.sum())/len(p),sqrt(p@(1-p)),low,high,min(1,2*min(low,high)))))
        print('central_95_reference',*np.searchsorted(dist.cumsum(),[.025,.975]))


if __name__=='__main__':
    assert __debug__
    steps=sample()
    data=[list(map(int,line.split())) for line in (HERE/'counts.txt').read_text().splitlines()]
    assert [r[0] for r in data]==[r[0] for r in steps]
    print('additional_square_flags',sum(sum(r[14:]) for r in data))
    for parity in (False,True):
        evaluate(data,parity)
    print('model expected_hits expected_pairs expected_covered')
    for name,expected in [('integrated',rates(steps,R,0,64)),
                          ('leading',np.array([2*C*R*R/log(h)**10 for h,c,d in steps]))]:
        print(name,*(f'{x:.5f}' for x in [expected.sum(),expected@expected,np.sum(1-np.exp(-expected))]))
