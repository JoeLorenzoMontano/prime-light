"""Constant-speed, damped, open scalar waveguide. No target frequencies in this solver."""
import os
for key in ('OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS', 'OMP_NUM_THREADS'):
    os.environ[key] = '1'
from functools import lru_cache
from math import comb
import numpy as np
from numpy.polynomial.legendre import legvander, leggauss
from scipy.linalg import eigh, eigvals

TOP = 6.0
WIDTH = 0.5
JOIN = 1.8

def bernstein(u, n):
    return np.stack([comb(n,i)*u**i*(1-u)**(n-i) for i in range(n+1)], axis=-1)

def basis(x, n):
    v = legvander(x, n)
    d = np.zeros_like(v)
    for i in range(1,n+1):
        d[:,i] = (4*i-2)*v[:,i-1] + (d[:,i-2] if i>1 else 0)
    return v,d  # derivatives on unit interval

def gram(x,w,y):
    return x.T @ (w[:,None]*y)

@lru_cache(maxsize=8)
def stencil(nx,ny):
    x,wx = leggauss(2*nx+8)
    h,wh = leggauss(ny+5)
    p,a = basis(x,nx)
    q,b = basis(h,ny)
    a /= WIDTH
    for v in (q,b):
        v[:,1:] -= v[:,:-1].copy()  # q_j(1)=0 for j>0
    w = wh/2
    hbar = (1-h)/2
    keep = np.arange((nx+1)*(ny+1))
    keep = keep[(keep==0)|(keep%(ny+1)!=0)]
    u = (x+1)/2
    return (p,a,wx*WIDTH/2,bernstein(u,5),bernstein(u,4)*5/WIDTH,
            gram(q,w,q),gram(q,w*hbar,b),gram(b,w*hbar**2,b),gram(b,w,b),
            np.ix_(keep,keep))

def pencil(c,nx,ny):
    p,a,w,B,dB,qq,qb,hbb,bb,idx = stencil(nx,ny)
    depth = JOIN-B@c
    slope = dB@np.diff(c)
    k = np.kron(gram(a,-w*slope,p),qb)
    k = k+k.T + np.kron(gram(a,w*depth,a),qq)
    k += np.kron(gram(p,w*slope**2/depth,p),hbb) + np.kron(gram(p,w/depth,p),bb)
    m = np.kron(gram(p,w*depth,p),qq)
    # Across the horizontal interface both elements share one P_i per i.
    # A basis polynomial in the upper interval is lifted constantly below.
    top_k,top_m,T,remaining = upper(nx,ny)
    def glue(lo,hi):
        block = lo[np.ix_(remaining,remaining)]
        cross = T.T @ lo[:,remaining]
        return np.block([[hi+T.T@lo@T,cross],[cross.T,block]])
    return glue(k,top_k),glue(m,top_m)

@lru_cache(maxsize=8)
def upper(nx,ny):
    upper_nx = min(nx,4+nx//6)
    upper_ny = 3*ny
    p,a,w,_,_,qq,_,_,bb,idx = stencil(upper_nx,upper_ny)
    k = np.kron(gram(a,w*(TOP-JOIN),a),qq)+np.kron(gram(p,w/(TOP-JOIN),p),bb)
    m = np.kron(gram(p,w*(TOP-JOIN),p),qq)
    trace = np.r_[1.,2*(-1.)**np.arange(1,upper_ny+1)]
    T = np.kron(np.eye(nx+1,upper_nx+1),np.outer(np.eye(ny+1)[0],trace))[:,idx[0].ravel()]
    remaining = np.arange((nx+1)*(ny+1))
    remaining = remaining[remaining%(ny+1)!=0]
    return k[idx],m[idx],T,remaining

def poles(c,nx=7,ny=12,edge=16,order=7):
    k,m = pencil(c,nx,ny)
    e,v = eigh(k,m,driver='gvd',overwrite_a=True,overwrite_b=True,check_finite=False)
    e[0] = 0.
    w = WIDTH*v[0]**2
    if order:
        tail = e>edge**2
        inv = 1/e[tail]
        f = np.sqrt(w[tail]*inv)
        P = np.polynomial.chebyshev.chebvander(2*edge**2*inv-1,order-1)
        Q = np.linalg.qr(f[:,None]*P)[0]
        lam,U = np.linalg.eigh(Q.T@(inv[:,None]*Q))
        w = np.r_[w[~tail], (f@Q@U)**2/lam]
        e = np.r_[e[~tail], 1/lam]
    n = e.size
    A = np.zeros((2*n,2*n))
    A[:n,n:] = np.eye(n)
    A[n:,:n] = -np.diag(e)
    A[n:,n:] = -np.eye(n)-np.outer(np.sqrt(w),np.sqrt(w))
    z = eigvals(A,overwrite_a=True,check_finite=False)
    return z[z.imag.argsort()]

def select(z):
    return z[(z.imag>5.)&(-z.real>.6)&(-z.real<1.5)]

def flat(c,count=40):
    """Solve the exact separated axial characteristic with log-branch index n."""
    depth = TOP-c
    n = np.arange(1,count+1)
    omega = np.pi*(n-.25)/depth
    z = -.5-np.log(4*omega)/(2*depth)+1j*omega
    for i in range(20):
        r = np.sqrt(z*(z+1))
        r = np.where(r.imag<0,-r,r)
        g = 2*depth*r - np.log((r-z)/(r+z)) - 2j*np.pi*n
        z -= g*r/(depth*(2*z+1)+1)
    return z
