"""Search and freeze 3D cavity parameters using only eight observations."""
import os
for name in ('OMP_NUM_THREADS','MKL_NUM_THREADS','OPENBLAS_NUM_THREADS'):
    os.environ[name]='1'
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from scipy.optimize import least_squares, differential_evolution
from scipy.stats import qmc
import numpy as np
import argparse,json,csv
from solver import BOUNDS,tones,box

def objective(freq,obs):
    scale=(freq@obs)/(freq@freq)
    return scale*freq-obs,scale

def rms(x): return np.sqrt(np.mean(x**2))

def local(seed,obs):
    search=qmc.Sobol(len(BOUNDS),scramble=True,seed=seed).random_base2(10)
    params=qmc.scale(search,BOUNDS[:,0],BOUNDS[:,1])
    history=[]
    scores=[]
    for p in params:
        scores.append(rms(objective(tones(p,9),obs)[0]))
    start=int(np.argmin(scores));p=params[start]
    history.append(dict(degree=9,stage="Sobol",training_rmse_hz=scores[start],
                        evaluations=len(params),params=p.tolist(),median_hz=float(np.median(scores))))
    for d,limit in [(9,85),(12,40),(16,12)]:
        calls=0
        def residual(x):
            nonlocal calls
            calls+=1
            return objective(tones(x,d),obs)[0]
        result=least_squares(residual,p,bounds=BOUNDS.T,max_nfev=limit,x_scale='jac',
                             ftol=2e-8,xtol=1e-9,gtol=1e-7,diff_step=2.e-5)
        p=result.x
        history.append(dict(degree=d,stage='least_squares',training_rmse_hz=rms(result.fun),
                            evaluations=calls,params=p.tolist(),optimizer_status=int(result.status)))
    e,s=objective(tones(p,20),obs)
    print(seed,'frozen',round(rms(e),3),'Hz',np.round(p,3),flush=True)
    return dict(seed=seed,history=history,params=p.tolist(),training_rmse_hz=rms(e),scale=s),np.c_[np.full(len(scores),seed),params,scores]

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('reference',help='path to cusp/extended.csv')
    ap.add_argument('--workers',type=int,default=2)
    args=ap.parse_args()
    with open(args.reference,encoding='utf-8') as f:
        ref=csv.DictReader(f)
        obs=500*np.array([float(next(ref)['reference']) for _ in range(8)])
    seeds=list(range(43201,43209))
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        results=list(pool.map(local,seeds,[obs]*len(seeds)))
    results,scores=zip(*results)
    np.savetxt('screen.csv',np.vstack(scores),fmt='%.12g',delimiter=',',
               header='seed,width,h0,slope_x,slope_y,cross,curve_x,curve_y,mixed,rmse_hz',comments='')
    base=differential_evolution(lambda v:rms(objective(box(*v),obs)[0]),BOUNDS[:2],tol=1e-9,
                                seed=5179,maxiter=200)
    e,s=objective(box(*base.x),obs)
    out=dict(training_hz=obs.tolist(),winner_seed=min(results,key=lambda r:r['training_rmse_hz'])['seed'],
             starts=results,box=dict(params=base.x.tolist(),scale=s,training_rmse_hz=rms(e)),
             affine_slope_intercept=np.polyfit(np.arange(1,9),obs,1).tolist())
    Path('frozen.json').write_text(json.dumps(out,indent=2)+'\n')
    print('winner',out['winner_seed'],'box',out['box'],flush=True)
if __name__=='__main__':main()
