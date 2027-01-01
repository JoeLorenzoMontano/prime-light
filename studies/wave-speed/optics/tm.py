"""Local quadrilateral FEM adapted from crosscheck/nodal.py for TMz tests.
Uses NumPy and SciPy only. No training data, zeta zeros or proposed pole
locations enter the solve.
"""
import os
for key in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):
    os.environ[key]='1'
import math
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu, eigs, LinearOperator

def base(x,c):
    """Physical height and slope. None selects the unit-arc control."""
    if c is None:
        b=np.sqrt(1-x*x)
        return b,-x/b
    p=np.asarray(c,dtype=float)
    def bez(t,a):
        n=len(a)-1
        return sum(math.comb(n,j)*z*(1-t)**(n-j)*t**j for j,z in enumerate(a))
    return bez(2*x,p),2*(len(p)-1)*bez(2*x,np.diff(p))

def rule(p):
    """Nodal Lagrange functions on [0,1] at cosine nodes, Gauss integration."""
    x=.5*(1-np.cos(np.arange(p+1)*np.pi/p))
    q,w=np.polynomial.legendre.leggauss(p+4)
    q=.5*(1+q)
    values=[]; deriv=[]
    for j,xi in enumerate(x):
        roots=np.delete(x,j)
        h=np.poly1d(roots,True)/np.prod(xi-roots)
        values.append(h(q))
        deriv.append(h.deriv()(q))
    return q,w/2,np.column_stack(values),np.column_stack(deriv)

def weight(y,H,bmin,contrast,power=1.):
    """Squared nominal refractive index divided by H^(2 power) for n at the top of 1."""
    if contrast is None:
        return 1/y**(2*power)
    if power!=1.:
        raise ValueError("Saturation only defined at unit power")
    if not (1<=contrast<=H/bmin):
        raise ValueError("Outside the saturation range")
    if contrast==1:
        return np.ones_like(y)/H**2
    delta=(H**2-(contrast*bmin)**2)/(contrast**2-1)
    return (1+delta/H**2)/(y**2+delta)

def matrices(c=None,nx=4,ny=12,p=6,H=6.,stretch=4,contrast=None,loss=1.,load=1.,pec=False,power=1.):
    """Conforming C0 Qp elements mapped from a rectangle with graded cells."""
    if loss<0 or load<0:
        raise ValueError("Nonpassive coefficients")
    q,w,N,d=rule(p)
    # Last coefficient is the minimum for this particular locked Bernstein arc.
    bmin=base(np.array([.5]),c)[0].item()
    if c is not None and min(c)!=bmin:
        raise ValueError("Expected arc with minimum on the right")
    V=np.kron(N,N);U=np.kron(d,N);W=np.kron(N,d)
    weights=np.kron(w,w)
    # Grade x mildly toward both wall corners and vertical distance toward base.
    tx=.25*(1-np.cos(np.linspace(0,np.pi,nx+1)))
    tv=np.linspace(0,1,ny+1)**1.35
    dof=np.arange((nx*p+1)*(ny*p+1)).reshape(nx*p+1,ny*p+1)
    size=dof.size
    idx=[]; kval=[]; mval=[]; top=[]
    ln=np.log(stretch)
    for i,dx in enumerate(np.diff(tx)):
        x=tx[i]+dx*q
        b,db=base(x,c)
        if np.any(b<=0) or np.any(b>=H):
            raise ValueError("Invalid geometry")
        for j,dv in enumerate(np.diff(tv)):
            v=tv[j]+dv*q
            g=(stretch**v-1)/(stretch-1)
            gv=ln*stretch**v*dv/(stretch-1)
            y=(1-g)*b[:,None]+H*g
            yv=(H-b[:,None])*gv
            slope=(1-g)*db[:,None]
            A=(yv/dx).ravel()*weights
            B=-slope.ravel()*weights
            C=(dx*(1+slope*slope)/yv).ravel()*weights
            E=(dx*yv*weight(y,H,bmin,contrast,power)).ravel()*weights
            K=U.T@(B[:,None]*W)
            K=(K+K.T)+U.T@(A[:,None]*U)+W.T@(C[:,None]*W)
            M=V.T@(E[:,None]*V)
            idx.append(dof[i*p:i*p+p+1,j*p:j*p+p+1].ravel())
            kval.append(K)
            mval.append(M)
            if j==ny-1:
                top.append((dof[i*p:i*p+p+1,-1],(N.T*w)@N*(dx/H**power)))
    def assemble(nd,blocks):
        nd=np.array(nd)
        rows=np.repeat(nd,nd.shape[1],axis=1).ravel()
        cols=np.tile(nd,(1,nd.shape[1])).ravel()
        return coo_matrix((np.asarray(blocks).ravel(),(rows,cols)),shape=(size,size)).tocsc()
    K=assemble(idx,kval)
    M=assemble(idx,mval)
    D=assemble(*zip(*top))
    if pec:
        keep=dof[1:-1,1:].ravel()
        K,M,D=(a[keep,:][:,keep] for a in (K,M,D))
    return K,loss*M+load*D,M

def scan(c=None,nx=4,ny=12,p=6,H=6.,lo=5.,hi=32.,count=14,step=4.,stretch=4,**params):
    """Find positive-frequency poles by sparse shift-invert and deduplicate."""
    K,C,M=matrices(c,nx,ny,p,H,stretch,**params)
    n=K.shape[0]
    rng=np.random.default_rng(243)
    start=rng.standard_normal(2*n)+1j*rng.standard_normal(2*n)
    found=[]
    interval=np.linspace(lo,hi,int(np.ceil((hi-lo)/step))+1)
    for a,b in zip(interval,interval[1:]):
        freq=(a+b)/2
        shift=complex(-.84,freq)
        B=C+shift*M
        LU=splu((K+shift*B).tocsc(),permc_spec='MMD_AT_PLUS_A')
        def apply(v):
            u=LU.solve(-B@v[:n]-freq*(M@v[n:]))
            return np.r_[u,(v[:n]+shift*u)/freq]
        A=LinearOperator((2*n,2*n),matvec=apply,dtype=complex)
        data,vec=eigs(A,k=count,v0=start,tol=1e-11,ncv=max(2*count+1,24))
        estimates=shift+1/data
        reach=max(abs(1/data))
        if reach<np.hypot((b-a)/2+.02,.84):
            raise RuntimeError("Possibly incomplete eigenscan. Increase count or shorten step.")
        for z,v in zip(estimates,vec.T):
            if not (lo<z.imag<hi and -1e-9< -z.real<1.5): continue
            if not a-.02<z.imag<b+.02: continue
            u=v[:n]
            terms=(K@u,z*(C@u),z**2*(M@u))
            rel=np.linalg.norm(sum(terms))/sum(np.linalg.norm(t) for t in terms)
            if rel>1e-7: raise RuntimeError(f"Poor discrete residual {rel}")
            if all(abs(z-old[0])>1e-5 for old in found):
                found.append((z,rel))
    return sorted(found,key=lambda pair:pair[0].imag)
