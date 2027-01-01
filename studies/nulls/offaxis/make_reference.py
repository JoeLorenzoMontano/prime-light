"""Tabulate the first 1,000 positive critical-line ordinates numerically."""
import os
for key in ('OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS', 'OMP_NUM_THREADS'):
    os.environ[key] = '1'
from pathlib import Path
import csv
import numpy as np
from scipy.special import loggamma, bernoulli, factorial

def hardy(t, cutoff=512, terms=14):
    """Real Hardy Z, via Euler–Maclaurin for zeta on 0 < t <= 1420."""
    logs = np.log(np.arange(1, cutoff, dtype=float))
    weights = np.exp(-logs/2)
    coeffs = bernoulli(terms*2)[2::2] / factorial(np.arange(2, terms*2+1, 2))
    s = 0.5 + 1j*np.asarray(t, dtype=float)
    tail = cutoff/(s-1) + .5
    rising = s/cutoff
    for j, b in enumerate(coeffs):
        tail += b*rising
        rising *= ((s + 2*j+1)/cutoff)*((s + 2*j+2)/cutoff)
    z = tail*np.exp(-s*np.log(cutoff))
    for i in range(0, len(s), 1000):
        z[i:i+1000] += np.exp(-1j*np.outer(s[i:i+1000].imag, logs)) @ weights
    theta = loggamma(s/2).imag - s.imag*.5*np.log(np.pi)
    return (z*np.exp(1j*theta)).real

def locate(step=.05, cutoff=512):
    grid = np.arange(0,1420,step)
    values = hardy(grid, cutoff)
    i = np.where(values[:-1]*values[1:]<0)[0]
    assert len(i)==1000, len(i)
    lo, hi = grid[i], grid[i+1]
    flo = values[i]
    for _ in range(40):
        mid = (lo+hi)/2
        up = flo*hardy(mid, cutoff)<0
        lo = np.where(up, lo, mid)
        hi = np.where(up, mid, hi)
    return (lo+hi)/2

if __name__=='__main__':
    y = locate()
    print(len(y), y[:3], y[-3:], np.min(np.diff(y)))
    with Path(__file__).with_name('reference.csv').open('w',newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(['index','gamma'])
        w.writerows(enumerate(y.tolist(), 1))
