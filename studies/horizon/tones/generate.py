"""Independent reference helper. The Fourier zeros are used for scoring only."""
import numpy as np
from scipy.fft import ifft
from kernel_base import kernel
def frequency_samples(limit=10000,step=.0125,N=2**23,alpha=np.pi/4-.0008,M=108,U=5.2):
    h=2*np.pi/(N*step)
    u=h*np.arange(int(np.ceil(U/h))+1)
    w=np.zeros(N,complex)
    w[:len(u)]=h*kernel(u,alpha,M)
    w[0]=w[0].real/2
    v=ifft(w,overwrite_x=True,workers=1)
    return v[:int(limit/step)+1].real.copy()*N
def find(v,step,degree=9):
    j=np.flatnonzero(np.signbit(v[1:])!=np.signbit(v[:-1]))
    offsets=np.arange(degree+1)-degree//2
    assert j[0]+min(offsets)>=0 and j[-1]+max(offsets)<len(v)
    # Interpolate after shifting the time origin to the individual crossing.
    P=np.vander(offsets-.5,increasing=True)
    B=np.linalg.solve(P,v[j[:,None]+offsets].T)
    lo=np.full(len(j),-.5);hi=lo+1
    for _ in range(41):
        x=(lo+hi)*.5
        side=np.signbit(np.polynomial.polynomial.polyval(x,B,tensor=False))==np.signbit(v[j])
        lo=np.where(side,x,lo);hi=np.where(side,hi,x)
    return (j+.5+(lo+hi)*.5)*step
