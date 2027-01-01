"""Recover zeros from reflection phases alone. No reference heights or arithmetic input."""
import os
for key in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):
    os.environ[key]='1'
import csv
from functools import lru_cache
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree

HERE = Path(__file__).resolve().parent
LEFT, RIGHT, LOWER, UPPER = 10, 990, -.90, -.13
AGREE = .01

@lru_cache(None)
def basis(m, degree):
    # Orthogonalize the Chebyshev samples on the discrete uniform mesh.
    x = np.linspace(-1.,1.,2*m+1)
    V = np.polynomial.chebyshev.chebvander(x, degree)
    Q, R = np.linalg.qr(V, mode='reduced')
    return Q, np.linalg.inv(R)

def recover(phase, step, radius, degree, record_poles=False):
    """Fit P(z)/conj(P(conj(z))) over real samples, one fit per width-two tile."""
    m = round(radius/step)
    Q, R = basis(m, degree)
    out = []
    for left in range(LEFT, RIGHT, 2):
        center = left + 1
        j = round(center/step)
        halfangle = phase[j-m:j+m+1]/2
        # On the measurement axis Im(exp(-i angle/2)*P) = 0.
        A = np.column_stack([-np.sin(halfangle)[:,None]*Q, np.cos(halfangle)[:,None]*Q])
        _, _, Vh = np.linalg.svd(A, full_matrices=False)
        p = R @ (Vh[-1,:degree+1] + 1j*Vh[-1,degree+1:])
        z = center + radius*np.polynomial.chebyshev.chebroots(p)
        inside = (z.real>=left)&(z.real<left+2)&(z.imag>=LOWER)&(z.imag<UPPER)
        if record_poles:
            # Poles are the conjugates of all numerator roots in this local fit.
            for root in z[inside]:
                pole=z.conj()[np.argmin(abs(z.conj()-root))]
                out.append((root.real,root.imag,pole.real,pole.imag,abs(pole-root)))
        else:
            out.extend(z[inside])
    if record_poles:
        return np.array(sorted(out))
    return np.sort(out)

def nearest(a,b):
    da = np.column_stack([a.real,a.imag])
    db = np.column_stack([b.real,b.imag])
    return cKDTree(db).query(da)

def agree(a,b):
    distance, j = nearest(a,b)
    return (distance<=AGREE)&(nearest(b,a)[1][j]==np.arange(len(a))), distance

def sources():
    # Synthetic test lines with different complex offsets, kept away from strip edges.
    j = np.arange(16)
    return 36.25 + 61*j - 1j*(.21 + .04*j)

def tests(phase):
    t = np.arange(len(phase))/4
    yield 'fine', phase, .25
    yield 'decimated', phase[::2], .50
    noise = np.random.default_rng(84931).normal(size=len(t))
    for tag, sigma in [('noise7',1e-7),('noise5',1e-5),('noise3',1e-3)]:
        yield tag, phase + sigma*noise, .25
    w = sources()
    gain = np.prod((t[:,None]-w)/(t[:,None]-w.conj()),axis=1)
    yield 'injected', phase + np.angle(gain), .25

def generate():
    phase = np.loadtxt(HERE/'angles.txt')
    assert len(phase)==4001
    with (HERE/'runs.csv').open('w',newline='') as f:
        log = csv.writer(f,lineterminator='\n')
        log.writerow(['test','first','second','agreed'])
        for name, angles, step in tests(phase):
            d1, d2 = (20,18) if step==.25 else (13,12)
            a = recover(angles,step,7,d1)
            b = recover(angles,step,6.5,d2)
            ok, delta = agree(a,b)
            print(name,len(a),len(b),ok.sum(),flush=True)
            log.writerow([name,len(a),len(b),ok.sum()])
            np.savetxt(HERE/(name+'.csv'), np.column_stack([a.real,a.imag,ok,delta]),
                delimiter=',',comments='',header='real_t,imag_t,agreed,fit_distance',
                fmt=['%.12f','%.12f','%d','%.8g'])

if __name__=='__main__':
    generate()
