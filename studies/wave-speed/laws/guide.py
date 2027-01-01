"""Scalar open guide. No reference spectrum is used in this module.

K and M are weak-form stiffness and mass on a tensor basis. We use a common
outlet degree of freedom. Mode reduction follows Prime Light's network.py.
"""
from functools import lru_cache
from math import comb
import numpy as np
from numpy.polynomial.legendre import leggauss,legvander
from scipy.linalg import eigh,eigvals

def poly(u,n):
    return np.stack([comb(n,i)*u**i*(1-u)**(n-i) for i in range(n+1)],axis=-1)

def shape(u,c):
    """Height and derivative with respect to x (u = 2x). None is a diagnostic only."""
    if c is None:
        b=np.sqrt(1-.25*u*u)
        return b,-.5*u/b
    c=np.asarray(c); n=len(c)-1
    return poly(u,n)@c, 2*n*(poly(u,n-1)@np.diff(c))

def leg(u,n,vertical=False):
    v=legvander(2*u-1,n)
    d=np.zeros_like(v)
    for j in range(1,n+1):
        d[:,j]=(4*j-2)*v[:,j-1]+(d[:,j-2] if j>=2 else 0)
    if vertical:
        v[:,1:]-=v[:,:-1].copy()
        d[:,1:]-=d[:,:-1].copy()
    return v,d

def prod(a,b):
    return (a[:,:,None]*b[:,None,:]).reshape(len(a),-1)

@lru_cache(maxsize=10)
def stencil(nx,ny):
    x,wx=leggauss(2*nx+6); u=(x+1)/2
    v,wv=leggauss(ny+9); h=(v+1)/2
    A,B=leg(u,nx); B*=2
    C,D=leg(h,ny,True)
    # Only the constant in x is free at the top, where vertical basis >0 vanishes.
    keep=np.arange((nx+1)*(ny+1)); keep=keep[(keep==0)|(keep%(ny+1)!=0)]
    return (u,h[None,:],wx[:,None]*wv[None,:]/8,
            prod(A,A).T,prod(B,A).T,prod(B,B).T,prod(C,C),prod(C,D),prod(D,D),np.ix_(keep,keep))

def velocity(y,law):
    p,q,r=law
    t=np.log(y)
    return np.exp(t*(p+t*(q+t*r)))

def pencil(c,H,nx,ny,law=(1.,0.,0.)):
    u,h,w,aa,ba,bb,cc,cd,dd,idx=stencil(nx,ny)
    b,slope=shape(u,c)
    b=b[:,None]; l=np.log(H/b)
    y=b*np.exp(l*h)
    t=-(1-h)*slope[:,None]/(b*l)
    jac=w*y*l
    def pair(a,b,q):
        return ((a@q)@b).reshape(nx+1,nx+1,ny+1,ny+1).transpose(0,2,1,3).reshape((nx+1)*(ny+1),-1)[idx]
    k=pair(ba,cd,jac*t)
    k=k+k.T+pair(bb,cc,jac)+pair(aa,dd,jac*(t*t+1/(y*l)**2))
    m=pair(aa,cc,jac/velocity(y,law)**2)
    return k,m

def spectrum(c,settings,law=(1.,0.,0.),*,return_state=False,reciprocal=False):
    """Return sorted poles or, with return_state=True, the system matrix and outlet vector."""
    H,nx,ny,edge,order=settings
    k,m=pencil(c,H,nx,ny,law)
    if reciprocal:
        # Reciprocal eigenvalues 1/(1+e) retain accuracy at the bottom of a wide spectrum.
        lam,F=eigh(m,k+m,driver='gvd',check_finite=False)
        lam=lam[::-1]
        assert np.all(lam>0.)
        e=1./lam-1.
        v=F[:,::-1]/np.sqrt(lam)[None,:]
    else:
        e,v=eigh(k,m,driver='gvd',overwrite_a=True,overwrite_b=True,check_finite=False)
    e[0]=0
    w=v[0]**2*(.5/velocity(H,law))
    # Replace only the high tail by positive quadrature weights.
    if order:
        high=e>edge*edge
        x=1/e[high];a=w[high]*x
        P=np.polynomial.chebyshev.chebvander(2*x*edge**2-1,order-1)
        Q=np.linalg.qr(P*np.sqrt(a)[:,None])[0]
        lam,V=np.linalg.eigh(Q.T@(x[:,None]*Q))
        w=np.r_[w[~high],(np.sqrt(a)@Q@V)**2/lam]
        e=np.r_[e[~high],1/lam]
    n=len(e)
    # Closed basis mass normalized, velocity loss + rank-one radiation load.
    d=np.sqrt(w)
    L=np.zeros((2*n,2*n))
    L[:n,n:]=np.eye(n);L[n:,:n]=-np.diag(e);L[n:,n:]=-np.eye(n)-np.outer(d,d)
    if return_state:
        return L,d
    z=eigvals(L,overwrite_a=True,check_finite=False)
    return z[z.imag.argsort()]

def select(z,lower=.6,upper=1.5):
    return z[(z.imag>5)&(-z.real>lower)&(-z.real<upper)]
