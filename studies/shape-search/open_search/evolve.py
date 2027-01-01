"""Multi-start search. Uses train.txt only. Run score.py separately on frozen results."""
import os
for key in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):
    os.environ[key]='1'
from wave import spectrum,select
import numpy as np
from scipy.optimize import least_squares
from pathlib import Path
import json, time, argparse
from concurrent.futures import ProcessPoolExecutor

root=Path(__file__).resolve().parent
Y=np.loadtxt(root/'train.txt')
COARSE=(4.7,5,22,27,5)
MID=(5.3,7,28,30,6)
FINE=(5.9,9,35,31,7)
BOUNDS=(.55,1.4)
def evaluate(c,settings):
    raw=select(spectrum(c,settings))
    x=raw.imag[:8]
    if len(x)<8 or x[-1]>settings[3]*.96:
        return np.full(8,30000.),0.
    scale=(x@Y)/(x@x)
    return x*scale-Y,scale

def initial(rng,n):
    a=rng.uniform(*BOUNDS,(n,6))
    # Half the population has correlated adjacent heights. Either slope is allowed.
    x=np.linspace(-1,1,6)
    a[::2]=rng.uniform(.64,1.31,(len(a[::2]),1))+rng.uniform(-.23,.23,(len(a[::2]),1))*x+rng.normal(0,.047,(len(a[::2]),6))
    return np.clip(a,*BOUNDS)

def run(arg):
    seed,out,n,gens=arg
    path=Path(out)/f'seed-{seed}'
    rng=np.random.default_rng(seed)
    track=[]; population=initial(rng,n)
    def test(c,fidelity):
        delta,scale=evaluate(c,fidelity)
        rms=float(np.linalg.norm(delta)/np.sqrt(8))
        track.append([len(track),fidelity[1],rms,scale,*c])
        return delta
    def rank(p,h):
        return np.array([np.linalg.norm(test(c,h)) for c in p])
    score=rank(population,COARSE)
    for i in range(gens):
        # Current to elite + population difference, random restarts and crossover.
        elite=population[np.argsort(score)[:max(4,n//6)]]
        base=elite[rng.integers(len(elite),size=n)]
        perturb=(population[rng.permutation(n)]-population[rng.permutation(n)])
        new=population+rng.uniform(.4,1.,(n,1))*(base-population)+rng.uniform(.3,.77,(n,1))*perturb
        new+=rng.normal(0,.018*(.83**i),(n,6))
        new=np.where(rng.random(new.shape)<.82,new,population)
        new[:3]=initial(rng,3)
        new=np.clip(new,*BOUNDS)
        score2=rank(new,COARSE)
        win=score2<score
        population[win]=new[win];score[win]=score2[win]
    shortlist=population[np.argsort(score)[:12]]
    sr=rank(shortlist,MID)
    best=shortlist[sr.argmin()]
    stages=[dict(stage='evolution',heights=best.tolist(),train_rmse=float(sr.min()/np.sqrt(8)))]
    for name,h,limit in [('middle',MID,24),('fine',FINE,14)]:
        # Keep the best training evaluation, even if a finite difference crossed a mode boundary.
        ix=len(track)
        sol=least_squares(lambda c:test(c,h),best,bounds=BOUNDS,diff_step=2.e-5,
                          max_nfev=limit,ftol=2.e-9,xtol=2.e-9,x_scale='jac')
        pick=min(track[ix:],key=lambda row:row[2])
        best=np.array(pick[4:])
        stages.append(dict(stage=name,heights=best.tolist(),train_rmse=pick[2],scale=pick[3]))
        if name=='middle':
            path.with_suffix('.middle').write_text(json.dumps(stages,indent=2))
    res=dict(seed=int(seed),stages=stages,calls=len(track),unique_shapes=len(np.unique(np.asarray(track)[:,4:],axis=0)))
    np.savetxt(path.with_suffix('.csv'),track,delimiter=',',header='call,nx,train_rmse_hz,scale_hz,b0,b1,b2,b3,b4,b5',comments='',fmt='%.13g')
    path.with_suffix('.json').write_text(json.dumps(res,indent=2))
    print(seed,len(track),stages[-1],flush=True)
    return res

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--workers',type=int,default=4)
    parser.add_argument('--out',default='new_search')
    parser.add_argument('--seeds',type=int,default=12)
    parser.add_argument('--pop',type=int,default=64)
    parser.add_argument('--generations',type=int,default=16)
    a=parser.parse_args()
    t=time.monotonic()
    folder=Path(a.out);folder.mkdir(exist_ok=False)
    with ProcessPoolExecutor(max_workers=a.workers) as pool:
        res=list(pool.map(run,[(1021+i,a.out,a.pop,a.generations) for i in range(a.seeds)]))
    res.sort(key=lambda v:v['stages'][-1]['train_rmse'])
    (folder/'locked.json').write_text(json.dumps(res,indent=2))
    print('Frozen in training order',folder/'locked.json','seconds',time.monotonic()-t)
