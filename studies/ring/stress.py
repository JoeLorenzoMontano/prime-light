"""Inject noise into projected probe records before transforming or locating crossings."""
from evaluate import *
import time
from multiprocessing import get_context

def match(x,y,tol=.01):
    i=j=count=0
    while i<len(x) and j<len(y):
        diff=x[i]-y[j]
        if abs(diff)<tol:i+=1;j+=1;count+=1
        elif diff<0:i+=1
        else:j+=1
    return count

def noisy(ch,obs,level,seed,gain,tag='A'):
    rng=np.random.default_rng(seed)
    out={}
    for k,(f,rms) in obs.items():
        q=len(ch[k]);u,_=bases(q,tag)
        if gain=='fixed':
            # Replace the instantaneous spatial RMS by the RMS over this entire record.
            power=np.exp((.5+int(ch[k][-1].real<0))*u)
            rms=np.sqrt(np.mean((rms/power)**2))*power
        eps=(rng.normal(size=len(f))+1j*rng.normal(size=len(f)))/np.sqrt(2.)
        out[k]=roots(response(f+level*eps*rms,q,tag),tag)
    return out

def setup(m):
    global ch,obs,ref,n,site
    site=m
    ch=channels() if m==24 else complex_channels()
    obs=signals(ch,'A',m)
    ref=load('heights_A' if m==24 else 'phase_A')
    n=candidates(10500)
def one(job):
    gain,level,seed=job
    if gain in ('fixed','tracking'):
        heights=noisy(ch,obs,level,seed,gain)
    else:
        ctrl=signals(ch,'A',site,**{gain:level})
        heights={k:roots(response(y,len(ch[k]),'A'),'A') for k,(y,_) in ctrl.items()}
    matched=sum(match(ref[k],heights[k]) for k in ref)
    total=sum(map(len,ref.values()))
    count=sum(map(len,heights.values()))
    y=readout(ch,heights,n)
    score=lambda j:float(y[np.where(n==j)[0][0]])
    return dict(sites=site,model=gain,level=level,seed=seed,detected=count,matched=matched,
        unmatched_reference=total-matched,unmatched_observed=count-matched,
        s419=score(419),s4153=score(4153),s10151=score(10151),**stats(n,y))

def run(m,seeds=6):
    started=time.time()
    setup(m)
    todo=[(model,x,3400+i) for model in ['fixed','tracking'] for x in [.00001,.0001,.001,.01] for i in range(seeds)]
    todo+=[('detune',x,418) for x in [1e-6,1e-5,1e-4,.001]]+[('spread',x,0) for x in [1e-5,1e-4,.001,.01]]
    todo+=[('scramble',1,24)]
    with get_context('fork').Pool(3) as pool:
        rows=[]
        for row in pool.imap(one,todo):
            rows.append(row)
            print(len(rows),m,row['model'],row['level'],row['unmatched_reference'],row['first'],row['errors_10000'],round(time.time()-started,1),flush=True)
    write(f'noise{m}.csv',rows)
if __name__=='__main__':
    for m in [24,60]:run(m)
