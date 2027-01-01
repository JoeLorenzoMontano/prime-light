"""Locate deep minima of the complex return on a real frequency sweep. No targets."""
from chamber import HERE,RUNS,np
from scipy.interpolate import BarycentricInterpolator
from scipy.optimize import minimize_scalar
from scipy.signal import find_peaks
from math import comb
import csv
CUT=1.e-7
def save(name,rows):
    with (HERE/(name+'.csv')).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
        w.writeheader();w.writerows(rows)

def data(tag):
    t,c,d=np.loadtxt(HERE/(tag+'.csv'),delimiter=',',skiprows=1).T
    return t,c+1j*d

def minima(t,z,n=18):
    """Refine complex amplitudes at all candidate minima on a grid 8x denser."""
    step=t[1]-t[0]
    x=np.arange(n)-n//2+1
    weights=np.array([(-1)**j*comb(n-1,j) for j in range(n)],dtype=float)
    idx=np.arange(n//2,len(t)-n//2)  # Exact support of the centered stencil
    cells=z[idx[:,None]+x]
    offsets=np.arange(8)/8
    basis=BarycentricInterpolator(x,np.eye(n),wi=weights)
    samples=(cells@basis(offsets).T).ravel()
    dips=find_peaks(-abs(samples))[0]
    out=[]
    for j in dips:
        cell,unit=divmod(int(j),8)
        t0=t[idx[cell]]
        interp=BarycentricInterpolator(x,cells[cell],wi=weights)
        def f(h):return abs(interp(h).item())**2
        o=unit/8
        delta=minimize_scalar(lambda h:f(o+h),method='bounded',bounds=(-.14,.14),options={'xatol':1e-13}).x
        v=o+delta
        # One Gauss-Newton polish on the real parameter.
        for _ in range(2):
            d=interp.derivative(v).item()
            if abs(d)<1e-12:break
            v-=np.clip((interp(v).item()/d).real,-.01,.01)
        freq=t0+v*step
        if 10<freq<t[-1]-2:
            z0=interp(v).item()
            out.append(dict(t=freq,amplitude=abs(z0),real=z0.real,imag=z0.imag,
                     slope=abs(interp.derivative(v).item())/step,deep=int(abs(z0)<CUT)))
    return out

def run():
    stats=[]
    for tag,par in RUNS.items():
        path=HERE/(tag+'.csv')
        if not path.exists():continue
        t,z=data(tag)
        m=(t>=10)&(t<=t[-1]-2)
        if tag=='plain':
            # Every magnitude should be one. Disregard roundoff ripples.
            assert max(abs(abs(z[m])-1))<1e-6
            v=[]
        else:
            v=minima(t,z)
            save(tag+'_minima',v)
        row=dict(sweep=tag,shift=par.get('a',.25),limit=t[-1]-2,minima=len(v),deep=sum(q['deep'] for q in v),
            min_return=min([q['amplitude'] for q in v] or abs(z[m])),max_return=max(abs(z[m])))
        print(row,flush=True);stats.append(row)
    if not stats:raise FileNotFoundError('Run chamber.py first')
    save('scans',stats)
if __name__=='__main__':run()
