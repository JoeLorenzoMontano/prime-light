"""Forward model only. No sign tables, reference zeros, prime labels or mirrored samples."""
import os
for key in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):
    os.environ[key]='1'
from pathlib import Path
import numpy as np
from scipy import fft,optimize
import csv
ROOT=Path(__file__).resolve().parent
PI=np.pi
ALPHA=PI/4-.00225
def save(name,rows):
    with (ROOT/(name+'.csv')).open('w',newline='') as f:
        z=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
        z.writeheader();z.writerows(rows)

def measure(u,theta,alpha=ALPHA,speed=1.,cells=0,order=2):
    # Solve the periodic pulse model on both sides of the log-time origin.
    tau=speed*np.exp(2*u)
    A=np.cos(2*alpha);B=np.sin(2*alpha)
    out=np.zeros(len(u),complex)
    for l in range(0,len(u),128):
        r=slice(l,l+128)
        top=int(np.ceil(np.sqrt(50/(A*tau[l]))))
        if cells:top=min(int(np.ceil(top*PI/2)),cells//2)
        n=np.arange(1,top+1)
        if cells:
            # Normal modes of standard periodic second/fourth-order finite differences.
            x=np.sin(n*(PI/cells))**2
            lam=(cells/PI)**2*x*(1+x/3 if order==4 else 1)
        else:lam=n**2
        weight=2*np.cos(n*theta)
        if cells and 2*top==cells:weight[-1]*=.5
        out[r]=np.exp((-A-1j*B)*tau[r,None]*lam)@weight
    return out

def record(q=2,k=None,theta=None,speed=1.,h0=.00032,alpha=ALPHA,cells=0,order=2):
    if k is None:k=float(q)
    if theta is None:theta=2*PI/q
    lag=round(np.log(k)/h0)
    h=np.log(k)/lag
    u=h*np.arange(-int(np.ceil(5.15/h)),int(np.ceil(5.25/h))+lag+1)
    y=measure(u,theta,alpha,speed,cells,order)
    return u,y,lag

def difference(rec):
    u,y,lag=rec
    return u[:-lag],y[:-lag]-y[lag:]

def mirror(u,f):
    # Estimate a power-law weighting and center from the full data. Maximize normalized
    # overlap with a shifted conjugate reflection. The best global phase is free.
    h=u[1]-u[0]
    L=fft.next_fast_len(2*len(f))
    spec=fft.fft(f,L)**2
    conv=fft.ifft(spec)
    pos=np.arange(2*len(f)-1)
    centers=u[0]+pos*h/2
    scale=np.arange(-.3,1.301,.025)
    energy=abs(f)**2
    def den(s):return np.exp(2*s*u)@energy
    def best(s):
        v=abs(conv[pos])*np.exp(2*s*centers)/den(s)
        i=np.argmax(v)
        return v[i],centers[i]
    _,c0,s0=max((*best(s),s) for s in scale)
    # At the joint optimum, c is the weighted log-time centroid.
    def exponent(c):
        def deriv(s):
            w=energy*np.exp(2*s*u)
            return w@(u-c)
        if deriv(-.3)>0:return -.3
        if deriv(1.3)<0:return 1.3
        return optimize.brentq(deriv,-.3,1.3,xtol=1e-14)
    fr=2j*PI*fft.fftfreq(L)
    offset=2*(c0-u[0])/h
    ph=spec*np.exp(fr*round(offset))/L
    def val(x):
        c=c0+x*h/2
        s=exponent(c)
        angle=np.exp(fr*x)*ph
        z=sum_complex(angle)
        dz=sum_complex(angle*fr)
        return abs(z)*np.exp(2*s*c)/den(s),s,(dz/z).real+s*h
    def sum_complex(v):return np.sum(v)
    x=optimize.brentq(lambda a:val(a)[2],-1.5,1.5,xtol=2.e-12)
    fit,s,_=val(x)
    return s,c0+x*h/2,fit
