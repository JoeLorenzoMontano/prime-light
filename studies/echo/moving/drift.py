"""One coherent detector on a drifting ring. Numerical and exact finite-band checks."""
import csv
import math
import os
from pathlib import Path
import sys

for name in ('OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS', 'OMP_NUM_THREADS'):
    os.environ[name]='1'
import numpy as np

ROOT = Path(__file__).resolve().parent


def setup(k, case):
    """Signed harmonics, number of temporal samples, aperture, drift and nominal bins."""
    n=np.arange(-k,k+1)
    size=1<<(len(n)-1).bit_length()
    if case=='slow':
        period=4*np.pi
        drift=.5
        bins=2*n*n+n
    elif case=='fast':
        period=np.pi
        drift=2*k+1
        bins=n*(n+drift)//2
    else:
        raise ValueError(case)
    assert len(np.unique(bins%size))==len(n)
    return n,size,period,drift,bins


def trial(k, case):
    n,size,period,drift,bins=setup(k,case)
    rng=np.random.default_rng(62000+k)
    coef=(rng.standard_normal(len(n))+1j*rng.standard_normal(len(n)))/np.sqrt(2)
    omega=n*n+drift*n
    times=np.arange(2*size)*period/size
    # Generate the waveform using the actual frequencies, before taking residues.
    record=np.exp(-1j*np.outer(times,omega))@coef
    x=record[:size]
    extract=lambda u:np.fft.ifft(u)[bins%size]
    rel=lambda actual,expected:np.linalg.norm(actual-expected)/np.linalg.norm(expected)
    j=np.arange(2*size)
    carrier=np.exp(-1j*np.pi*j/(2*size))
    y=(carrier*record).real
    restored=np.conjugate(carrier[:size])*(y[:size]+1j*y[size:])
    est=extract(x)
    angular=2*np.pi*np.arange(60)/60
    spatial=np.exp(1j*np.outer(angular,n))
    value_error=rel(spatial@est,spatial@coef)
    slope_error=rel(spatial@(1j*n*est),spatial@(1j*n*coef))
    assert max(rel(est,coef),rel(extract(restored),coef),value_error,slope_error)<1e-7
    baseline=dict(K=k,design=case,samples=size,band=2*k+1,period_over_pi=period/np.pi,
                  drift=drift,occupied_bins=len(set(bins%size)),zero_drift_bins=len(set((n*n)%size)),
                  field_error=rel(est,coef),scalar_error=rel(extract(restored),coef),
                  value_60_error=value_error,slope_60_error=slope_error)
    def row(model,param,z):
        recovered=extract(z)
        return dict(K=k,design=case,model=model,parameter=param,
                    relative_error=rel(recovered,coef),
                    relative_slope_error=rel(spatial@(1j*n*recovered),spatial@(1j*n*coef)))
    tests=[]
    for e in (1e-7,1e-6,1e-5):
        delta=e*period/size*rng.standard_normal(size)
        z=np.exp(-1j*np.outer(times[:size]+delta,omega))@coef
        tests.append(row('timing_rms_over_spacing',e,z))
    for e in (1e-9,1e-8,1e-7):
        z=np.exp(-1j*np.outer(times[:size],omega+e*n*n))@coef
        tests.append(row('quadratic_relative_offset',e,z))
    for e in (1e-5,1e-4,1e-3):
        # Rectangular exposure of length e times the sample spacing, centered on each sample.
        gain=np.sinc(omega*e*period/(2*np.pi*size))
        tests.append(row('exposure_over_spacing',e,np.exp(-1j*np.outer(times[:size],omega))@(coef*gain)))
    for e in (1e-8,1e-6,math.tan(.0045)):
        z=np.exp(-np.outer(times[:size],1j*omega+e*n*n))@coef
        tests.append(row('decay_over_dispersion',e,z))
    return baseline,tests


def exact():
    for m in range(1,16):
        N=2**m
        j=np.arange(N,dtype=np.int64)
        assert len(np.unique((2*j*j+j)%N))==N
        assert len(np.unique((j*(j+1)//2)%N))==N


def main():
    exact()
    raw=[];controls=[]
    for K in [309,488]:
        for case in ['slow','fast']:
            row,tests=trial(K,case)
            raw.append(row);controls.extend(tests)
    for name,rows in [('probe.csv',raw),('stress.csv',controls)]:
        if '--check' in sys.argv:
            with (ROOT/name).open() as f:ref=list(csv.DictReader(f))
            for a,b in zip(rows,ref,strict=True):
                for k,v in a.items():
                    if isinstance(v,str):assert v==b[k]
                    else:assert np.isclose(v,float(b[k]),atol=1e-8,rtol=1e-6)
        else:
            with (ROOT/name).open('w',newline='') as f:
                w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
                w.writeheader();w.writerows(rows)
    print('Verified 15 sizes, four signals and 48 controls.')

if __name__=='__main__':main()
