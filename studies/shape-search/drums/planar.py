"""Search smooth, closed planar membranes. Use 'python planar.py train' then 'python planar.py test'."""
import os
for name in ['OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS']:
    os.environ[name]='1'
import argparse, csv, json, sys, time, platform
from pathlib import Path
import numpy as np
from numpy.polynomial.legendre import leggauss
import scipy
from scipy.linalg import eigh
from scipy.optimize import least_squares, minimize_scalar
from scipy.special import eval_jacobi, jn_zeros
from scipy.stats import qmc

COLS=['cos2','cos3','sin3','cos4','sin4','cos5','sin5']
BOUNDS=np.array([.36,.17,.17,.12,.12,.085,.085])
TRAIN=8
TOT=14
SEED=45021

def basis(t,orders):
    return np.array([f(j*t) for j in orders for f in [np.cos,np.sin]]).T

def radius(theta,a):
    return np.exp(basis(theta,range(2,6))[:,[0,2,3,4,5,6,7]] @ a)

def radial(n,r,zero):
    # Radial basis for angular order zero or all strictly positive orders.
    j=0 if zero else 1
    w=(1-r)*r**j
    dw=-np.ones_like(r) if zero else (1-2*r)
    b=2*j+1
    P=np.column_stack([eval_jacobi(k,2,b,2*r-1) for k in range(n)])
    D=np.column_stack([np.zeros_like(r)]+[(k+2+b+1)*eval_jacobi(k-1,3,b+1,2*r-1) for k in range(1,n)])
    return w[:,None]*P,dw[:,None]*P+w[:,None]*D

class Drum:
    def __init__(self,m,n,nt=None):
        self.m,self.n=m,n
        nt=nt or max(128,4*m+32)
        t=np.arange(nt)*2*np.pi/nt
        self.nt=nt
        idx=[0,2,3,4,5,6,7]
        self.B=basis(t,range(2,6))[:,idx]
        self.dB=np.array([v for k in range(2,6) for v in [-k*np.sin(k*t),k*np.cos(k*t)]]).T[:,idx]
        self.V=np.column_stack([np.ones(nt),np.sqrt(2)*basis(t,range(1,m+1))])
        self.dV=np.column_stack([np.zeros(nt)]+[np.sqrt(2)*v for k in range(1,m+1) for v in [-k*np.sin(k*t),k*np.cos(k*t)]])
        r,w=leggauss(n+5);r=r/2+.5; w=w/2
        R,Rp=[np.c_[a,b] for a,b in zip(radial(n,r,True),radial(n,r,False))]
        sel=np.r_[np.arange(n),np.tile(n+np.arange(n),2*m)]
        ix=np.ix_(sel,sel)
        self.A=(Rp.T@((w*r)[:,None]*Rp))[ix]
        self.G=(Rp.T@(w[:,None]*R))[ix]
        self.D=(R.T@((w*r)[:,None]*R))[ix]
        # angular order zero has derivative zero, so we remove the unused singular terms
        R[:,:n]=0
        C=(R.T@((w/r)[:,None]*R))[ix]
        self.h=(len(sel),)*2
        self.fixed=(self.A*self.expand(np.eye(2*m+1))+
                    C*self.expand(np.diag(np.r_[0,np.repeat(np.arange(1,m+1)**2,2)])))
    
    def expand(self,X):
        return np.repeat(np.repeat(X,self.n,axis=0),self.n,axis=1)
    
    def eig(self,a,count=TRAIN,deriv=False):
        V,dV=self.V,self.dV
        F2=np.exp(2*self.B@a)
        L=self.dB@a
        K=self.fixed+self.A*self.expand(((V.T*(L*L))@V)/self.nt)
        P=self.G*self.expand(((V.T*L)@dV)/self.nt)
        K-=P+P.T
        M=self.D*self.expand(((V.T*F2)@V)/self.nt)
        out=eigh(K,M,check_finite=False,subset_by_index=(0,count-1),eigvals_only=not deriv,driver='gvx')
        if not deriv:return np.sqrt(out)
        la,vec=out
        J=np.empty((count,len(a)))
        for j,dl in enumerate(self.dB.T):
            p=self.G*self.expand(((V.T*dl)@dV)/self.nt)
            dK=self.A*self.expand(((V.T*(2*L*dl))@V)/self.nt)-p-p.T
            dM=self.D*self.expand(((V.T*(2*F2*self.B[:,j]))@V)/self.nt)
            J[:,j]=np.sum(vec*((dK@vec)-(dM@vec)*la),axis=0)/(2*np.sqrt(la))
        return np.sqrt(la),J

