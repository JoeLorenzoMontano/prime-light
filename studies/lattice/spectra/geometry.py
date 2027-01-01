"""A frequency sweep from squared lengths of lattice vectors. No reference heights or primes."""
import os
for key in ('OMP_NUM_THREADS','MKL_NUM_THREADS','OPENBLAS_NUM_THREADS'):
    os.environ[key]='1'
from pathlib import Path
import numpy as np
from scipy.fft import ifft
import csv,sys,time
HOME=Path(__file__).resolve().parent
LIMIT=1420
GRIDS={'A':(.008,21,.006,54.),'B':(.005,21,.007,62.)}
# Raw squared length a x² + b xy + c y². Divide by cell area in the wave kernel.
FORMS={'square':(1,0,1),'triangle':(1,1,1),'rect':(1,0,5),'shear':(2,2,3),
       'stretch':(np.exp(.013),0,np.exp(-.013))}
def write(name,rows):
    with (HOME/(name+'.csv')).open('w',newline='') as f:
        out=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n');out.writeheader();out.writerows(rows)

def lengths(key,cap):
    a,b,c=FORMS[key]
    T=np.array([[a,b*.5],[b*.5,c]])
    area=(a*c-b*b/4)**.5
    top=int(np.ceil(np.sqrt(cap*area/np.linalg.eigvalsh(T)[0])))
    x,y=np.mgrid[-top:top+1,-top:top+1]
    q=a*x*x+b*x*y+c*y*y
    q,m=np.unique(q[(q>0)&(q<=cap*area)],return_counts=True)
    return q,m,area

def kernel(key,grid):
    dt,lg,tilt,cut=GRIDS[grid]
    h=2*np.pi/(2**lg*dt)
    u=h*np.arange(int(10/h)+1)
    z=u+1j*(np.pi/2-tilt)
    a=np.pi*np.exp(z)
    q,m,area=lengths(key,cut/a[0].real)
    r=q/area
    val=np.zeros(len(z),complex)
    for j in range(0,len(z),32):
        n=np.searchsorted(r,cut/a[j].real,side='right')
        if not n:break
        arg=a[j:j+32,None]*r[:n]
        val[j:j+32]=(arg*(arg-2)*np.exp(-arg))@m[:n]
    return h*np.exp(z/2)*val

def trace(v,grid):
    dt,lg,_,_=GRIDS[grid]
    n=2**lg
    f=np.zeros(n,complex)
    f[:len(v)]=v
    f[0]=f[0].real/2
    return ifft(f,overwrite_x=True,workers=1)[:int((LIMIT+1)/dt)+1].real.copy()*(2*n)

def extract(y,dt,deg=10):
    # Locate crossings in each bin and inspect local extrema for two crossings inside one bin.
    j=np.where(np.signbit(y[1:])!=np.signbit(y[:-1]))[0]
    ext=np.where(np.signbit(np.diff(y)[1:])!=np.signbit(np.diff(y)[:-1]))[0]+1
    ext=ext[(ext>deg)&(ext<len(y)-deg)]
    bins=np.unique(np.r_[j,ext-1,ext])
    bins=bins[(bins>deg)&(bins<len(y)-deg)]
    offsets=np.arange(deg+1)-deg//2
    coef=np.linalg.solve(np.vander(offsets,increasing=True),y[bins[:,None]+offsets].T)
    def ev(x,c):return np.polynomial.polynomial.polyval(x,c,tensor=False)
    der=np.polynomial.polynomial.polyder(coef)
    dder=np.polynomial.polynomial.polyder(der)
    split=ev(0.,der)*ev(1.,der)<0
    mid=np.full(len(bins),.5)
    for _ in range(6):
        mid[split]=np.clip(mid[split]-ev(mid,der)[split]/ev(mid,dder)[split],0.,1.)
    out=[];extra=0
    for lo,hi in [(np.zeros_like(mid),mid),(mid,np.ones_like(mid))]:
        idx=np.where(np.signbit(ev(lo,coef))!=np.signbit(ev(hi,coef)))[0]
        a=lo[idx];b=hi[idx];p=coef[:,idx]
        side=np.signbit(ev(a,p))
        for _ in range(39):
            x=.5*(a+b)
            mask=np.signbit(ev(x,p))==side
            a=np.where(mask,x,a);b=np.where(mask,b,x)
        out.extend((bins[idx]+(a+b)/2)*dt)
    roots=np.sort(out)
    return roots[(roots>10)&(roots<LIMIT)],int(np.sum((j*dt>10)&(j*dt<LIMIT)))
def scan(grid):
    t=time.time()
    shapes={}
    for name in FORMS:shapes[name]=kernel(name,grid)
    shapes['sum']=shapes['rect']+shapes['shear']
    shapes['difference']=shapes['rect']-shapes['shear']
    shapes['unbalanced']=shapes['rect']+1.01*shapes['shear']
    rows=[]
    for tag,z in shapes.items():
        y=trace(z,grid)
        roots,n=extract(y,GRIDS[grid][0])
        print(grid,tag,n,len(roots),roots[:4],roots[-2:],round(time.time()-t,1),flush=True)
        rows.append(dict(grid=grid,form=tag,grid_sign_changes=n,refined=len(roots),closest_gap=min(np.diff(roots))))
        np.savetxt(HOME/(tag+'_'+grid+'.csv'),roots,header='height',comments='',fmt='%.14f')
    write('run_'+grid,rows)
if __name__=='__main__':
    for tag in sys.argv[1:] or GRIDS:scan(tag)
