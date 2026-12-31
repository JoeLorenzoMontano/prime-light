"""Geometry-only wave solver for Prime Light. NumPy + SciPy, no zeta input."""
import os
for k in ['OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS']:
    os.environ[k]='1'
import numpy as np
from numpy.polynomial.legendre import leggauss,legvander
from scipy.linalg import eigh
import sys

def basis(X,n,vert=False):
    p=legvander(2*X-1,n)
    dp=np.zeros_like(p)
    for k in range(1,n+1):
        dp[:,k]=(4*k-2)*p[:,k-1]+(dp[:,k-2] if k>=2 else 0)
    if vert:
        p[:,1:]-=p[:,:-1].copy()
        dp[:,1:]-=dp[:,:-1].copy()
    return p,dp

def matrices(R=1,H=8,nx=12,ny=52,arc=1):
    # Map [0,1]^2 to the domain x=xi/2, ln y=(1-h)ln b(x)+h ln H.
    # A variable arc parameter allows a continuous transition to a flat base.
    x,wx=leggauss(2*nx+5); x=x/4+.25; wx=wx/4
    h,wh=leggauss(ny+12); h=h[None,:]/2+.5; wh=wh/2
    P,dP=basis(x*2,nx);dP*=2
    Q,dQ=basis(h[0],ny,True)
    x=x[:,None];b=np.sqrt(R**2-arc*x*x);D=np.log(H/b)
    y=b*np.exp(D*h)
    tilt=(1-h)*arc*x/b**2/D
    wt=wx[:,None]*wh*y*D
    def pair(a,b,c,d,w):
        A=(a[:,:,None]*c[:,None,:]).reshape(len(a),-1)
        B=(b[:,:,None]*d[:,None,:]).reshape(len(b),-1)
        return ((A.T@w)@B).reshape(nx+1,nx+1,ny+1,ny+1).transpose(0,2,1,3).reshape((nx+1)*(ny+1),-1)
    K=pair(dP,Q,P,dQ,wt*tilt)
    K+=K.T.copy()
    K+=pair(dP,Q,dP,Q,wt)+pair(P,dQ,P,dQ,wt*(tilt**2+1/(y*D)**2))
    M=pair(P,Q,P,Q,wt/y**2)
    keep=np.arange(len(M));keep=keep[(keep==0)|(keep%(ny+1)!=0)]
    jj=np.ix_(keep,keep)
    return K[jj],M[jj],keep

class Model:
    def __init__(self,R=1,H=8,nx=12,ny=52,arc=1):
        self.R,self.H,self.nx,self.ny,self.arc=R,H,nx,ny,arc
        K,M,self.keep=matrices(R,H,nx,ny,arc)
        self.ev,self.vec=eigh(K,M,driver='gvd')
        self.weights=self.vec[0]**2*(.5/H)
    def residual(self,s):
        # Outgoing condition y*du/dy=(1-s)u on the constant top mode.
        den=self.ev-s*(1-s)
        a=self.weights/den
        return 1-(1-s)*a.sum(), a.sum()-(1-s)*(1-2*s)*(a/den).sum()
    def poles(self,lo=5,hi=26):
        starts=np.arange(lo-.2,hi+.3,.12)
        found=[]
        for sig in [.08,.31,.46,.496]:
            s=sig+1j*starts
            for _ in range(22):
                de=self.ev[:,None]-s*(1-s)
                a=self.weights[:,None]/de
                v=a.sum(0)
                delta=(1-(1-s)*v)/(v-(1-s)*(1-2*s)*(a/de).sum(0))
                s-=delta/np.maximum(1,abs(delta)/.38)
            for p in s:
                if lo<=p.imag<=hi and -.1<p.real<.49999999 and abs(self.residual(p)[0])<1e-7 and all(abs(p-q)>1e-6 for q in found):
                    found.append(p)
        return sorted(found,key=lambda z:z.imag)
    def mode(self,s,xi,h):
        coeff=np.zeros((self.nx+1)*(self.ny+1),complex)
        coeff[self.keep]=self.vec@(self.vec[0]/(self.ev-s*(1-s)))
        return basis(h,self.ny,True)[0]@coeff.reshape(self.nx+1,-1).T@basis(xi,self.nx)[0].T
    def modes(self,loss=1,load=1,lo=5,hi=26):
        # Unforced passive motion. Closed modes are mass-normalized.
        # Stable second-order system: q'' + C q' + diag(ev) q = 0.
        # The top trace has a single constant degree of freedom.
        from scipy.linalg import eigvals
        n=len(self.ev); port=self.vec[0]*np.sqrt(.5/self.H)
        C=loss*np.eye(n)+load*np.outer(port,port)
        A=np.block([[np.zeros_like(C),np.eye(n)],[-np.diag(self.ev),-C]])
        vals=eigvals(A,overwrite_a=True,check_finite=False)
        return sorted([z for z in vals if lo<=z.imag<=hi],key=lambda z:z.imag)

if __name__=='__main__':
    # python resonator.py [bottom radius] [top height] [horizontal order] [vertical order]
    args=[1.,8.,12,52]
    for i,v in enumerate(sys.argv[1:]):args[i]=type(args[i])(v)
    m=Model(*args)
    print('decay, angular frequency, twice angular frequency')
    for p in m.modes():
        print(f'{-p.real:.10f}, {p.imag:.10f}, {2*p.imag:.10f}')
