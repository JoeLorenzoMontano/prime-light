"""Score the single prespecified comparison. Uncovered scales have rank zero on disk."""
from math import comb, log, sqrt
from pathlib import Path
import sys
import numpy as np
from plan import R, SIZE, sample

r, p, trials, seed = 231, (1+log(2))**-10, 99999, 231019


def load(path):
    rows = Path(path).read_text().splitlines()[1:]
    assert len(rows)==SIZE
    data = []
    for (h,c,d),line in zip(sample(),rows):
        scale,n,x,k,semi,*xy = map(int,line.split())
        assert scale==h and n>=x>=0 and len(xy)==2*x and n-x<=semi<=10*(n-x)
        assert (1<=k<=n-x+1 if x else k==0)
        points = [(max(a,abs(b)),a,b) for a,b in zip(xy[::2],xy[1::2])]
        assert points==sorted(set(points)) and all(a>0 and radius<=R for radius,a,b in points)
        data.append((n,x,k,semi))
    return np.array(data,dtype=np.int64).T


def main(path):
    n,x,k,semis = load(path)
    cap = np.minimum(n,r)
    found = (k>0)&(k<=r)
    events = int(found.sum())
    attempts = int(np.where(found,k,cap).sum())
    D = (events-p*attempts)/SIZE
    expected = (-np.expm1(cap*np.log1p(-p))).sum()
    expected_full = (-np.expm1(n*np.log1p(-p))).sum()
    sd = sqrt((1-p)*expected)/SIZE  # variance of stopped Bernoulli residuals
    print('scales, min/max cap-free list, lists shorter than 231',SIZE,n.min(),n.max(),(n<r).sum())
    print('retained, verified semiprime readings, genuine starts',n.sum(),semis.sum(),x.sum())
    print('covered observed, model', (x>0).sum(), f'{expected_full:.5f}')
    print('covered by rank 231 observed, model',events,f'{expected:.5f}')
    print('attempts, observed rate, specified p',attempts,f'{events/attempts:.10f}',f'{p:.10f}')
    print('primary D, null sd, D/sd',f'{D:+.8f}',f'{sd:.8f}',f'{D/sd:+.5f}')
    rng = np.random.Generator(np.random.PCG64(seed))
    ge = 0
    for start in range(0,trials,250):
        u = rng.random((min(250,trials-start),SIZE))
        geom = 1+np.floor(np.log1p(-u)/np.log1p(-p)).astype(np.int64)
        sim_events = (geom<=cap).sum(axis=1)
        sim_attempts = np.minimum(geom,cap).sum(axis=1)
        ge += int(np.count_nonzero((sim_events-events)>=p*(sim_attempts-attempts)))
    print('simulations, at least observed, one-sided plus-one tail',trials,ge,f'{(ge+1)/(trials+1):.5f}')
    perm = np.array([1-comb(int(a-b),int(t))/comb(int(a),int(t)) for a,b,t in zip(n,cap,x)])
    print('conditional permutation expected covered by rank 231, sd, z',
          f'{perm.sum():.5f}',f'{sqrt(perm@(1-perm)):.5f}',f'{(events-perm.sum())/sqrt(perm@(1-perm)):+.5f}')


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled')
    main(sys.argv[1] if len(sys.argv)>1 else Path(__file__).with_name('follow.txt'))
