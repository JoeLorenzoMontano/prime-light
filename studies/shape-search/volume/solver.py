"""Mapped 3D scalar-wave Rayleigh-Ritz solver with reflecting boundaries."""
import os
for key in ('OMP_NUM_THREADS','MKL_NUM_THREADS','OPENBLAS_NUM_THREADS'):
    os.environ[key]='1'
from functools import lru_cache
import numpy as np
from scipy.special import roots_legendre
from scipy.linalg import eigh

# Shape = [width, height scale, six coefficients of log height].
# The first two slopes are nonnegative to reduce mirror equivalences.
BOUNDS=np.array([[.52,.85],[.26,.65],[0,.36],[0,.36],[-.35,.35],
                 [-.30,.30],[-.30,.30],[-.26,.26]])
def roof(x,y):
    """Terms for log h and derivatives with respect to x, y in [0,1]."""
    X,Y=2*x-1,2*y-1
    a=np.ones_like(X); z=np.zeros_like(X)
    P,Q=(3*X**2-1)/2,(3*Y**2-1)/2
    return np.stack([[X,Y,X*Y,P,Q,P*Y],
                     [2*a,z,2*Y,6*X,z,6*X*Y],
                     [z,2*a,2*X,z,6*Y,2*P]],axis=0).transpose(0,2,1)

def basis(order,nodes):
    t,w=roots_legendre(nodes)
    P=np.polynomial.legendre.legvander(t,order)
    D=np.zeros_like(P)
    for k in range(1,order+1):
        D[:,k]=(4*k-2)*P[:,k-1]+(D[:,k-2] if k>=2 else 0)
    norm=np.sqrt(2*np.arange(order+1)+1)
    return (t+1)/2,w/2,P*norm,D*norm

@lru_cache(None)
def precompute(d):
    # Weighted total degree uses a fixed, shape-independent polynomial space.
    triplets=[(i,j,k) for k in range(d+1) for i in range(d+1) for j in range(d+1)
              if 5*i+7*j+9*k<=5*d]
    i,j,k=np.array(triplets).T
    ij,idxy=np.unique(np.stack([i,j],axis=1),axis=0,return_inverse=True)
    ix,iy=ij.T
    x,wx,P,D=basis(d,d+5)
    y,wy,Q,E=basis(max(j),max(j)+5)
    u,wu,W,G=basis(max(k),max(k)+3)
    X,Y=np.meshgrid(x,y,indexing='ij')
    def xy(A,B):
        return np.ascontiguousarray((A[:,None,ix]*B[None,:,iy]).reshape(X.size,-1))
    # z is scaled height w. All vertical factors below have polynomial integrands.
    def zmat(M): return M[np.ix_(k,k)]
    I=zmat(np.eye(W.shape[1]))
    T=zmat(W.T@((wu*u)[:,None]*G))
    S=zmat(G.T@((wu*u*u)[:,None]*G))
    V=zmat(G.T@(wu[:,None]*G))
    return (xy(P,Q),xy(D,Q),xy(P,E),np.ix_(idxy,idxy),I,T,S,V,
            np.outer(wx,wy).ravel(),roof(X.ravel(),Y.ravel()))

def tones(param,degree=9,count=8):
    """Return the first count positive angular frequencies at wave speed 1."""
    P,D,E,indices,I,T,S,V,wt,terms=precompute(degree)
    width,h0=param[:2]
    r=width**-2
    val,hx,hy=terms@np.asarray(param[2:])
    h=h0*np.exp(val)
    a=(h*wt)[:,None]
    J=a*P
    def expand(m): return m[indices]
    M=expand(P.T@J)*I
    K=expand(D.T@(a*D)+r*(E.T@(a*E)))*I
    cross=expand((D*hx[:,None]+E*(r*hy)[:,None]).T@J)*T
    K-=cross+cross.T
    K+=expand(P.T@((hx*hx+r*hy*hy)[:,None]*J))*S
    K+=expand(P.T@((wt/h)[:,None]*P))*V
    # Exclude the spatially constant Neumann mode.
    lam=eigh(K,M,subset_by_index=(1,count),eigvals_only=True,
             check_finite=False,overwrite_a=True,overwrite_b=True)
    return np.sqrt(lam)

def box(width,height,count=8):
    # For 0 < height,width <= 1, indices through count suffice.
    i,j,k=np.indices((count+1,)*3)
    return np.pi*np.sqrt(np.sort((i*i+(j/width)**2+(k/height)**2).ravel())[1:count+1])
