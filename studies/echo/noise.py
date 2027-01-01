"""Independent complex noise on one detector, before differencing. No reference-guided fitting."""
from scan import *
from multiprocessing import get_context
def run(item):
    global rec
    level,seed=item
    u,y,lag=rec
    gen=np.random.default_rng(seed)
    z=(gen.normal(size=len(u))+1j*gen.normal(size=len(u)))/np.sqrt(2)
    v=y+level*np.sqrt(np.mean(abs(y)**2))*z
    x,f=difference((u,v,lag))
    s,c,r=mirror(x,f)
    row=dict(noise=level,seed=seed,weight=s,center=c,overlap=r)
    return row
if __name__=='__main__':
    rec=record()
    rows=[]
    with get_context('fork').Pool(3) as pool:
        rows=list(pool.imap(run,[(level,seed) for level in (.0001,.001,.01) for seed in range(114,126)]))
    save('noise',rows)
    for level in (.0001,.001,.01):
        a=[r['weight'] for r in rows if r['noise']==level]
        print(level,min(a),np.median(a),max(a))
