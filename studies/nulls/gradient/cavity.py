"""Prime Light scalar chamber generator. No target spectrum is read here.
Based on the matching Galerkin solver in the hyperbolic guide study.
"""
from functools import lru_cache
import numpy as np
from numpy.polynomial.legendre import leggauss, legvander
from scipy.linalg import eigh, eigvals


def basis(u, n, vertical=False):
    v = legvander(2*u-1, n)
    d = np.zeros_like(v)
    for j in range(1, n+1):
        d[:,j] = (4*j-2)*v[:,j-1] + (d[:,j-2] if j >= 2 else 0)
    if vertical:
        v[:,1:] -= v[:,:-1].copy()
        d[:,1:] -= d[:,:-1].copy()
    return v,d


def outer(a,b):
    return (a[:,:,None]*b[:,None,:]).reshape(len(a),-1)


@lru_cache(maxsize=2)
def stencil(nx,ny):
    x,wx = leggauss(2*nx+6)
    h,wh = leggauss(ny+9)
    u = (x+1)/2
    h = (h+1)/2
    A,B = basis(u,nx)
    B *= 2
    C,D = basis(h,ny,True)
    # At h=1 only the constant horizontal term has nonzero trace.
    keep = np.arange((nx+1)*(ny+1))
    keep = keep[(keep==0)|(keep%(ny+1)!=0)]
    return (u,h[None,:],wx[:,None]*wh[None,:]/8,
            outer(A,A).T,outer(B,A).T,outer(B,B).T,
            outer(C,C),outer(C,D),outer(D,D),np.ix_(keep,keep))


def pencil(H,nx,ny,delta):
    u,h,w,aa,ba,bb,cc,cd,dd,idx = stencil(nx,ny)
    b = np.sqrt(1-u**2/4)[:,None]
    slope = -u[:,None]/(2*b)
    # A curved reference floor plus a small bending that leaves both ends fixed.
    slope += 2*delta*np.pi*np.sin(2*np.pi*u)[:,None]
    b += delta*np.sin(np.pi*u[:,None])**2
    ell = np.log(H/b)
    y = b*np.exp(ell*h)
    t = -(1-h)*slope/(b*ell)
    jac = w*y*ell

    def pair(v,w,q):
        return ((v@q)@w).reshape(nx+1,nx+1,ny+1,ny+1).transpose(0,2,1,3).reshape((nx+1)*(ny+1),-1)[idx]

    k = pair(ba,cd,jac*t)
    k = k+k.T+pair(bb,cc,jac)+pair(aa,dd,jac*(t*t+1/(y*ell)**2))
    m = pair(aa,cc,jac/y**2)
    return k,m


def poles(e,w,damping=1.):
    n = len(e)
    v = np.sqrt(w)
    L = np.zeros((2*n,2*n))
    L[:n,n:] = np.eye(n)
    L[n:,:n] = -np.diag(e)
    L[n:,n:] = -damping*np.eye(n)-np.outer(v,v)
    z = eigvals(L,overwrite_a=True,check_finite=False)
    return z[z.imag.argsort()]


def closed(nx,ny,delta=0.,H=13.):
    k,m=pencil(H,nx,ny,delta)
    lam,F=eigh(m,k+m,driver='gvd',check_finite=False)
    lam=lam[::-1]
    assert np.all(lam>0)
    e=1/lam-1
    e[0]=0.
    w=F[0,::-1]**2/lam*(.5/H)
    return e,w

def compress(e,w,edge=52.,order=10,cut=1.e-12,shifted=True):
    """Drop tiny subcutoff weights. Handle the tail by positive quadrature."""
    high=e>edge**2
    keep=(~high)&(w>=cut)
    if order==0:return e[keep],w[keep]
    # Balance the ends of the band in reciprocal energy.
    a=edge**2
    shift=a-np.sqrt((a-5**2)*(a-51**2)) if shifted else 0.
    x=1/(e[high]-shift)
    v=w[high]*x
    T=np.polynomial.chebyshev.chebvander(2*x*(a-shift)-1,order-1)
    Q=np.linalg.qr(T*np.sqrt(v)[:,None])[0]
    l,V=np.linalg.eigh(Q.T@(x[:,None]*Q))
    return np.r_[e[keep],(1/l+shift)[::-1]],np.r_[w[keep],((np.sqrt(v)@Q@V)**2/l)[::-1]]

def F(z,e,w):
    z=np.asarray(z,dtype=complex)
    return 1+np.sum(w*z[...,None]/(e+(z*(z+1))[...,None]),axis=-1)

def selected(e,w):
    v=poles(e,w)
    return v[(v.imag>5)&(v.imag<51)&(-v.real>.6)&(-v.real<1.5)]

def tones(e,w):
    return selected(e,w).imag*1000
