"""Passive circuit from the geometry only. Requires resonator.py, numpy and scipy."""
from resonator import Model,np
from scipy.linalg import eigvals,expm,svd
from pathlib import Path
import csv

def reduce(m,edge=30,k=4,cut=1e-9):
    e,w=m.ev,m.weights
    keep=(e<=edge**2)&(w>cut)
    high=e>edge**2
    x=1/e[high];h=w[high]*x
    if k==0:return np.maximum(e[keep],0),w[keep]
    P=np.polynomial.chebyshev.chebvander(2*x*edge**2-1,k-1)
    Q=np.linalg.qr(P*np.sqrt(h)[:,None])[0]
    eig,V=np.linalg.eigh(Q.T@(x[:,None]*Q))
    ww=(np.sqrt(h)@Q@V)**2/eig
    return np.r_[np.maximum(e[keep],0),1/eig[::-1]],np.r_[w[keep],ww[::-1]]
def parts(m,edge=32,order=6,cut=1e-9):
    # Normalized component values. Keep the rigid branch as a series RL.
    e,w=reduce(m,edge,order,cut)
    e[0]=0
    return 1/w,1/w,w[1:]/e[1:]
def matrix(R,L,C,load=1.):
    # q = capacitor charges, current state I includes one RL branch.
    n=len(L); J=np.eye(n)[:,1:]
    return np.block([[np.zeros((n-1,n-1)),J.T],
        [-J/(C[None,:]*L[:,None]),-(np.diag(R)+load*np.ones((n,n)))/L[:,None]]])
def poles(A):
    z=eigvals(A)
    return z[np.argsort(z.imag)]
def band(z):
    return z[(z.imag>=5)&(z.imag<=26)&(z.real>-1.5)&(z.real<0)]
def ring(parts,count=500,dt=.04):
    # Unit impulse of current at the common node. Observe its voltage after impulse.
    R,L,C=parts; A=matrix(*parts); M=expm(dt*A)
    x=np.r_[np.zeros(len(C)),1/L]
    y=[]
    for i in range(count):
        y.append(-x[len(C):].sum())
        x=M@x
    return np.arange(count)*dt,np.array(y)
def pencil(y,dt=.04,start=150,dim=100,rank=32):
    H=np.lib.stride_tricks.sliding_window_view(y[start:],dim+1)
    U,S,V=svd(H[:,:-1],full_matrices=False)
    A=U[:,:rank].T@H[:,1:]@V[:rank].T/S[:rank]
    z=np.log(eigvals(A))/dt
    return z[np.argsort(z.imag)]
def export(p,f0=1000,R0=10,prefix=''):
    r,l,c=p
    unit=1/(2*np.pi*f0)
    r=r*R0;l=l*R0*unit;c=c*unit/R0
    with open(prefix+'components.csv','w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['branch','ohm','henry','farad_blank_means_wire'])
        for i in range(len(l)):w.writerow([i,r[i],l[i],c[i-1] if i else ''])
    lines=['Prime Light - modular resonator, passive ideal component model',
           '* Parallel series branches, common damping resistor. No external tone.',
           f'Rload out 0 {R0}', 'Ihit 0 out PULSE(0 1m 1u 1n 1n 100n 1)']
    for i in range(len(l)):
        lines += [f'R{i} out a{i} {r[i]:.14g}',f'L{i} a{i} '+(f'b{i}' if i else '0')+f' {l[i]:.14g}']
        if i:lines.append(f'C{i} b{i} 0 {c[i-1]:.14g}')
    lines+=['.options reltol=1e-8 abstol=1e-15 vntol=1e-12','.tran 1u 3.2m 0 100n','.print tran v(out)','.end']
    Path(prefix+'modular.cir').write_text('\n'.join(lines)+'\n')
if __name__=='__main__':
    m=Model(1,8,15,62)
    p=parts(m)
    export(p)
    z=poles(matrix(*p))
    np.savetxt('poles.csv',np.column_stack([z.real,z.imag]),delimiter=',',header='real,imag',comments='')
    t,y=ring(p)
    np.savetxt('voltage.csv',np.column_stack([t,y]),delimiter=',',header='dimensionless_time,normalized_signal',comments='')
    print('Network branches',len(p[0]))
    print('Twice the oscillation rate, direct dynamics',band(z).imag*2)
    print('From pulse alone',band(pencil(y)).imag*2)
