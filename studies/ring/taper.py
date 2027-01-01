"""Reuse the fixed-noise records. Fade out late samples when the ring is almost silent."""
import stress
from stress import *

def taper(ch,obs):
    a=spec('A')[2]
    out={}
    for k,(y,rms) in obs.items():
        q=len(ch[k]);u,_=bases(q,'A')
        decay=np.cos(2*a)*np.pi*np.exp(2*u)/q
        window=.5+.5*np.cos(np.pi*np.clip((decay-4)/4,0,1))
        # Apply this same window to the noise after its absolute scale is set in stress.noisy.
        out[k]=window
    return out
def one_taper(job):
    level,seed=job
    rng=np.random.default_rng(seed)
    ch,obs,ref,n=stress.ch,stress.obs,stress.ref,stress.n
    gate=taper(ch,obs)
    heights={}
    for k,(f,rms) in obs.items():
        q=len(ch[k]);u,_=bases(q,'A')
        power=np.exp((.5+int(ch[k][-1].real<0))*u)
        amp=np.sqrt(np.mean((rms/power)**2))*power
        eps=(rng.normal(size=len(f))+1j*rng.normal(size=len(f)))/np.sqrt(2.)
        heights[k]=roots(response(gate[k]*(f+level*eps*amp),q,'A'),'A')
    matched=sum(match(ref[k],heights[k]) for k in ref)
    y=readout(ch,heights,n)
    return dict(sites=stress.site,level=level,seed=seed,matched=matched,detected=sum(map(len,heights.values())),**stats(n,y))
if __name__=='__main__':
    rows=[]
    for m in [24,60]:
        setup(m)
        with get_context('fork').Pool(2) as p:
            todo=[(0.,3400)]+[(level,3400+i) for level in [.001,.01] for i in range(6)]
            for row in p.imap(one_taper,todo):
                rows.append(row)
                print(m,row['level'],row['first'],row['matched'],row['errors_10000'],flush=True)
    write('taper.csv',rows)
