"""Recover SISO port residues for a frozen open-guide geometry."""
import os
for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ[k]='1'
import numpy as np
import scipy.linalg as la
import json,importlib.util,sys,csv
from pathlib import Path
sys.dont_write_bytecode=True
HERE=Path(__file__).resolve().parent
ROOT=HERE.parent
spec=importlib.util.spec_from_file_location('waveguide', ROOT/'wave.py')
wave=importlib.util.module_from_spec(spec)
spec.loader.exec_module(wave)

def residues(c,settings):
    L,d=wave.spectrum(c,settings,return_state=True)
    n=len(d); b=np.r_[np.zeros(n),d]
    z,left,right=la.eig(L,left=True,right=True)
    dots=(left.conj()*right).sum(axis=0)
    r=(b@right)*(left.conj().T@b)/dots
    perm=np.argsort(z.imag)
    return z[perm],r[perm],L,b

THRESH=.001
GATE=10.
GRIDS=[('high', (9.,18,68,43,10),31.),
       ('wide', (12.,23,100,66,14),51.),
       ('wider', (13.,28,118,75,16),51.)]

def reference(z):
    """Prior classification, used only to score the new tests."""
    return (-z.real>.6)&(-z.real<1.5)

def relative(z,r,t):
    # A single complex term of the causal impulse response after t time units.
    mag=np.abs(r)*np.exp(t*z.real)
    return mag/mag.max()

def dynamics_check(z,r,L,b):
    """Full (unfiltered, both signs, including real poles) impulse checks."""
    n=len(b)//2
    e=-np.diag(L[n:,:n])
    d=b[n:]
    osc=(z.imag>5)&(z.imag<31)&(-z.real<1.5)
    zz=z[osc,None]
    # H(s) = G(s)/(1+G(s)), G = sum d_k^2 s/(s^2+s+e_k)
    # gives a separate residue check at simple, well-resolved poles.
    derivative=((d*d)*(e-zz**2)/(zz**2+zz+e)**2).sum(axis=1)
    mismatch=max(abs(r[osc]+1/derivative))
    errs=[]
    for t in (0.,GATE,GATE+.125,GATE+.5):
        direct=b@la.expm(t*L)@b if t else b@b
        modal=np.sum(r*np.exp(z*t))
        errs.append(abs(direct-modal))
    print('Residue vs derivative max abs discrepancy',mismatch,
          'impulse reconstruction abs errors (0,10,10.125,10.5)',errs,flush=True)
    return mismatch,errs

def evaluate(name,settings,upper,params):
    z,r,L,b=residues(params['heights'],settings)
    scale=params['scale']
    print(name,settings,'state dimension',len(z),flush=True)
    discrepancy,impulse=dynamics_check(z,r,L,b)
    rows=[];summary=[]
    for hi in sorted(set([31.,upper])):
        take=(z.imag>5.)&(z.imag<hi)
        p=z[take]; a=r[take]
        prior=reference(p)
        raw=relative(p,a,0.)
        delayed=relative(p,a,GATE)
        slow=(-p.real<1.5)
        slowrel=np.abs(a)/np.abs(a[slow]).max()
        for t in [0,6,7,8,9,10,11,12,15]:
            rel=relative(p,a,t)
            keep=rel>=THRESH
            row=(name,hi,t,len(p),sum(prior),sum(~slow),sum(keep),
                 sum(keep&prior),sum(keep&~slow),sum(keep&slow&~prior),
                 min(rel[prior]),max(rel[~prior]))
            summary.append(row)
            if t in (0,10):
                print(row,flush=True)
        print('slow only raw range weak max / strong min',max(slowrel[slow&~prior]),min(slowrel[prior]),flush=True)
        for j,(pole,res) in enumerate(zip(p,a)):
            rows.append((name,hi,j+1,pole.imag,pole.imag*scale,-pole.real,
                         res.real,res.imag,abs(res),raw[j],int(raw[j]>=THRESH),
                         abs(res)*np.exp(GATE*pole.real),delayed[j],int(delayed[j]>=THRESH),int(prior[j])))
    return rows,summary

def save(filename,header,rows):
    with (HERE/filename).open('w',newline='') as f:
        w=csv.writer(f)
        w.writerow(header.split(','))
        w.writerows(rows)

def main():
    winner=json.loads((ROOT/'results'/'locked.json').read_text())[0]
    params=winner['stages'][-1]
    print('Frozen winner',winner['seed'],params,flush=True)
    rows=[]; summary=[]
    for grid in GRIDS:
        a,b=evaluate(*grid,params)
        rows.extend(a); summary.extend(b)
        save('residues.csv','grid,upper,index,imag,frequency_hz,decay,residue_real,residue_imag,residue_abs,relative_raw,keep_raw,abs_at_10,relative_at_10,keep_at_10,prior_decay_selection',rows)
        save('sensitivity.csv','grid,upper,time,poles,prior_count,fast_count,kept,prior_kept,fast_kept,weak_kept,prior_min_relative,other_max_relative',summary)
if __name__=='__main__': main()
