"""Even modular billiard. Fourier pullback with independent incoming and outgoing waves."""
import os
for name in ('MKL_NUM_THREADS','OPENBLAS_NUM_THREADS','OMP_NUM_THREADS'):os.environ[name]='1'
import numpy as np
from scipy.fft import fft
from pathlib import Path
import time,sys
HERE=Path(__file__).resolve().parent
TAU=2*np.pi

def kgrid(z,nk,dk,tilt,size,a):
    """K_{a+ik}(z), scaled by exp(k*(pi/2-tilt)). Common factors cancel."""
    h=TAU/(size*dk)
    v=np.fft.fftfreq(size,d=1/(size*h))+1j*(np.pi/2-tilt)
    f=np.exp(-z[:,None]*np.cosh(v)+a*v)
    c=fft(f,overwrite_x=True)
    return np.column_stack((c[:,0],c[:,-1:-nk:-1]))*(h/2)

def fold(z,w):
    z=z.copy()
    for _ in range(50):
        z-=w*np.floor(z.real/w+.5)
        hit=abs(z)<1.-2.e-14
        if not np.any(hit):return z
        z[hit]=-1/z[hit]
    raise RuntimeError('pullback failed')

def solve(a=.25,limit=400,step=.0625,y0=.77,w=1.,Q=None,tilt=None,sz=None,margin=4.8):
    start=time.time()
    dk=step/2
    k=np.arange(int(round(limit/step))+1)*dk
    assert abs(k[-1]*2-limit)<1e-6
    orders=np.ceil((k+margin*(k+1)**(1/3)+4)*w/(TAU*y0)).astype(int)
    N=orders.max()
    if Q is None:Q=int(1.8*N+27)
    if tilt is None:tilt=min(.09,8./k[-1])
    if sz is None:sz=2**int(np.ceil(np.log2((k[-1]+33/tilt)/dk)))
    z=fold((np.arange(Q)+.5)*w/(2*Q)+1j*y0,w)
    assert min(z.imag)>y0
    ys=np.r_[y0,z.imag]
    order=np.arange(1,N+1)
    print('a, N, Q, tilt, fft, max k', a,N,Q,tilt,sz,k[-1],flush=True)
    arg=TAU*ys[:,None]*order/w
    tab=np.empty((arg.size,len(k)),complex)
    for j in range(0,arg.size,64):
        tab[j:j+64]=kgrid(arg.ravel()[j:j+64],len(k),dk,tilt,sz,a)
    B=tab.T.reshape(len(k),Q+1,N)
    factors=np.sqrt(ys[1:,None])*np.cos(TAU*z.real[:,None]*order/w)
    proj=np.cos(np.pi*(np.arange(Q)+.5)[None,:]*np.arange(N+1)[:,None]/Q)*(2./Q)
    proj[0]/=2.
    print('transforms',round(time.time()-start,2),flush=True)
    ret=np.empty(len(k),complex)
    for j,(f,m) in enumerate(zip(B,orders)):
        s=.5+a+1j*k[j]
        powers=np.array([s,1-s])
        rhs=proj[:m+1]@(ys[1:,None]**powers)
        rhs[0]-=y0**powers
        mat=proj[:m+1]@(f[1:,:m]*factors[:,:m])
        mat[1:][np.diag_indices(m)]-=np.sqrt(y0)*f[0,:m]
        r=rhs[0]-mat[0]@np.linalg.solve(mat[1:],rhs[1:])
        ret[j]=-r[0]/r[1]
    print('total seconds',round(time.time()-start,2),flush=True)
    return 2*k,ret

RUNS={
 'direct':dict(limit=400,step=.0625),
 'refined':dict(limit=400,step=.05,y0=.803,tilt=.047,margin=5.7,Q=137),
 'plain':dict(limit=400,step=.125,a=0),
 'below':dict(limit=400,step=.0625,a=.18),
 'above':dict(limit=400,step=.0625,a=.34),
 'angle45':dict(limit=160,step=.0625,w=2*np.cos(np.pi/4),y0=.646),
 'angle36':dict(limit=160,step=.0625,w=2*np.cos(np.pi/5),y0=.532)
}
def save(tag):
    t,r=solve(**RUNS[tag])
    np.savetxt(HERE/(tag+'.csv'),np.column_stack((t,r.real,r.imag)),delimiter=',',comments='',header='t,real,imag',fmt=['%.8f','%.16g','%.16g'])
if __name__=='__main__':
    for tag in sys.argv[1:] or RUNS:save(tag)
