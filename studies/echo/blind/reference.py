"""Independent scoring heights from Hardy Z. No simulated scan is an input."""
import os
for key in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'):
    os.environ[key] = '1'

import argparse
from pathlib import Path
import numpy as np
from mpmath import mp
from scipy.special import bernoulli, factorial, loggamma

OUT = Path(__file__).with_name('reference.csv')
CUTS = (10, 1420, 3000, 4500, 6000, 6500)
STEP = 40  # samples per unit height


def hardy(t, cutoff=2304, grid=False):
    """Euler-Maclaurin, as in studies/lattice/spectra/reference.py.

    On the fixed grid, separate block phase from within-block phase. This
    avoids evaluating an exponential for every element of the full grid.
    """
    ext = np.longdouble
    t = np.asarray(t, dtype=ext)
    if grid:
        assert np.max(abs(np.diff(t) - 1/ext(STEP))) < 2e-12
    logs = np.log(np.arange(1, cutoff, dtype=ext))
    weights = np.exp(-logs/2)
    s = .5 + 1j*t
    tail = cutoff/(s-1) + .5
    rising = s/cutoff
    coeffs = bernoulli(48)[2::2]/factorial(np.arange(2,49,2))
    for j, b in enumerate(coeffs):
        tail += b*rising
        rising *= ((s+2*j+1)/cutoff)*((s+2*j+2)/cutoff)
    z = tail*np.exp(-s*np.log(ext(cutoff)))
    block = 256
    if grid:
        offsets = np.arange(block, dtype=ext)/STEP
        phase = np.exp(-1j*np.outer(offsets, logs)).astype(complex)
        for start in range(0, len(t), block):
            v = (weights*np.exp(-1j*t[start]*logs)).astype(complex)
            b = z[start:start+block]
            b += phase[:len(b)] @ v
    else:
        for start in range(0,len(t),block):
            b = z[start:start+block]
            b += np.exp(-1j*np.outer(t[start:start+block],logs)) @ weights
    theta = loggamma(s.astype(complex)/2).imag - t*.5*np.log(ext(np.pi))
    return (z*np.exp(1j*theta)).real.astype(float)


def locate():
    grid = np.arange(CUTS[0]*STEP-7,CUTS[-1]*STEP+8,dtype=np.longdouble)/STEP
    vals = hardy(grid, grid=True)
    idx = np.flatnonzero(vals[:-1]*vals[1:] < 0)
    idx = idx[(idx >= 7) & (idx < len(grid)-8)]
    # Fit around each bracket midpoint, with coordinates in grid steps.
    offsets = np.arange(-5,7)
    coeff = np.linalg.solve(np.vander(offsets-.5, increasing=True),
                            vals[idx[:,None]+offsets].T)
    der = np.polynomial.polynomial.polyder(coeff)
    x = np.zeros(len(idx))
    def evaluate(a):
        return np.polynomial.polynomial.polyval(x,a,tensor=False)
    for _ in range(6):
        x -= evaluate(coeff)/evaluate(der)
    assert np.max(abs(x)) <= .5
    t = grid[idx]+(x+.5)/STEP
    # One direct evaluation at a different cutoff for every root, including
    # those on both sides of a close pair. Record the size of the correction.
    correction = hardy(t, cutoff=2576)/(STEP*evaluate(der))
    print('largest correction', max(abs(correction)))
    assert max(abs(correction)) < 1e-9
    return (t-correction).astype(float)


def audit(t):
    assert np.isfinite(t).all() and np.all(np.diff(t)>0)
    assert CUTS[0] < t[0] < t[-1] < CUTS[-1]
    close = np.argmin(np.diff(t))
    print('minimum gap', np.diff(t)[close], 'next to', t[close])
    with mp.workdps(30):
        base = mp.nzeros(CUTS[0])
        edge = []
        for cut in CUTS:
            n = int(np.searchsorted(t,cut))
            print('below',cut,n)
            assert n == mp.nzeros(cut)-base
            edge.extend([n-1,n])
        samples = set(range(0, len(t), 256)) | set(edge) | {close,close+1}
        errors = [abs(mp.findroot(mp.siegelz, (mp.mpf(t[i])-.0001,mp.mpf(t[i])+.0001))-t[i])
                  for i in sorted(samples) if 0 <= i < len(t)]
        print(len(errors),'mpmath checks, worst height difference',float(max(errors)))
        assert max(errors) < mp.mpf('2e-10')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check',action='store_true',help='audit saved file without rewriting')
    parser.add_argument('--compare',action='store_true',help='recompute and compare in memory')
    args = parser.parse_args()
    if args.check or args.compare:
        values = np.loadtxt(OUT, skiprows=1)
        audit(values)
        if args.compare:
            np.testing.assert_allclose(values,locate(),rtol=0,atol=2e-10)
    else:
        values = locate()
        audit(values)
        np.savetxt(OUT,values,fmt='%.12f',header='height',comments='')
