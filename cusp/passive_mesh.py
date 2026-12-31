"""A passive graded RLC mesh for an open hyperbolic wave experiment.
Requires Python 3.10+, numpy, scipy, mpmath. References are computed only after solving.
Run with OPENBLAS_NUM_THREADS=1 for reproducible CPU performance.
Spacing h = 1/(2*nx), default radius 1, top Y = 4.
Voltages evolve in dimensionless time t=t_physical/sqrt(L0*C0).
An inductor L0/w joins each mesh edge of weight w>0. Each vertex
has capacitor C0*m and shunt conductance c*sqrt(C0/L0).
The undriven equation is M v''+C v'+K v=0 for modes exp(z*t).
The top load is a local absorber, exact only for the mean channel.
"""
import numpy as np
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import splu, eigs, LinearOperator

def grid(nx, radius=1., Y=4., damping=1., load=1.):
    h=.5/nx
    ny=round((Y-radius)/h)
    x=np.linspace(0,.5,nx+1)
    base=np.sqrt(radius*radius-x*x)
    y=base+(Y-base)*np.linspace(0,1,ny+1)[:,None]
    coords=np.stack((np.broadcast_to(x,y.shape),y),axis=2).reshape(-1,2)
    n=len(coords)
    i=np.arange(n).reshape(y.shape)[:-1,:-1].ravel()
    # southwest to northeast diagonal in each parallelogram
    tri=np.vstack((np.column_stack((i,i+1,i+nx+2)),np.column_stack((i,i+nx+2,i+nx+1))))
    p,q,r=coords[tri].transpose(1,0,2)
    twice_area=(q[:,0]-p[:,0])*(r[:,1]-p[:,1])-(q[:,1]-p[:,1])*(r[:,0]-p[:,0])
    assert min(twice_area)>0
    # Nodal mass lumping of int v*w dx dy/y^2
    m=np.bincount(tri.ravel(),weights=np.repeat(twice_area/6,3))/coords[:,1]**2
    d=np.zeros(n)
    d[-nx-1:]=h/Y
    d[[-nx-1,-1]]*=.5
    c=damping*m+load*d
    I,J,W=[],[],[]
    for t in (0,1,2):
        a,b,j=np.roll(tri,t,axis=1).T
        w=.5*((coords[a]-coords[j])*(coords[b]-coords[j])).sum(axis=1)/twice_area
        I.extend([a,b]); J.extend([b,a]); W.extend([w,w])
    A=coo_matrix((np.concatenate(W),(np.concatenate(I),np.concatenate(J))),shape=(n,n)).tocsr()
    if A.data.min() < -1.e-11:
        raise ValueError('Mesh contains non-passive negative edge weights')
    A.data[A.data<1.e-12]=0.;A.eliminate_zeros()
    K=diags(np.asarray(A.sum(axis=1)).ravel())-A
    return coords,K,m,c

def solve(K,m,c,sigma=-.65+11j,count=16, vectors=False):
    n=len(m)
    lu=splu((K+diags(sigma*c+sigma**2*m)).tocsc())
    def inverse(x):
        a,b=x[:n],x[n:]
        u=lu.solve(-m*b-(c+sigma*m)*a)
        return np.r_[u,a+sigma*u]
    op=LinearOperator((2*n,2*n),matvec=inverse,dtype=np.complex128)
    lam,V=eigs(op,k=count,v0=np.random.default_rng(91).normal(size=2*n)+0j,tol=1.e-10)
    z=sigma+1/lam
    order=np.argsort(z.imag)
    if vectors:return z[order],V[:n,order]
    return z[order]

def main():
    import csv
    import mpmath
    # Fixed geometry, local absorber, Arnoldi parameters, and pole box.
    # This is a targeted convergence check, not a complete spectral census.
    rows=[]
    full=[]
    for nx in (8,12,16,24,32,48,64):
        coords,K,m,c=grid(nx, radius=1., Y=4., damping=1., load=1.)
        poles,V=solve(K,m,c,sigma=-.65+11j,count=16,vectors=True)
        picked=0
        counts=[nx,6*nx,len(m),(K.nnz-len(m))//2]
        for z,v in zip(poles,V.T):
            terms=(K@v,z*c*v,z**2*m*v)
            resid=np.linalg.norm(sum(terms))/sum(map(np.linalg.norm,terms))
            keep=6<z.imag<16 and -.9<z.real<-.6
            full.append(counts+[z.real,z.imag,2*z.imag,float(resid),int(keep)])
            if keep:
                picked+=1
                rows.append(counts+[picked,z.real,z.imag,2*z.imag,float(resid)])
        assert picked==4
    base=['nx','ny','nodes','inductors']
    fields=['real_z','imag_z','twice_imag_z','relative_residual']
    with open('passive_modes.csv','w',newline='') as f:
        w=csv.writer(f)
        w.writerow(base+fields+['in_box'])
        w.writerows(full)
    # Evaluate reference heights separately, after every mesh has been solved.
    ref=[float(mpmath.zetazero(j).imag) for j in range(1,5)]
    with open('passive_mesh.csv','w',newline='') as f:
        w=csv.writer(f)
        w.writerow(base+['rank']+fields+['reference_height','abs_error'])
        for row in rows:
            target=ref[row[4]-1]
            delta=abs(target-row[7])
            w.writerow(row+[target,delta])
    print('Saved passive_mesh.csv and passive_modes.csv')

if __name__=='__main__':
    main()
