"""Exploratory geometry + known Riemann-Siegel readout, no height table. Never snap measured lines to integers."""
import numpy as np
from scipy.special import loggamma
from predict import BASE,array
LO,HI=49000.,59000.
TAU=2*np.pi
def products(peaks):
    # Expand exp(sum B_j exp(-i t u_j)). Each term carries a continuous delay and real weight.
    cap=np.log(np.floor(np.sqrt(HI/TAU))+.5)
    terms=[(0.,1.)]
    for row in peaks:
        src=terms[:]
        u=row['frequency'];c=row['count_weight']
        b=1.
        for m in range(1,int(cap/u)+1):
            b*=c/m
            terms.extend((w+m*u,a*b) for w,a in src if w+m*u<=cap)
    return np.array(sorted(terms)).T
def evaluate(t,lines,correction=True):
    out=[]
    for x in np.array_split(t,1+len(t)//4096):
        theta=loggamma(.25+.5j*x).imag-.5*x*np.log(np.pi)
        r=np.sqrt(x/TAU); N=np.floor(r); p=r-N
        u,a=lines
        z=2*np.sum(np.cos(theta[:,None]-np.outer(x,u))*a*(np.exp(u)<=N[:,None]+.5),axis=1)
        if correction:
            # C0(p) in a stable form near 1/4 and 3/4.
            d=np.minimum(p,1-p)-.25
            c=(.5-d)*np.sinc(2*d*(d-.5))/np.sinc(2*d)
            z+=np.where(N%2==1,1,-1)*c/np.sqrt(r)
        out.append(z)
    return np.concatenate(out)
def roots(lines,step=.01,correction=True):
    x=np.linspace(LO,HI,int((HI-LO)/step)+1)
    z=evaluate(x,lines,correction)
    j=np.flatnonzero(np.signbit(z[1:])!=np.signbit(z[:-1]))
    a,b=x[j],x[j+1]
    for _ in range(24):
        m=(a+b)/2
        ok=np.signbit(evaluate(m,lines,correction))==np.signbit(z[j])
        a=np.where(ok,m,a);b=np.where(ok,b,m)
    y=(a+b)/2
    # Record jumps where the changing truncation might create a spurious sign change.
    return np.column_stack((y,evaluate(y,lines,correction)))
def run():
    for tag in ['circle_fine_wide','circle_wide','circle_fine_peaks']:
        modes=products(array('../chamber/'+tag+'.csv'))
        np.savetxt(BASE/(tag+'_products.csv'),modes.T,delimiter=',',header='frequency,weight',comments='')
        for dx in ([.01,.005] if tag=='circle_fine_wide' else [.01]):
            out=roots(modes,dx)
            print(tag,dx,'modes',len(modes.T),'crossings',len(out),'residual max',max(abs(out[:,1])),flush=True)
            np.savetxt(BASE/(tag+('_dense' if dx<.01 else '')+'_roots.csv'),out,delimiter=',',header='height,residual',comments='')
if __name__=='__main__':run()
