"""Sensitivity on nested sub-bands. The other limits were examined after 1,420."""
from evaluate import *
from forecast import neighbors
LIMITS=np.r_[np.arange(350,1401,50),1420]
def scores(ch,heights,n):
    out=np.zeros((len(n),len(LIMITS)))
    for k,w in ch.items():
        t=heights[k]
        ratio=t[:,None]/LIMITS
        windows=(1-np.cos(2*np.pi*ratio))*(ratio<=1)
        for j in range(0,len(n),300):
            ii=slice(j,j+300)
            x=n[ii]
            arg=np.outer(np.log(x),t)
            zz=w[x%len(w),None]
            out[ii]+=zz.real*(np.cos(arg)@windows)
            if np.any(w.imag):out[ii]+=zz.imag*(np.sin(arg)@windows)
    return out*(-2*np.pi/len(ch)/LIMITS)*np.sqrt(n[:,None])/np.log(n[:,None])
def test():
    n=candidates(14000)
    rows=[]
    for m,ch,z in [(24,channels(),load('heights_B')),(60,complex_channels(),load('phase_B'))]:
        y=scores(ch,z,n)
        ok=truth(15000)
        for i,T in enumerate(LIMITS):
            pred=neighbors(m,T)[-1]
            errs=n[(y[:,i]>.75)!=ok[n]]
            first=errs[0]
            k=pred['first']
            rows.append(dict(sites=m,limit=T,predicted=k,actual=first,match=int(k==first),
                           estimate=pred['estimate'],measured_at_prediction=y[np.searchsorted(n,k),i],
                           neighbor_below=int(ok[first-m]),neighbor_above=int(ok[first+m])))
        v=rows[-len(LIMITS):]
        print(m,len(v),sum(r['match'] for r in v),sum(r['neighbor_above'] or r['neighbor_below'] for r in v),[(r['limit'],r['predicted'],r['actual']) for r in v if not r['match']],flush=True)
    write('transfer.csv',rows)
if __name__=='__main__':test()
