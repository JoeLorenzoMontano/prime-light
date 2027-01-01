"""Compare equal numbers of tones at nested upper limits. Shared candidate set, no fitting."""
from compare import *
from scores import score
import csv
LIMITS=np.r_[np.arange(350,1401,50),1420]
def candidates():
    x=np.arange(5,10001)
    return x[np.gcd(x,24)==1]
def multi(t,n,limits,window):
    ratio=t[:,None]/limits
    w=1-np.cos(2*np.pi*ratio) if window=='Hann' else 4*np.minimum(ratio,1-ratio)
    w*=2*np.pi*(ratio<=1)/limits
    return np.vstack([-np.sqrt(m[:,None])/np.log(m[:,None])*(np.cos(np.outer(np.log(m),t))@w)
                      for m in np.array_split(n,16)])
def trial(n,grid='A'):
    t=[data(k,grid) for k in NAMES]
    s=signs(n)
    long=np.loadtxt(HOME/'wide.csv',skiprows=1)
    counts=sum(np.searchsorted(u,LIMITS,side='right') for u in t)
    assert len(long)==counts[-1]
    for window in ['Hann','Bartlett']:
        X=[multi(u,n,LIMITS,window) for u in t]
        M=sum(x*v[:,None] for x,v in zip(X,s))/8
        P=M+(X[6]-X[7])*(s[7]-s[6])[:,None]/8
        ref=multi(long,n,long[counts-1],window)
        for j,h in enumerate(LIMITS):
            yield window,h,counts[j],long[counts[j]-1],dict(shared=X[0][:,j],coded=M[:,j],permuted=P[:,j],wide=ref[:,j])
def diagnostic(n,y,x):
    fail=(x>.75)!=(y==1)
    return dict(first=int(n[fail][0]) if fail.any() else None,
                errors_5000=int(sum(fail&(n<=5000))),errors_10000=int(sum(fail)),
                false_positives=int(sum(fail&(y!=1))))
def rows(n,y,s):
    return [dict(n=int(i),target=float(v),**{k:round(float(x[j]),10) for k,x in s.items()}) for j,(i,v) in enumerate(zip(n,y))]
def generate():
    n=candidates()
    tests=list(trial(n))
    y=labels(np.arange(2,10001))[n-2]
    stats=[]; robustness=[]
    for window,h,c,T,s in tests:
        for cut in (.55,.65,.75,.85,.95):
            def firsterr(k):
                errors=n[(s[k]>cut)!=(y==1)]
                return int(errors[0]) if len(errors) else 10001
            robustness.append(dict(window=window,limit=h,cut=cut,first_coded=firsterr('coded'),first_wide=firsterr('wide')))
        for key,x in s.items():
            item=dict(window=window,limit=h,total_tones=c,wide_limit=T,method=key,**diagnostic(n,y,x))
            stats.append(item)
            if h==1420:print(item)
        if h==1420 and window=='Hann':
            write('comparison',rows(n,y,s))
            assert max(abs(s['wide']-experiment(n)['wide']))<1e-9
    for w in ['Hann','Bartlett']:
        for col in ['first','errors_5000','errors_10000']:
            def coldata(k):return np.array([r[col] for r in stats if r['window']==w and r['method']==k])
            dif=coldata('coded')-coldata('wide')
            print(w,col, 'less equal greater',sum(dif<0),sum(dif==0),sum(dif>0))
    write('sweep',stats)
    write('robustness',robustness)
    n=np.arange(2,5001)
    r,s=score(n)
    print('Recovered periods',r)
    print('Sign failures at primes 32..1000')
    y=labels(n)
    for k,d,rule in r:
        sub=(n>31)&(n<=1000)&(y==1)
        print(k,sub.sum(),sum(np.sign(s[k][sub])!=[rule.get(int(i%d),0) for i in n[sub]]))
    write('readout',rows(n[:999],y[:999],s))
if __name__=='__main__': generate()
