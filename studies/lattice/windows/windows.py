"""Finite-window study of already measured complex-frequency heights."""
import os
for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ[key]='1'
import csv
from pathlib import Path
import numpy as np

BASE=Path(__file__).resolve().parent
LIMIT=5000
CUT=.75
KIND=('Hann','Bartlett','uniform')
STEP=100
COUNTS=range(STEP,10001,STEP)

def write(name,rows):
    with (BASE/name).open('w',newline='') as f:
        wr=csv.DictWriter(f,fieldnames=rows[0],lineterminator='\n')
        wr.writeheader()
        wr.writerows(rows)

def weights(u):
    """Continuous tapers normalized to unit integral on [0,1]."""
    return np.array([1-np.cos(2*np.pi*u),2*(1-abs(2*u-1)),np.ones_like(u)])

def kernel(kind,r):
    """Cosine transforms using normalized sinc. Valid also at r=0 and ±2π."""
    if kind=='Hann':
        u=r/np.pi
        return np.sinc(u)-.5*(np.sinc(u-2)+np.sinc(u+2))
    if kind=='Bartlett':
        return np.cos(r/2)*np.sinc(r/(4*np.pi))**2
    if kind=='uniform':
        return np.sinc(r/np.pi)
    raise ValueError(kind)

def scores(h,counts,n):
    """Evaluate every query before loading arithmetic labels. Prefixes share a cosine matrix."""
    w=np.zeros((len(h),len(counts),len(KIND)))
    for j,count in enumerate(counts):
        T=h[count-1]
        w[:count,j]=weights(h[:count]/T).T*(-2*np.pi/T)
    w=w.reshape(len(h),-1)
    ans=np.empty((len(n),w.shape[1]))
    for lo in range(0,len(n),128):
        q=slice(lo,lo+128)
        t=np.log(n[q])
        ans[q]=np.cos(np.outer(t,h))@w
        ans[q]*=(np.sqrt(n[q])/t)[:,None]
    return ans.reshape((len(n),len(counts),len(KIND)))

def primes():
    p=np.ones(LIMIT+3,bool)
    p[:2]=False
    for j in range(2,int(np.sqrt(len(p)))+1):
        if p[j]:p[j*j::j]=False
    return p

def two_lines(kind,T,p,q):
    r=T*np.log(q/p)
    k=kernel(kind,r)
    ratio=np.sqrt(p/q)*np.log(q)/np.log(p)
    return 1+k*ratio,1+k/ratio

def predict_first(kind,T,p):
    """Diagnostic model fed the known twin pairs. No inference of which integers are prime."""
    q=p+2
    left,right=two_lines(kind,T,p,q)
    bad=np.concatenate([p[left<=CUT],q[right<=CUT]])
    bad=bad[bad<=LIMIT]
    return int(bad.min()) if len(bad) else ''

def study():
    n=np.arange(2,LIMIT+1)
    chamber=np.loadtxt(BASE/'chamber.txt')
    fourier=np.loadtxt(BASE/'fourier.txt')
    assert len(chamber)==1000 and len(fourier)==10000
    assert np.max(abs(chamber-fourier[:1000]))<1e-8
    assert (np.diff(chamber)>0).all() and (np.diff(fourier)>0).all()
    measured=np.concatenate([scores(chamber,COUNTS[:10],n),scores(fourier,COUNTS[10:],n)],axis=1)
    truth=primes()
    pairs=n[truth[n]&truth[n+2]]
    trials=[];focus=[]
    for j,m in enumerate(COUNTS):
        T=(chamber if m<=1000 else fourier)[m-1]
        for k,kind in enumerate(KIND):
            z=measured[:,j,k]
            mismatch=n[(z>CUT)!=truth[n]]
            assert len(mismatch)>0
            first=mismatch[0]
            twin=bool(truth[first] and (truth[first-2] or truth[first+2]))
            model=predict_first(kind,T,pairs)
            trials.append(dict(N=m,T=T,window=kind,first_error=first,score=z[first-2],
                first_type='twin' if twin else 'isolated prime' if truth[first] else 'composite',
                second_error=mismatch[1] if len(mismatch)>1 else '',
                two_line_first=model,two_line_agrees=int(first==model)))
            left,right=two_lines(kind,T,419,421)
            r=T*np.log(421/419)
            focus.append(dict(N=m,window=kind,T=T,phase=r,kernel=kernel(kind,r),
                model419=left,score419=z[417],score420=z[418],model421=right,score421=z[419]))
    write('prefixes.csv',trials)
    write('pair419.csv',focus)
    for k in KIND:
        rows=[r for r in trials if r['window']==k]
        print(k,'twin first',sum(r['first_type']=='twin' for r in rows),'two-line exact',sum(r['two_line_agrees'] for r in rows))
        if k=='Hann':
            print('exceptions',[(r['N'],r['first_error'],r['first_type'],r['two_line_first']) for r in rows if not r['two_line_agrees']])
    return trials,focus
if __name__=='__main__':study()
