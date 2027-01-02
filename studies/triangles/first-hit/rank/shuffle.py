"""Post hoc decomposition of the same discrepancy under a random shuffle of labels."""
from functools import lru_cache
from math import comb, sqrt
from pathlib import Path
from follow import load, r, p, SIZE


@lru_cache(None)
def moments(n,x):
    cap = min(r,n)
    denom = comb(n,x)
    miss = comb(n-cap,x)
    # The first hit is at i when the other x-1 hits lie strictly after it.
    counts = [comb(n-i,x-1) if x else 0 for i in range(1,cap+1)]
    assert sum(counts)+miss == denom
    attempts = sum(i*count for i,count in enumerate(counts,1))+miss*cap
    assert attempts == comb(n+1,x+1)-comb(n-cap+1,x+1)
    mean = (denom-miss-p*attempts)/denom
    second = (sum((1-p*i)**2*count for i,count in enumerate(counts,1))+miss*(p*cap)**2)/denom
    return mean, second-mean**2, attempts/denom


n,x,k,_ = load(Path(__file__).with_name('follow.txt'))
assert min(n)>=r
events = int(((k>0)&(k<=r)).sum())
attempts = sum(min(r,int(i) or r) for i in k)
assert (events,attempts)==(1452,268897)
observed = (events-p*attempts)/SIZE
means, variances, times = zip(*(moments(int(a),int(b)) for a,b in zip(n,x)))
center,sd = sum(means)/SIZE,sqrt(sum(variances))/SIZE
print('post hoc permutation expectation of attempts',f'{sum(times):.4f}')
print('D observed, shuffle expectation, residual, conditional sd, standardized residual')
print(*(f'{v:.8f}' for v in (observed,center,observed-center,sd,(observed-center)/sd)))
