"""Prime Light / three walls experiment, numerical only.

Run from a checkout of Prime Light with dependencies from cusp/requirements.txt.
Writes three_walls.csv and two_probes.csv in a new directory.
The frequency scale, solver orders, loss model, noise levels and thresholds below
are experimental choices. No measured hardware data or claims of priority.
"""
import argparse
import csv
import os
from pathlib import Path
import sys
import tempfile
for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[key]="1"
for root in Path(__file__).resolve().parents:
    if (root/"cusp"/"network.py").exists():
        sys.path.insert(0, str(root/"cusp"))
        break
else:
    raise ImportError("Run this study within a Prime Light checkout containing cusp/network.py")
import numpy as np
from network import Model, parts, poles, matrix
import mpmath as mp

# s=1+z, z=i*f/1000 on the steady drive. Equations 13-15 of
# https://eprints.whiterose.ac.uk/id/eprint/147183/1/LS-journal-v2.pdf
# give an extra factor (1+q**(1-s))/(1+q**s) for q=2,3 vs q=1.
# At s=1+it, that numerator vanishes at t=(2n+1)pi/ln(q).
PROBES=np.pi/np.log([3.,2.])     # dimensionless, in units of 1 kHz
N=2000

def selected(p):
    vals=poles(matrix(*p))
    return vals[(vals.imag>2)&(vals.imag<19.5)&(vals.real<-.6)&(vals.real>-1.5)]

def impedance(p,load,t=PROBES):
    """Complex input impedance including load, divided by nominal load."""
    r,l,c=p
    z=1j*np.asarray(t)[:,None]
    ic=np.zeros_like(l)
    ic[...,1:]=1/c
    admittance=1/(r[...,None,:]+l[...,None,:]*z+ic[...,None,:]/z)
    return 1/(1/np.asarray(load)[...,None]+admittance.sum(axis=-1))

def reflected(Z,t=PROBES):
    """Reconstruct outgoing/incoming field ratio. This is NOT the raw voltage.
    With F the port displacement divided by H*u_y, the dimensionless circuit
    admittance of the branches is z*F, and Z=1/(1+z*F) for the nominal load.
    Incoming/outgoing solutions vary as y^s and y^(1-s), respectively.
    At the outlet their ratio (outgoing / incoming) is
    ((1+z)*F-1)/(1+z*F) = 1+1/z-(2+1/z)*Z.
    Any measurement or load error propagates through this reconstruction.
    """
    z=1j*np.asarray(t)
    return 1+1/z-(2+1/z)*Z

def diagnose(a):
    """Fixed screening rule. Class 0 means unclassified."""
    x,y=a.T
    return np.select([(x>.20)&(y>.20), (x>.07)&(y<.04),
                      (x<.04)&(y>.07)], [1,2,3], default=0)

def sweep(p,rng,tol):
    # Independent uniform component errors including load. For each drive,
    # independent uniform gain ±0.5% and phase ±0.5 degrees, then additive
    # complex Gaussian measurement noise (SD .001 per normalized quadrature).
    def perturb(x): return x*rng.uniform(1-tol,1+tol,(N,len(x)))
    Z=impedance(tuple(perturb(x) for x in p),rng.uniform(1-tol,1+tol,N))
    Z*=rng.uniform(.995,1.005,Z.shape)*np.exp(1j*np.deg2rad(rng.uniform(-.5,.5,Z.shape)))
    Z+=.001*(rng.normal(size=Z.shape)+1j*rng.normal(size=Z.shape))
    return np.bincount(diagnose(abs(reflected(Z))),minlength=4)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, help="New directory for both CSV files")
    folder = parser.parse_args().out
    if folder is None:
        folder = Path(tempfile.mkdtemp(prefix='wall-study-', dir='.'))
    else:
        folder.mkdir(parents=True, exist_ok=False)
    print("Results in",folder)
    target=np.array([float(mp.im(mp.zetazero(i)))/2 for i in range(1,7)])
    print("Reference frequencies in kHz",target)
    with (folder/'three_walls.csv').open('w',newline='') as f:
        w=csv.writer(f, lineterminator='\n')
        w.writerow(['q','radius','H','nx','ny','frequency_hz','decay','nearest_zeta_error_hz'])
        for nx,ny in [(12,48),(18,64),(24,75)]:
            for q in (1,2,3):
                radius=q**(-.5)
                p=parts(Model(radius,6,nx,ny),29,8,1e-11)
                z=selected(p)
                diff=1000*abs(z.imag[:,None]-target[None,:])
                matched=diff.argmin(axis=0)
                assert len(set(matched))==6
                others=np.delete(z,matched)
                print(f"order {nx} x {ny}, q={q}, worst of six {diff.min(axis=0).max():.6g} Hz, "
                      f"other selected tones (kHz) {others.imag.round(6)}")
                for a,d in zip(z,diff.min(axis=1)):
                    w.writerow([q,radius,6,nx,ny,1000*a.imag,-a.real,d])
    # Compact layouts use a different truncation. They do not reproduce all six.
    rng=np.random.default_rng(63902)
    with (folder/'two_probes.csv').open('w',newline='') as f:
        w=csv.writer(f, lineterminator='\n')
        w.writerow(['q','radius_factor','radius','branch_count','ideal_abs_at_2859.6',
                    'ideal_abs_at_4532.4','tolerance','reject','label1','label2','label3'])
        for q,fac in [(1,1),(2,1),(3,1),(2.5,1)]+[(q,f) for q in (1,2,3) for f in (.99,1.01)]:
            r=fac*q**(-.5)
            p=parts(Model(r,3.6,17,38),11.5,4,1e-8)
            v=abs(reflected(impedance(p,1.)))
            print(f"q={q} radius factor {fac:g}, {len(p[0])} branches, ideal |reflection| {v}")
            for tol in [.001,.01,.05]:
                counts=sweep(p,rng,tol)
                w.writerow([q,fac,r,len(p[0]),*v,tol,*counts])
                print(tol,'[unclassified, first, second, third]',counts)
    print('Exploratory simulation. These cutoffs were chosen after inspecting nominal values.')
    print('Near-radius controls test specificity. Geometry is not uniquely identified.')
if __name__=='__main__':
    main()
