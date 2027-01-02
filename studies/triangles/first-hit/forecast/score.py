"""Planned first-failure test and descriptive predictions."""
from math import sqrt, log, fsum, exp, log1p, expm1
from statistics import stdev
import numpy as np
from sympy import isprime
from plan import sample,HERE,N,R,rates,C
from collect import values


def run():
    steps = sample()
    rows = []
    with open(HERE/'stages.txt') as f,open(HERE/'witnesses.txt') as g:
        for (h,c,d),line,wit in zip(steps,f,g,strict=True):
            key,*v = map(int,line.split())
            assert h==key and len(v)==9 and sorted(v,reverse=True)==v
            u,w,*xy = map(int,wit.split())
            starts = set(zip(xy[::2],xy[1::2],strict=True))
            assert (u,w)==(c,d) and len(xy)==2*len(starts)==2*v[-1]
            for a,b in starts:
                assert all(map(isprime,values(h,c,d,a,b)))
            rows.append(v)
    A = np.array(rows,dtype=np.int64)
    assert len(rows)==N
    ref = [1+log((32-j)/(16+j)) for j in range(9)]
    s = np.array([(v/ref[0])**10 for v in ref])
    prob = np.append(-np.diff(s),s[-1])
    totals = A.sum(axis=0)
    n = int(totals[0])
    obs = np.append(-np.diff(totals),totals[-1])
    assert min(prob)>0 and abs(sum(prob)-1)<1e-12 and obs.sum()==n
    expected = n*prob
    def pearson(x):
        return (((x-expected)**2)/expected).sum(axis=-1)
    score = pearson(obs)
    sims = np.random.default_rng(20270101233612).multinomial(n,prob,size=199999)
    count = int(np.count_nonzero(pearson(sims)>=score))
    print('first_failure_or_hit actual expected pearson_contribution')
    for i,(x,y) in enumerate(zip(obs,expected)):
        print(i+1 if i<8 else 'hit',x,f'{y:.6f}',f'{(x-y)**2/y:.7f}')
    print('pearson exceed_or_equal simulations plus_one_p')
    print(f'{score:.8f}',count,len(sims),f'{(count+1)/(len(sims)+1):.6f}')
    print('stage survivors expected_survivors observed_step_rate model_step_rate')
    print(0,n,n,'- -')
    for i in range(1,9):
        print(i,totals[i],f'{n*s[i]:.6f}',f'{totals[i]/totals[i-1]:.8f}',f'{s[i]/s[i-1]:.8f}')
    print('model_endpoint_rate',f'{s[-1]:.12f}')
    x = A[:,-1]
    pairs = sum(x*(x-1))
    hit = x>0
    print('scales complete pairs covered coverage_pct')
    print(N,x.sum(),pairs,hit.sum(),f'{100*hit.mean():.6f}')
    print('model rows covered pct observed_minus_forecast_pp paired_se_pp')
    def show(name,mean,p):
        e = [int(a)-b for a,b in zip(hit,p)]
        print(name,*(f'{v:.6f}' for v in (fsum(mean),fsum(p),100*fsum(p)/N,
                                         100*fsum(e)/N,100*stdev(e)/sqrt(N))))
    show('initial_list',s[-1]*A[:,0],[-expm1(int(a)*log1p(-s[-1])) for a in A[:,0]])
    lam = rates(steps,R,0,64)
    show('geometry',lam,-np.expm1(-lam))
    leading = [2*C*R**2/log(h)**10 for h,c,d in steps]
    show('leading',leading,[1-exp(-v) for v in leading])


if __name__=='__main__':
    assert __debug__
    run()
