"""Independent of the zeta data. Build a finite field product and grade it."""
import math
from pathlib import Path
from argparse import ArgumentParser
import csv
import numpy as np

N = 1_000_001
RADII = [0, .5, 1, 1.5, 1.9, 2, 2.5, 3, 3.5]
SHAPES = {'equal': np.ones(4), 'balanced': np.sqrt(np.sort(np.roots([24,-96,96,-32,3])))}
WEIGHTS = np.array([1,4,10,19,29,37,40,37,29,19,10,4,1])


def modes(limit):
    k = np.arange((math.isqrt(4*limit-3)+1)//2)
    return 2*k+1, k*(k+1)//2


def field(limit, shape, radius):
    """A full period of field samples on a shared alias-free grid, then read bins."""
    s, tri = modes(limit)
    length = 1 << int(4*tri[-1]).bit_length()
    delta = radius/(4*math.sqrt(limit))
    a = np.zeros(length)
    product = None
    for pos in shape:
        a[tri] = np.cos(s * delta * pos)
        samples = np.fft.rfft(a)
        if product is None:
            product = samples
        else:
            product *= samples
    return np.fft.irfft(product, n=length)[1:(limit+1)//2]


def mean(r):
    """S^3 radial response, through k=16 (next term < 2e-21 up to R=3.83)."""
    x = -r*r/4
    result = 1.
    for k in range(16, 0, -1):
        result = 1 + x*result/(k*(k+1))
    return result


def bands(r, name='balanced'):
    if name == 'equal':
        return np.cos(r/2), np.cos(r/4)**4
    l = 1 - r**2/8 + r**4/192 - r**6/9216
    return l, l + r**8/516096


def gap(n, r, name):
    l,h = bands(r,name)
    return l*np.sqrt(n) - (h-l)*(n+1)


def limit_radius(n, name):
    lo,hi = 0.,math.pi
    for _ in range(65):
        mid = (lo+hi)/2
        if gap(n, mid, name)>0:
            lo = mid
        else:
            hi = mid
    return lo


def predict(limit, name, radius):
    n = np.arange(3,limit+1,2)
    c = field(limit, SHAPES[name], radius)
    r = radius*np.sqrt(n/limit)
    f = mean(r)
    common = f*(n+1+np.sqrt(n)/2)
    lo, hi = bands(r)
    mid = ((n+1)*hi+(n+1+np.sqrt(n))*lo)/2
    return c, f, c<common, c<mid


def answers(limit):
    """Used only for grading, separate sieves for divisors and primality."""
    sigma = np.arange(1, limit+1, 2)
    for d in range(1,limit//3+1,2):
        sigma[3*d//2::d] += d
    prime = np.ones(limit+1, dtype=bool)
    prime[:2] = False
    for p in range(2,math.isqrt(limit)+1):
        if prime[p]:
            prime[p*p::p] = False
    return sigma[1:], prime[3::2]


def fold_test(n, predicted, truth):
    # Process one reading at a time. A surviving word has only one possible
    # extension, as the last coefficient is 1. Keep all candidates until unique.
    initial = np.arange(4096)
    cost = ((initial[:,None] >> np.arange(11,-1,-1)) & 1) @ WEIGHTS[:-1]
    used = blocks = mistakes = 0
    for a in range(60):
        if math.gcd(a,60) != 1:
            continue
        idx = np.flatnonzero((n>78000)&(n%60==a))
        used += len(idx)
        for start in range(0,len(idx),35):
            start = min(start,len(idx)-35) # overlap the last block as needed
            ids = idx[start:start+35]
            readings = np.convolve(predicted[ids], WEIGHTS, mode='valid') % 17
            words = initial
            for target in readings:
                bit = (target-cost[words&4095])%17
                ok = bit<2
                words = 2*words[ok]+bit[ok]
            assert len(words)==1
            recovered = (words[0] >> np.arange(34,-1,-1)) & 1
            mistakes += int(np.count_nonzero(recovered!=truth[ids]))
            blocks += 1
    return used,blocks,mistakes


def sweep(limit=N):
    n = np.arange(3,limit+1,2)
    later = n>78000
    sigma = None
    for radius in RADII:
        for name in SHAPES:
            c, f, label, cert = predict(limit,name,radius)
            if sigma is None:
                sigma, prime = answers(limit)
                print(f'{len(n)} odds, {sum(prime)} primes. Above 78000: {later.sum()} odds, {prime[later].sum()} primes.')
            assert np.isfinite(c).all()
            drift = c/sigma - f
            fp,fn = label&~prime, ~label&prime
            row = dict(Rmax=radius,shape=name,false_primes=fp.sum(),missed_primes=fn.sum(),
                errors_above_78000=np.sum((fp|fn)&later),rms_drift=np.sqrt(np.mean(drift**2)),
                max_drift=np.abs(drift).max(),worst_n=n[np.argmax(np.abs(drift))] if radius else '',
                balanced_midpoint_errors=np.sum(cert!=prime) if radius==2 else '')
            if not radius:
                assert np.array_equal(c.round(), sigma)
                print('Center max absolute coefficient error',max(abs(c-sigma)))
            if radius == 2 and name == 'balanced':
                r = radius*np.sqrt(n/limit)
                l,h = bands(r)
                assert np.all(c >= l*sigma-1e-7) and np.all(c <= h*sigma+1e-7)
                assert np.all(gap(n,r,name)>0) and np.array_equal(cert,prime)
                print('Min guaranteed half-gap', min(gap(n,r,name))/2)
                print('Folded distinct positions / blocks / discrepancies',fold_test(n,cert,prime))
            yield row


if __name__=='__main__':
    parser = ArgumentParser()
    parser.add_argument('output',type=Path)
    args = parser.parse_args()
    for method in SHAPES:
        print('Boundary of sufficient range',method,limit_radius(N,method))
    with args.output.open('w',newline='') as out:
        for i, row in enumerate(sweep()):
            if not i:
                writer = csv.DictWriter(out,row,lineterminator='\n')
                writer.writeheader()
            writer.writerow(row)
            out.flush()
