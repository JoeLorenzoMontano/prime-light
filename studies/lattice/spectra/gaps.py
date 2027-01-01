"""Diagnostic with known prime locations. Does the first collision move from 2 to 24?"""
from scores import *
import sys,csv
sys.path.insert(0,str(HOME.parent/'windows'))
from windows import kernel

def gap_rows():
    n=np.arange(2,10241)
    primes=n[labels(n)==1]
    with (HOME/'sweep.csv').open() as f:trials=list(csv.DictReader(f))
    for r in trials:
        mode=r['method']
        if mode not in ('wide','coded'):continue
        delta=24 if mode=='coded' else 2
        p=primes[(primes>=5)&np.isin(primes+delta,primes)]
        q=p+delta
        T=float(r['limit' if mode=='coded' else 'wide_limit'])
        effect=kernel(r['window'],T*np.log(q/p))
        factor=np.sqrt(p/q)*np.log(q)/np.log(p)
        x=np.r_[p,q]
        est=np.r_[1+factor*effect,1+effect/factor]
        f=int(r['first'])
        errs=x[est<=.75]
        pred=int(min(errs)) if len(errs) else None
        near=np.where(x==f)[0]
        # Sum both sides of each peak at increasing radii, using known prime neighbors.
        cols={}
        candidate=primes[(primes>=5)&(primes<=10000)]
        loc=np.where(candidate==f)[0]
        profile=np.ones(len(candidate))
        for step in range(1,11):
            for sign in [-1,1]:
                other=candidate+sign*step*delta
                ii=np.flatnonzero((other>=5)&np.isin(other,primes))
                a,b=candidate[ii],other[ii]
                profile[ii]+=np.sqrt(a/b)*np.log(b)/np.log(a)*kernel(r['window'],T*np.log(b/a))
            if step in [1,2,4,10]:
                bad=candidate[profile<=.75]
                cols[f'first_{step}']=int(min(bad)) if len(bad) else None
                cols[f'estimate_{step}']=profile[loc[0]] if len(loc) else None
        yield dict(**cols,window=r['window'],limit=r['limit'],method=mode,gap=delta,actual=f,has_neighbor=int(len(near)>0),
                   two_peak_first=pred,exact=int(pred==f),min_estimate_at_first=min(est[near]) if len(near) else None)
if __name__=='__main__':
    rows=list(gap_rows())
    write('gaps',rows)
    for w in ('Hann','Bartlett'):
        for k in ('wide','coded'):
            v=[r for r in rows if r['window']==w and r['method']==k]
            print(w,k,len(v),sum(x['has_neighbor'] for x in v),sum(x['exact'] for x in v),[sum(x['first_'+str(j)]==x['actual'] for x in v) for j in (1,2,4,10)])