def disk():
    return np.sort(np.concatenate([jn_zeros(i,TOT) for i in range(TOT) for _ in range(1+(i>0))]))[:TOT]

def scaled(f,y):
    v=f[:len(y)]
    return f*(v@y)/(v@v)

def test_math():
    d=Drum(12,9)
    a=np.linspace(.08,-.06,7)
    f,J=d.eig(a,deriv=True)
    E=np.eye(len(a))*2e-5
    J0=np.array([(d.eig(a+h)-d.eig(a-h))/(4e-5) for h in E]).T
    disk_err=max(abs(d.eig(np.zeros(7),TOT)/disk()-1))
    grad=max(abs(J-J0).flat)
    print('Relative circular-disk error, absolute derivative check',disk_err,grad,flush=True)
    assert disk_err<1e-4 and grad<1e-4
    # An off-center unit disk has a nonconstant radial profile. The exact
    # spectrum is still the Bessel spectrum. This checks the two mixed terms.
    d=Drum(22,12)
    t=np.arange(d.nt)*2*np.pi/d.nt
    shift=.32
    root=np.sqrt(1-(shift*np.sin(t))**2)
    d.B=np.log(shift*np.cos(t)+root)[:,None]
    d.dB=(-shift*np.sin(t)/root)[:,None]
    offset_err=max(abs(d.eig(np.ones(1),TOT)/disk()-1))
    print('Shifted circle maximum relative error',offset_err)
    assert offset_err<1e-5
