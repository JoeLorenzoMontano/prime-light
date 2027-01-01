"""Argument winding across a two-dimensional strip and local complex refinement."""
from wave import *
def locate(u,f,lg=20,start=10,stop=1420,step=.04):
    h=(u[-1]-u[0])/(len(u)-1)
    dt=2*PI/(2**lg*h)
    x=np.arange(-.137,1.17,step)
    j=np.arange(int(start/dt)-8,int(stop/dt)+10)
    y=j*dt
    rot=h*np.exp(1j*u[0]*y)
    z=np.array([fft.ifft(f*np.exp(s*u),2**lg,norm='forward')[j]*rot for s in x])
    # Counterclockwise. A winding of one gives a candidate zero.
    hor=np.angle(z[1:]*np.conj(z[:-1]))
    ver=np.angle(z[:,1:]*np.conj(z[:,:-1]))
    w=np.rint((hor[:,:-1]+ver[1:]-hor[:,1:]-ver[:-1])/(2*PI)).astype(int)
    row,col=np.where(w==1)
    keep=(col>=6)&(col<len(y)-7)
    row,col=row[keep],col[keep]
    # Barycentric-free local Taylor interpolation in complex frequency at fixed real coordinate.
    off=np.arange(-5,7)
    coef=np.linalg.solve(np.vander(off-.5,increasing=True),z[row[:,None],col[:,None]+off].T)
    deriv=np.polynomial.polynomial.polyder(coef)
    shift=np.full(len(row),-.5j*step/dt)
    def evalp(a):return np.polynomial.polynomial.polyval(shift,a,tensor=False)
    for _ in range(6):shift-=evalp(coef)/evalp(deriv)
    v=x[row]+1j*(y[col]+dt*(.5+shift))
    use=(v.imag>start)&(v.imag<stop)&(v.real>x[0])&(v.real<x[-1])&(abs(shift)<4)
    v=v[use]
    return v[np.argsort(v.imag)],int(np.count_nonzero(w<0)),dt

def solve(tag,**kwargs):
    u,f=difference(record(**kwargs))
    s,c,fit=mirror(u,f)
    v,bad,dt=locate(u,f)
    print(tag,'weight center fit',s,c,fit,'scan',len(v),bad,dt,flush=True)
    for sub in [v[v.real<.1],v[(v.real>=.1)&(v.real<.9)],v[v.real>=.9]]:
        if len(sub):print(len(sub),sub[:2],sub[-1],min(sub.real),max(sub.real),flush=True)
    np.savetxt(ROOT/(tag+'.csv'),np.c_[v.real,v.imag],delimiter=',',header='real,height',comments='',fmt='%.13f')
    return dict(case=tag,weight=s,center=c,overlap=fit,total=len(v),negative_windings=bad,step=dt)
if __name__=='__main__':
    import sys
    jobs=dict(antipode={},third=dict(q=3,speed=1.37),wrong_delay=dict(k=1.91),wrong_angle=dict(theta=PI-.037))
    rows=[solve(tag,**jobs[tag]) for tag in sys.argv[1:] or jobs]
    if len(rows)==len(jobs):save('scans',rows)
