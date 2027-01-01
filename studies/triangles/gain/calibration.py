"""Reproducible diagonal gain experiment for four triangular waves."""
import argparse
import csv
from math import acosh, atanh, cosh, isqrt, sqrt, tanh
from pathlib import Path
import numpy as np
from scipy.fft import irfft, rfft, next_fast_len

ROOT=Path(__file__).resolve().parent
START,STOP=78001,999999
EPS=0.0075

def tolerance(N,m):
    t=sqrt(N)/(2*(N+1)+sqrt(N))
    return tanh(atanh(1/cosh(acosh(1/t)/m))/4)

def calibration(e):
    a,b=(1-e)**4,(1+e)**4
    return (a+b)/2,(b-a)/(a+b)

def labels():
    p=np.ones(STOP+1,dtype=bool)
    p[:2]=False
    for f in range(2,isqrt(STOP)+1):
        if p[f]:
            p[f*f::f]=False
    # Independent exact divisor sums via geometric sums for each prime.
    s=np.ones(STOP+1,dtype=np.int64)
    for f in np.flatnonzero(p):
        power=1
        while power*f<=STOP:
            prev=(power*f-1)//(f-1)
            power*=f
            s[power::power]//=prev
            s[power::power]*=prev+power
    return p,s

def cases(T):
    k=np.arange(len(T))
    yield 'common_high',np.ones(len(T))
    yield 'common_low',-np.ones(len(T))
    yield 'alternating',1-2*(k%2)
    yield 'uniform',np.random.default_rng(1420).uniform(-1,1,len(T))
    yield 'loss',-T/T[-1]
    yield 'ripple',np.cos(2*np.pi*k/17)
    yield 'random_sign',np.random.default_rng(35).choice([-1,1],size=len(T))

def experiment():
    T=np.arange(isqrt(STOP)+2)
    T=T*(T+1)//2
    T=T[T<=(STOP-1)//2]
    M=next_fast_len(4*int(T[-1])+1,real=True)
    n=np.arange(START,STOP+1,2)
    def lines(amps):
        modes=np.zeros(M)
        modes[T]=amps
        return irfft(rfft(modes)**4,n=M)[(n-1)//2]
    mu,r=calibration(EPS)
    E=r*r/(2-r*r)
    print(f'Modes {len(T)}, transform {M}, two-pass bound {E:.10f}')
    assert E<tolerance_threshold(STOP)
    threshold=n+1+np.sqrt(n)/2
    saved=[]
    for name,shape in cases(T):
        h=1+EPS*shape
        x=lines(h)
        y=lines(h*h)
        drift=lines(h*(2-h))
        pair=lambda z:(2*x/mu-z/mu**2)/(1-r*r/2)
        for method,d in [('raw',x),('dc',x/h[0]**4),('one',x/mu),('fixed_pair',2*x-y),
                         ('two',pair(y)),('reversed_error',pair(drift))]:
            saved.append((name,method,d,d<threshold))
    p,s=labels()
    truth=p[n]
    print(len(n),sum(truth))
    assert np.array_equal(s[n]==n+1,truth)
    rows=[]
    for name,method,d,pred in saved:
        fp=int(np.sum(pred & ~truth))
        fn=int(np.sum(~pred & truth))
        error=np.max(abs(d/s[n]-1))
        if method=='two':
            assert error<E+1e-8 and fp+fn==0
        rows.append(dict(case=name,method=method,false_positive=fp,missed=fn,
                         errors=fp+fn,max_relative=f'{error:.8f}'))
        print(name,method,fp+fn,f'{error:.8f}')
    return rows

def tolerance_threshold(n):
    return np.sqrt(n)/(2*(n+1)+np.sqrt(n))

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check',action='store_true')
    args=parser.parse_args()
    for m in range(1,5):
        print(m,tolerance(1000000,m))
    out=experiment()
    if args.check:
        with (ROOT/'results.csv').open() as f:
            old=list(csv.DictReader(f))
        assert len(out)==len(old)
        for row,ref in zip(out,old):
            assert all(str(row[k])==ref[k] for k in row if k!='max_relative')
            assert abs(float(row['max_relative'])-float(ref['max_relative']))<3e-8
    else:
        with (ROOT/'results.csv').open('w') as f:
            writer=csv.DictWriter(f,fieldnames=out[0].keys(),lineterminator='\n')
            writer.writeheader()
            writer.writerows(out)
