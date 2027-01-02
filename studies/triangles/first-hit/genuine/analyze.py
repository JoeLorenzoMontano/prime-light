"""One predeclared joint test and descriptive diagnostics for the fixed sample."""
from collections import Counter
from math import sqrt
import os
import sys

import numpy as np

from forecast import N, R, ROOT, C, rates
from extract import read


def scores(x, lam):
    z1 = (x-lam).sum(axis=-1)/sqrt(lam.sum())
    z2 = ((x-lam)**2-x).sum(axis=-1)/sqrt(2*(lam**2).sum())
    return z1,z2,np.maximum(abs(z1),abs(z2))


def primary(x, lam):
    z1,z2,test = scores(x,lam)
    rng = np.random.Generator(np.random.PCG64(20270101205820))
    draws = 19999
    exceed = 0
    for lo in range(0,draws,128):
        samples = rng.poisson(lam,size=(min(draws-lo,128),N))
        exceed += int(np.count_nonzero(scores(samples,lam)[2] >= test))
    print("Zmean Zpair Max exceedances draws p")
    print(f"{z1:.7f} {z2:.7f} {test:.7f}",exceed,draws,f"{(exceed+1)/(draws+1):.6f}")


def transfer(initial, x):
    # Load the previous experiment exactly as run and keep only band 19.
    here = os.getcwd()
    os.chdir(ROOT/'endpoint')
    sys.path.insert(0,os.getcwd())
    import flow
    data = flow.read()[1024:]
    os.chdir(here)
    assert len(data) == N
    # Only the counts at 0.475 are used as input in the target band.
    law = Counter(initial)
    unsupported = 0.
    for i in range(250):
        counts, flags = Counter(), Counter()
        for rs in data:
            old = [r for r in rs if not r or r[0]>i]
            n = len(old)
            counts[n] += 1
            flags[n] += sum(t<=i+1 for r in old for t in r)
        nex = Counter()
        for n,v in law.items():
            if not counts[n]:
                unsupported += v
            drop = min(1, flags[n]/counts[n]) if counts[n] else 0
            nex[n] += v*(1-drop)
            if drop:
                nex[n-1] += v*drop
        law = nex
    assert abs(sum(law.values())-N)<1e-8
    truth = Counter(x.tolist())
    print("transfer observed_empty predicted_empty signed_difference TV avg_unsupported")
    print(*(f"{v:.8f}" for v in (truth[0]/N,law[0]/N,(law[0]-truth[0])/N,
                                  flow.tv(law,truth)/N,unsupported/(250*N))))


if __name__ == "__main__":
    assert __debug__
    rows,counts,initial = read()
    x = np.array(counts)
    lam = rates(rows,R,0,64)
    print("observed_counts",sorted(Counter(counts).items()))
    print("model total_hits ordered_pairs coverage")
    print("actual",x.sum(),(x*(x-1)).sum(),(x>0).sum())
    h = np.array([h for h,c,d in rows])
    for name,m in (("finite",lam),("leading",2*C*R**2/np.log(h)**10)):
        print(name,*(f"{v:.6f}" for v in (m.sum(),(m*m).sum(),-np.expm1(-m).sum())))
    primary(x,lam)
    print("ordered_pair_difference rate_component residual")
    print(*(f"{v:.6f}" for v in ((x*(x-1)-lam**2).sum(),2*(lam*(x-lam)).sum(),((x-lam)**2-x).sum())))
    print("threshold sum_above expected_weight_at_or_above difference_per_scale shortfall")
    for j in range(7):
        actual = x[x>j].sum()
        ref = lam[x>=j].sum()
        diff = (actual-ref)/N
        print(j,actual,f"{ref:.6f} {diff:.7f} {max(-diff,0.):.7f}")
    transfer(initial,x)
