"""Signed halves, geometry-stratified shuffles and other prespecified comparisons."""
import sys
from math import comb, exp, fsum, prod, sqrt
import numpy as np
from plan import HERE, ROOT, R, sample
sys.path.insert(0,str(ROOT/'paired'))
from inputs import rates


def reference(a,b,c):
    if not b or not c:
        return 0.,0.,0.
    mean=b*c/a
    pairs=b*c*(b-1)*(c-1)/(a*(a-1)) if a>1 else 0.
    p=1-comb(a-b,c)/comb(a,c)
    assert abs(1-p-prod(1-b/(a-i) for i in range(c)))<1e-12
    assert -1e-12<=p-1+exp(-mean)<=(b+c)/(2*a)+1e-12
    return mean,pairs,p


def shuffling_separately(a,cols):
    if not min(cols):
        return 0.,0.,0.
    terms=[prod(comb(n,k) for n in cols)/comb(a,k)**9 for k in range(1,min(cols)+1)]
    prob=fsum(v if i%2==0 else -v for i,v in enumerate(terms))
    assert 0<=prob<=1
    return terms[0],2*terms[1] if len(terms)>1 else 0,prob


def combine(parts):
    y,z,p=zip(*parts)
    m=fsum(y)
    return m,fsum(z)+m*m-fsum(v*v for v in y),1-prod(1-a for a in p)


def law(ps):
    poly=np.array([1.])
    for p in ps:
        poly=np.convolve(poly,[1-p,p])
    assert abs(sum(poly)-1)<1e-11
    return poly


def analyze():
    steps=sample()
    data=[list(map(int,row.split())) for row in (HERE/'counts.txt').read_text().splitlines()]
    assert [row[0] for row in data]==[h for h,_,_ in steps]
    observed=[]
    halves=[]
    separate=[]
    strat=[]
    for h,a,b,c,x,*rest in data:
        observed.append((x,x*(x-1),int(x>0)))
        halves.append(reference(a,b,c))
        separate.append(shuffling_separately(a,rest[:10]))
        strat.append(combine([reference(*rest[i:i+3]) for i in range(10,26,4)]))
    ps=np.array(halves)[:,2]
    poly=law(ps)
    y,z,u=np.sum(observed,axis=0)
    low=fsum(poly[:u+1])
    high=fsum(poly[u:])
    mu=rates(steps,R,0,64)
    print('steps screened minus plus',len(data),*np.sum(np.array(data)[:,1:4],axis=0))
    print('method rows ordered_pairs covered percent')
    print('observed',y,z,u,f'{100*u/len(data):.6f}')
    for name,rows in [('halves',halves),('separate_columns',separate),('geometry',strat),
                      ('size_adjusted',np.stack((mu,mu*mu,-np.expm1(-mu)),axis=1))]:
        v,w,p=map(fsum,zip(*rows))
        print(name,*(f'{a:.6f}' for a in (v,w,p,100*p/len(data))))
    v,w,p=map(fsum,zip(*halves))
    print('lower_inclusive upper_inclusive two_sided sd')
    print(*(f'{a:.9f}' for a in (low,high,min(1,2*min(low,high)),sqrt(ps@(1-ps)))))
    print('central_95_reference',*np.searchsorted(poly.cumsum(),[.025,.975]))
    print('actual_minus_halves complete_rows minus_excess_after_first covered percentage_points')
    print(*(f'{a:.6f}' for a in (y-v,(v-p)-(y-u),u-p,100*(u-p)/len(data))))
    print('poisson_from_halves',f'{fsum(1-exp(-m) for m,_,_ in halves):.6f}')


if __name__=='__main__':
    assert __debug__
    analyze()
