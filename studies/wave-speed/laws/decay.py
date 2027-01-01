"""Exploratory fit using eight frequencies plus a preference for common damping."""
from fit import *
def job(data):
    y=target
    x=np.r_[data['heights'],data['law']]
    lo,hi=LIMITS.T
    stages=[]
    for g,n in [((6.,9,36,33,7),18),((6.,11,42,36,8),9)]:
        tries=[]
        def residual(x):
            b,v=unpack(x)
            z=select(spectrum(b,g,v))[:8]
            if len(z)<8 or z[-1].imag>.96*g[3]:return np.full(16,30000.)
            k=(z.imag@y)/(z.imag@z.imag)
            err=z.imag*k-y
            spread=z.real/z.real.mean()-1
            res=np.r_[err,y.mean()*spread]
            tries.append((np.mean(res**2)**.5,x.copy(),k,np.mean(err**2)**.5,np.mean(spread**2)**.5))
            return res
        least_squares(residual,x,bounds=(lo,hi),diff_step=2.e-6,max_nfev=n,x_scale='jac',ftol=1.e-9,xtol=1.e-10)
        obj,x,k,err,std=min(tries,key=lambda r:r[0])
        stages.append(dict(**candidate(x,obj,k),freq_rms=err,decay_cv=std,calls=len(tries)))
    print('started',data['seed'],'score',obj,'freq',err,'cv',std,'law',x[6:],flush=True)
    return dict(**stages[-1],seed='d'+data['seed'][1:],stages=stages)
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('family',type=Path);ap.add_argument('out',type=Path)
    a=ap.parse_args();a.out.mkdir(exist_ok=False)
    data=json.loads((a.family/'locked.json').read_text())
    with ProcessPoolExecutor(max_workers=3) as pool:
        runs=list(pool.map(job,[data[j] for j in [0,3,8,13,16]]))
    runs.sort(key=lambda r:r['objective'])
    (a.out/'locked.json').write_text(json.dumps(runs,indent=2))
