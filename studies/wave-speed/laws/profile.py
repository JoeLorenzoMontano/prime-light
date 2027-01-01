"""Profile speed curvature q while fitting the wall, exponent and clock. No test labels."""
from fit import *
from scipy.optimize import least_squares
FINE=(6.,11,42,36,8)
def refine(x,q):
    lo,hi=LIMITS[:7].T
    record=[]
    for grid,n in [(HIGH,18),(FINE,9)]:
        trials=[]
        def f(x):
            r,k=evaluate(np.r_[x,q],grid)
            trials.append((np.mean(r**2)**.5,x.copy(),k))
            return r
        least_squares(f,x,bounds=(lo,hi),max_nfev=n,diff_step=2.e-6,ftol=1e-11,xtol=1e-10,x_scale='jac')
        err,x,s=min(trials,key=lambda t:t[0])
        record.append(dict(**candidate(np.r_[x,q],err,s),calls=len(trials)))
    return dict(**record[-1],middle=record[0])
def branch(job):
    sign,path,init=job
    x=np.r_[init['heights'],init['law'][0]]
    out=[]
    for q in [.0001,.0005,.001,.002,.005,.01,.02,.04]:
        v=refine(x,q*sign)
        if v['objective']<1.: x=np.r_[v['heights'],v['law'][0]]
        out.append(v)
        print('curvature',q*sign,v['objective'],v['scale'],v['law'][0],flush=True)
        (path/('branch%d.json'%sign)).write_text(json.dumps(out,indent=2))
    return out
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('source',type=Path);ap.add_argument('path',type=Path)
    args=ap.parse_args();args.path.mkdir(exist_ok=False)
    seed=json.loads((args.source/'locked.json').read_text())[0]
    center=refine(np.r_[seed['heights'],seed['law'][0]],0.)
    with ProcessPoolExecutor(max_workers=2) as pool:
        left,right=pool.map(branch,[(-1,args.path,center),(1,args.path,center)])
    data=left[::-1]+[center]+right
    for j,x in enumerate(data):x.update(seed='q%02d'%j)
    (args.path/'locked.json').write_text(json.dumps(data,indent=2))