def rmse(err):return np.sqrt(np.mean(err**2))
def train(path,out):
    t=time.time()
    y=np.loadtxt(path,delimiter=',',skiprows=1,usecols=0,max_rows=TRAIN)*500
    assert len(y)==TRAIN and np.all(np.diff(y)>0)
    test_math()
    d1,d2,d3,d4=Drum(10,7),Drum(15,8),Drum(20,10),Drum(31,12)
    trace=[]
    def run(i,d,start,limit):
        cache=None
        def fun(a):
            nonlocal cache
            f,J=d.eig(a,deriv=True)
            s=(f@y)/(f@f)
            cache=s*J+np.outer(f,(y-2*s*f)@J)/(f@f)
            e=s*f-y
            trace.append([i,d.m,d.n,*a,s,rmse(e)])
            return e
        fit=least_squares(fun,start,jac=lambda a:cache,bounds=(-BOUNDS,BOUNDS),max_nfev=limit,
                          ftol=1e-8,xtol=1e-7,gtol=1e-7)
        return fit.x
    finals=[]
    for i in range(16):
        x=(2*qmc.LatinHypercube(7,seed=SEED+i).random(256)-1)*BOUNDS
        errs=[]
        for a in x:
            f=d1.eig(a);s=(f@y)/(f@f);err=rmse(s*f-y)
            trace.append([i,d1.m,d1.n,*a,s,err])
            errs.append(err)
        a0=x[np.argmin(errs)]
        a=run(i,d1,a0,54)
        a=run(i,d2,a,24)
        f=d3.eig(a)
        finals.append([i,rmse(scaled(f,y)-y),a.tolist(),min(errs)])
        print(f"{i+1}/16   best start {min(errs):.2f}   refined {finals[-1][1]:.2f}   elapsed {time.time()-t:.1f}s",flush=True)
    shortlist=sorted(finals,key=lambda x:x[1])[:5]
    last=[]
    for i,_,a,_ in shortlist:
        a=run(i,d3,np.array(a),22)
        f=d4.eig(a)
        s=(f@y)/(f@f)
        last.append(dict(start=i,a=a.tolist(),train_rmse=rmse(s*f-y),scale=s))
    last.sort(key=lambda d:d['train_rmse'])
    def box(r):
        n=np.arange(1,TOT+1)
        return np.sort(np.sqrt(((n/r)**2)[:,None]+n[None,:]**2).ravel())[:TOT]
    # The rectangle baseline also uses only the first eight, with a fixed ratio range.
    ratios=np.linspace(1,6,5001)
    def obj(r):return rmse(scaled(box(r),y)[:TRAIN]-y)
    r0=ratios[np.argmin([obj(v) for v in ratios])]
    r=minimize_scalar(obj,bounds=(max(1,r0-.001),min(6,r0+.001)),method='bounded',options={'xatol':1e-11}).x
    with (out/'train_trace.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['start','angular','radial',*COLS,'scale','train_rmse_hz']);w.writerows(trace)
    seen=np.unique(np.array(trace)[:,3:10],axis=0).shape[0]
    state=dict(versions=[platform.python_version(),np.__version__,scipy.__version__],
               trials=len(trace),unique=seen,training_hz=y.tolist(),rectangle_aspect=r,
               rectangle_spectrum=box(r).tolist(),starts=finals,ranked=last)
    (out/'frozen.json').write_text(json.dumps(state,indent=2)+'\n')
    print('Frozen',len(trace),'visits',seen,'unique. Winner',last[0],time.time()-t,flush=True)

def parser():
    p=argparse.ArgumentParser()
    p.add_argument('task',choices=['train','test','check'])
    p.add_argument('--reference',type=Path,default=Path('heights.csv'))
    p.add_argument('--out',type=Path,default=Path('results'))
    return p.parse_args()
def evaluate(path,out):
    state=json.loads((out/'frozen.json').read_text())
    y=np.loadtxt(path,delimiter=',',skiprows=1,usecols=0,max_rows=TOT)*500
    np.testing.assert_allclose(y[:TRAIN],state['training_hz'],atol=1e-9,rtol=0)
    test=y[TRAIN:]
    spacing=float(np.mean(np.diff(test)))
    print('Mean adjacent spacing within test block',spacing)
    # The scale and order are stored before the test. Do not recalibrate at finer resolutions.
    levels=[Drum(31,12),Drum(39,14),Drum(47,16)]
    results={}
    rows=[]
    def score(name,p):
        e=p-y
        hold=e[TRAIN:]
        s=dict(training_rmse_hz=rmse(e[:TRAIN]),test_mae_hz=np.mean(abs(hold)),
            test_rmse_hz=rmse(hold),test_max_hz=np.max(abs(hold)),
            test_mae_over_mean_spacing=np.mean(abs(hold))/spacing,
            test_rmse_over_mean_spacing=rmse(hold)/spacing)
        results[name]=s
        print(name,' '.join(f'{k}={v:.4f}' for k,v in s.items()))
        for i in range(TOT):
            rows.append([name,i+1,'train' if i<TRAIN else 'test',y[i],p[i],e[i]])
    for rank,d in enumerate(state['ranked'],start=1):
        spectra=np.stack([g.eig(np.array(d['a']),TOT)*d['scale'] for g in levels])
        score('drum_'+str(rank),spectra[-1])
        results['drum_'+str(rank)].update(
            max_change_last_two_levels_hz=np.max(np.abs(spectra[-1]-spectra[-2])),
            max_change_first_to_last_level_hz=np.max(np.abs(spectra[-1]-spectra[0])),
            level_frequencies_hz=spectra.tolist())
    score('disk',scaled(disk(),y[:TRAIN]))
    score('rectangle',scaled(np.array(state['rectangle_spectrum']),y[:TRAIN]))
    n=np.arange(1,TOT+1)
    score('linear',np.polyval(np.polyfit(n[:TRAIN],y[:TRAIN],1),n))
    with (out/'frequencies.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['shape','mode','subset','reference_hz','predicted_hz','delta_hz']);w.writerows(rows)
    (out/'metrics.json').write_text(json.dumps(dict(test_mean_spacing_hz=spacing,models=results),indent=2)+'\n')
    print('Winner max shifts at 31 to 47, then 39 to 47',results['drum_1']['max_change_first_to_last_level_hz'],
          results['drum_1']['max_change_last_two_levels_hz'])

if __name__=='__main__':
    args=parser()
    if args.task=='train':
        args.out.mkdir(exist_ok=True,parents=True)
        train(args.reference,args.out)
    if args.task=='test':evaluate(args.reference,args.out)
    if args.task=='check':test_math()
