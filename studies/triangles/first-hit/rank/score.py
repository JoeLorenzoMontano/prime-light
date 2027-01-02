"""Retrospective first-rank checks, conditioning on actual list lengths."""
from itertools import combinations, product
from math import comb, log, sqrt
from pathlib import Path
import numpy as np

seed, trials = 427103, 20000
cutoffs = [(1,3),(2,5),(9,20)]


def residual(n, k, p):
    # Rows are replicates, columns are scales. k=0 means no event before the cap.
    w = int(n.max()) + 1
    off = w * np.arange(k.shape[0])[:,None]
    def hist(values):
        return np.bincount((values+off).ravel(), minlength=w*len(k)).reshape(-1,w)[:,1:]
    stops = hist(np.where(k>0,k,n))
    risk = stops[:,::-1].cumsum(axis=1)[:,::-1]
    return (hist(k).cumsum(axis=1)-p*risk.cumsum(axis=1))/n.size


def permutation(n,x):
    return (n+1)/(x+1), x*(n+1)*(n-x)/((x+1)**2*(x+2))


def unit_tests():
    for n in range(1,12):
        for x in range(1,n+1):
            values = [c[0] for c in combinations(range(1,n+1),x)]
            mu, var = permutation(n,x)
            assert len(values) == comb(n,x)
            assert abs(sum(values)/len(values)-mu)<1e-12
            assert abs(sum((v-mu)**2 for v in values)/len(values)-var)<1e-12
    n = np.array([0,1,3,5])
    k = np.array(list(product(*(range(v+1) for v in n))))
    p = 0.25
    result = residual(n,k,p)
    weights = []
    for row,curve in zip(k,result):
        weights.append(np.prod([p*(1-p)**(r-1) if r else (1-p)**a for a,r in zip(n,row)]))
        for i,d in enumerate(curve,1):
            events = sum(0<r<=i for r in row)
            attempts = sum(min(i,r or a) for r,a in zip(row,n))
            assert d == (events-p*attempts)/n.size
    assert abs(sum(weights)-1)<1e-12 and np.max(np.abs(np.array(weights)@result))<1e-12


def score(band, x, n, k, a, b):
    # p is specified before scoring this statistic, with no parameter fit.
    p = (1+log((b-a)/a))**-10
    ok = x>0
    assert np.array_equal(ok,k>0) and (n>=x).all() and (k>=0).all()
    assert (k[ok]<=n[ok]-x[ok]+1).all()
    mu, var = permutation(n[ok],x[ok])
    sd = sqrt(var.sum())
    curve = residual(n,k[None,:],p)[0]
    where = int(np.argmax(abs(curve)))
    observed = abs(curve[where])
    expected = (-np.expm1(n*np.log1p(-p))).sum()
    exposure = np.where(ok,k,n).sum()
    assert abs(curve[-1]-(ok.sum()-p*exposure)/n.size)<1e-12
    rng = np.random.Generator(np.random.PCG64(seed+band*1000+10*b+a))
    suprema = []
    for _ in range(trials//100):
        draws = 1+np.floor(np.log1p(-rng.random((100,len(n))))/np.log1p(-p)).astype(np.int64)
        paths = residual(n,np.where(draws<=n,draws,0),p)
        suprema.extend(abs(paths).max(axis=1))
    assert len(suprema)==trials
    count = np.count_nonzero(np.array(suprema)>=observed-1e-13)
    print(band,f'{a}/{b}',n.sum(),x.sum(),ok.sum(),k.sum(),f'{mu.sum():.3f}',f'{sd:.3f}',
          f'{(k.sum()-mu.sum())/sd:+.3f}',f'{p:.8f}',exposure,f'{ok.sum()/exposure:.8f}',
          f'{expected:.3f}',f'{curve[-1]:+.6f}',where+1,f'{curve[where]:+.6f}',
          f'{sorted(suprema)[int(.95*trials)-1]:.6f}',count,f'{(count+1)/(trials+1):.5f}')


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled')
    unit_tests()
    rows = np.loadtxt(Path(__file__).with_name('ranks.txt'),skiprows=1,dtype=np.int64)
    assert rows.shape == (2048,9) and len(set(rows[:,1])) == 2048
    assert np.all(np.diff(rows[:,3::2],axis=1)<=0) and np.all(np.diff(rows[:,4::2],axis=1)<=0)
    print('Finite subset, exact censoring and zero-mean checks passed.')
    print('PCG64 seed base',seed,'replicates per row',trials)
    print('band beta retained hits covered rank_sum perm_mean perm_sd perm_z p attempts observed_rate expected_covered D_end worst_rank D_worst absD95 exceedances MC_tail')
    for j in (18,19):
        r = rows[rows[:,0]==j]
        assert len(r)==1024
        for i,(a,b) in enumerate(cutoffs):
            score(j,r[:,2],r[:,3+2*i],r[:,4+2*i],a,b)
