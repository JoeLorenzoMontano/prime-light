"""Fit signed waves to the geometry-only scattering return without integer snapping."""
from pathlib import Path
import numpy as np, csv
from scipy.signal import find_peaks
from scipy.signal.windows import blackmanharris
from scipy.optimize import minimize_scalar,least_squares
HERE=Path(__file__).resolve().parent
def save(name,rows):
    with (HERE/(name+'.csv')).open('w',newline='') as f:
        out=csv.DictWriter(f,fieldnames=list(rows[0]))
        out.writeheader();out.writerows(rows)
def read(tag):
    t,r,i=np.loadtxt(HERE/(tag+'.csv'),delimiter=',',skiprows=1).T
    return t[1:],r[1:]+1j*i[1:]
def phase(t,s):
    background=t/2*(np.log(t/(2*np.pi))-1.)
    unwrapped=np.unwrap(np.angle(s*np.exp(2j*background)))
    x=t/t.max()
    w=blackmanharris(len(t),sym=True)
    w=w/w.sum()
    p=-.5*unwrapped
    X=np.column_stack([np.ones(len(x)),x,x**2,1./t])
    return p-X@np.linalg.lstsq(X*w[:,None],p*w,rcond=None)[0],w
def channel(t,res,w,u):
    return np.concatenate([-2*np.sin(v[:,None]*t)@(w*res) for v in np.array_split(np.atleast_1d(u),1+np.size(u)//128)])
def scan(t,s,limit=3.5,threshold=.01):
    res,w=phase(t,s)
    # Evaluate the whole band, including side lobes. Select by height, not membership.
    u=np.arange(.4,limit+.0001,.0005)
    a=channel(t,res,w,u)
    ix=find_peaks(a,height=threshold,distance=40)[0]
    def refine(x):
        return minimize_scalar(lambda v:-channel(t,res,w,[v])[0],bounds=(x-.0008,x+.0008),method='bounded',
            options={'xatol':1.e-14}).x
    seeds=np.array([refine(x) for x in u[ix]])
    if not len(seeds):return [],u,a
    amps=channel(t,res,w,seeds)
    L=len(seeds);end=t.max()
    def obj(v):
        return (res+np.sin(t[:,None]*(seeds+v[:L]/end))@v[L:])*np.sqrt(w)
    def jac(v):
        arg=t[:,None]*(seeds+v[:L]/end)
        return np.column_stack([np.cos(arg)*v[L:]*t[:,None]/end,np.sin(arg)])*np.sqrt(w[:,None])
    sol=least_squares(obj,np.r_[np.zeros(L),amps],jac=jac,
        bounds=(np.r_[np.full(L,-.7),np.zeros(L)],np.r_[np.full(L,.7),np.ones(L)]),ftol=1e-12,gtol=1e-13,xtol=1e-13)
    assert sol.success
    rows=[dict(peak=float(x),frequency=float(x+dx/end),exp_frequency=float(np.exp(x+dx/end)),amplitude=float(a),
              count_weight=float(a*np.exp((x+dx/end)/2))) for x,dx,a in zip(seeds,sol.x[:L],sol.x[L:])]
    return rows,u,a
if __name__=='__main__':
    for tag in ['circle','circle_fine','square_angle','fifth_angle']:
        if not (HERE/(tag+'.csv')).exists():continue
        t,s=read(tag)
        rows,u,c=scan(t,s)
        print(tag,len(rows),[round(r['exp_frequency'],6) for r in rows])
        if len(rows):save(tag+'_peaks',rows)
        np.savetxt(HERE/(tag+'_scan.csv'),np.column_stack([u,c]),delimiter=',',header='frequency,amplitude',comments='')
