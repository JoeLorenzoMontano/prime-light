"""Use the same shifted PDE at 1,000-tone scale. Estimate the shift from low-band lossless data only."""
from chamber import *
from scipy.sparse import csr_matrix
from scipy.interpolate import BarycentricInterpolator
from math import comb
def calibration():
    sys.path.insert(0,str(HERE.parent/'offaxis'))
    from infer import recover,agree
    import infer
    # Read through 106 only. The last fit is centered on 99 with a half-width of 7.
    ph=np.loadtxt(HERE.parent/'offaxis'/'angles.txt',max_rows=425)
    infer.RIGHT=100
    one=recover(ph,.25,7,20)
    two=recover(ph,.25,6.5,18)
    keep,delta=agree(one,two)
    z=one[keep]
    np.savetxt(HERE/'calibration.csv',np.column_stack((z.real,z.imag,-.5*z.imag)),delimiter=',',header='real_t,imag_t,shift',comments='')
    return -.5*np.mean(z.imag)

def tabulate(arg,nk,dk,tilt,sz,a,dh=.00087,count=24):
    # K varies on a log-argument wavelength of order 2 pi/k in the oscillatory region.
    # One tabulation then short local barycentric interpolation for each original argument.
    logarg=np.log(arg.ravel());start=min(logarg)-dh*count
    loc=(logarg-start)/dh
    offset=np.arange(count)-count//2+1
    indices=loc.astype(int)[:,None]+offset
    xi=np.exp(start+np.arange(indices.max()+1)*dh)
    weights=np.array([(-1)**j*comb(count-1,j) for j in range(count)],dtype=float)
    basis=BarycentricInterpolator(offset,np.eye(count),wi=weights)
    w=basis(loc%1)
    A=csr_matrix((w.ravel(),indices.ravel(),np.arange(0,w.size+1,count)),shape=(len(loc),len(xi)))
    print('radial grid',len(xi),flush=True)
    K=np.empty((len(xi),nk),complex)
    for j in range(0,len(xi),48):
        K[j:j+48]=kgrid(xi[j:j+48],nk,dk,tilt,sz,a)
    return K,A

def extended(a,limit=1422,step=.125,w=1.,y0=.8,Q=303,tilt=.012,sz=65536,margin=5.):
    start=time.time()
    dk=step/2
    k=np.arange(int(round(limit/step))+1)*dk
    orders=np.ceil((k+margin*(k+1)**(1/3)+4)*w/(TAU*y0)).astype(int)
    N=orders.max()
    z=fold((np.arange(Q)+.5)*w/(2*Q)+1j*y0,w)
    assert min(z.imag)>y0
    ys=np.r_[y0,z.imag]
    order=np.arange(1,N+1)
    print('a, N, Q, tilt, fft, max k', a,N,Q,tilt,sz,k[-1],flush=True)
    arg=TAU*ys[:,None]*order/w
    K,A=tabulate(arg,len(k),dk,tilt,sz,a)
    factors=np.sqrt(ys[1:,None])*np.cos(TAU*z.real[:,None]*order/w)
    proj=np.cos(np.pi*(np.arange(Q)+.5)[None,:]*np.arange(N+1)[:,None]/Q)*(2./Q)
    proj[0]/=2.
    print('transforms',time.time()-start,flush=True)
    ret=np.empty(len(k),complex)
    for lo in range(0,len(k),64):
        hi=min(lo+64,len(k))
        b=(A@K[:,lo:hi]).T.reshape(hi-lo,Q+1,N)
        for j in range(lo,hi):
            f=b[j-lo];m=orders[j]; s=.5+a+1j*k[j]
            powers=np.array([s,1-s])
            rhs=proj[:m+1]@(ys[1:,None]**powers)
            rhs[0]-=y0**powers
            mat=proj[:m+1]@(f[1:,:m]*factors[:,:m])
            mat[1:][np.diag_indices(m)]-=np.sqrt(y0)*f[0,:m]
            r=rhs[0]-mat[0]@np.linalg.solve(mat[1:],rhs[1:])
            ret[j]=-r[0]/r[1]
        if lo%2048==0:print(lo,round(time.time()-start,1),flush=True)
    print('total seconds',round(time.time()-start,2),flush=True)
    return 2*k,ret
if __name__=='__main__':
    t,r=extended(calibration())
    np.savetxt(HERE/'extended.csv',np.column_stack((t,r.real,r.imag)),delimiter=',',comments='',header='t,real,imag',fmt=['%.8f','%.16g','%.16g'])
