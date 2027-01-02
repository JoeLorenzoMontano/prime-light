"""Risk-set residual against the individual-model clock, with right censoring."""
import os
for name in ('MKL_NUM_THREADS','OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','NUMEXPR_NUM_THREADS'):
    os.environ[name]='1'
from pathlib import Path
from math import sqrt
import numpy as np
from scipy.stats import kstwo
B=49999
RNG=202701014557
def ks_cover(c,event):
    """Sum min(t,c) expectation. Censored entries labeled 1 contribute only at left limit."""
    n=len(c)
    srt=np.sort(c)
    cum=np.r_[0,srt.cumsum()]
    def evaluate(U,report=False):
        U=np.sort(U,axis=-1)
        idx=np.searchsorted(srt,U)
        E=cum[idx]+U*(n-idx)
        before=np.arange(n)-E
        after=np.where(U==1,-np.inf,before+1)
        if report:
            i=np.argmax(after)
            y=np.argmin(before)
            winner=after[i]>=-before[y]
            m=i if winner else y
            print('  max positive',after[i],'time',U[i],'max negative',before[y],'time',U[y])
            print('  peak observed, expected, n',m+int(winner),E[m],n)
        return np.maximum(after.max(axis=-1),-before.min(axis=-1))
    obs=np.full(n,1.)
    obs[:len(event)]=event
    D=evaluate(obs,True)
    return D,evaluate

def one_sample(tag,U):
    u=np.sort(U)
    n=len(u)
    gap=(np.arange(n)+1)-n*u
    i=np.argmax(gap)
    j=np.argmin(gap)
    best=max(gap[i],1-gap[j])
    print(' ',tag,'n',n,'D',best/n,'p',kstwo.sf(best/n,n),'positive',gap[i],'u',u[i],'negative',gap[j]-1,'u',u[j])

def assess(order,band=0,simulate=True):
    data=np.load(Path(__file__).with_name(f'curve{order}.npz'))
    js,x,caps,first,hit,lam=[data[k] for k in ('js','x','caps','first','hit','labels')]
    mask=(js==band) if band else js>0
    covered=(x>0)&mask
    n=mask.sum()
    c=-np.expm1(-caps[mask])
    e=-np.expm1(-first[mask[x>0]])
    ai=first[mask[x>0]]/caps[covered]
    multi=lam[mask[hit]]/caps[hit[mask[hit]]]
    print('ORDER',order,'band',band, 'n',n,'A',x[mask].sum(),'lambda',caps[mask].sum(),'covered',covered.sum(),'model',c.sum(),flush=True)
    print('  totals z',(x[mask].sum()-caps[mask].sum())/sqrt(caps[mask].sum()),(covered.sum()-c.sum())/sqrt(np.dot(c,1-c)))
    D,ev=ks_cover(c,e)
    print('  censored max discrepancy fraction',D/n)
    one_sample('first conditioned',1-(1-ai)**x[covered])
    one_sample('all conditioned',multi)
    if simulate:
        rng=np.random.Generator(np.random.PCG64(RNG+band))
        null=[]
        for start in range(0,B,96):
            draws=rng.random((min(B-start,96),n))
            null.extend(ev(np.where(draws<=c,draws,1.)))
        null=np.asarray(null)
        count=np.count_nonzero(null>=D-1e-10)
        print('  censored simulated (reps, exceed, p, fraction95)',B,count,(count+1)/(B+1),np.quantile(null,.95)/n)
if __name__=='__main__':
    for m,j,s in [(32,0,False),(96,0,False),(64,0,True),(64,18,True),(64,19,True)]:
        assess(m,j,s)
