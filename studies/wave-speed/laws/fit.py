"""Independent starts. Only the first eight labels are loaded in this program."""
import os
for var in ['OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS']:os.environ[var]='1'
import json, argparse,time
from guide import np,spectrum,select
from scipy.optimize import least_squares
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
root=Path(__file__).resolve().parent
target=np.loadtxt(root/'train.txt')
LOW=(6.,5,23,27,5)
MID=(6.,7,30,31,6)
HIGH=(6.,9,36,33,7)
RANK=(6.,12,43,37,8)
LIMITS=np.array([[.55,1.4]]*6+[[.0,2.0],[-.35,.35],[-.16,.16]])
def unpack(x):
    return x[:6],np.r_[x[6:],np.zeros(9-len(x))]
def evaluate(x,grid,y=target):
    c,v=unpack(x)
    z=select(spectrum(c,grid,v))
    tones=z.imag[:len(y)]
    if len(tones)<len(y) or tones[-1]>grid[3]*.96:
        return np.full_like(y,30000.),0.
    scale=(tones@y)/(tones@tones)
    return tones*scale-y,scale
def init(rng,n,k):
    lo,hi=LIMITS[:k].T
    a=rng.uniform(lo,hi,(n,k))
    m=len(a[::2])
    a[::2,:6]=rng.uniform(.65,1.3,(m,1))+rng.uniform(-.22,.22,(m,1))*np.linspace(-1.,1.,6)+rng.normal(0.,.045,(m,6))
    return np.clip(a,lo,hi)
def candidate(x,err,scale):
    c,v=unpack(x)
    return dict(heights=c.tolist(),law=v.tolist(),scale=float(scale),objective=float(err))
def search(args):
    seed,out,k,n,ngen=args
    rng=np.random.default_rng(seed)
    lo,hi=LIMITS[:k].T
    path=Path(out)/f'seed-{seed}'
    ledger=[]
    def cost(c,g):
        r,s=evaluate(c,g)
        ledger.append([len(ledger),g[1],np.mean(r*r)**.5,s,*c])
        return r
    def rank(A,g):return np.array([np.linalg.norm(cost(x,g)) for x in A])
    pop=init(rng,n,k)
    score=rank(pop,LOW)
    for i in range(ngen):
        top=pop[np.argsort(score)[:n//6]]
        base=top[rng.integers(len(top),size=n)]
        trial=pop+rng.uniform(.4,1.,(n,1))*(base-pop)+rng.uniform(.3,.77,(n,1))*(pop[rng.permutation(n)]-pop[rng.permutation(n)])
        trial+=rng.normal(0,.02*.83**i,(n,k))*(hi-lo)
        trial=np.where(rng.random((n,k))<.82,trial,pop)
        trial[:3]=init(rng,3,k)
        trial=np.clip(trial,lo,hi)
        s=rank(trial,LOW)
        change=s<score
        pop[change]=trial[change];score[change]=s[change]
    final=pop[np.argsort(score)[:12]]
    x=final[np.argmin(rank(final,MID))]
    phases=[]
    for grid,count in [(MID,25),(HIGH,14)]:
        start=len(ledger)
        least_squares(lambda x:cost(x,grid),x,bounds=(lo,hi),diff_step=2.e-5,max_nfev=count,ftol=2.e-9,xtol=2.e-9,x_scale='jac')
        best=min(ledger[start:],key=lambda r:r[2])
        x=np.array(best[4:])
        phases.append(candidate(x,best[2],best[3]))
    cost(x,RANK)
    record=dict(seed=seed,**candidate(x,*ledger[-1][2:4]),calls=len(ledger),stages=phases)
    flds='call,nx,rmse,scale,c0,c1,c2,c3,c4,c5,p,q,r'.split(',')
    np.savetxt(path.with_suffix('.csv'),ledger,comments='',header=','.join(flds[:4+k]),delimiter=',',fmt='%.14g')
    path.with_suffix('.json').write_text(json.dumps(record,indent=2))
    print(seed,len(ledger),record['objective'],record['law'],record['scale'],flush=True)
    return record

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('out',type=Path)
    ap.add_argument('--flex',action='store_true')
    ap.add_argument('--workers',type=int,default=3)
    ap.add_argument('--runs',type=int,default=12)
    ap.add_argument('--seed',type=int,default=2011)
    ap.add_argument('--pop',type=int,default=56)
    ap.add_argument('--gens',type=int,default=15)
    a=ap.parse_args()
    a.out.mkdir(exist_ok=False)
    t=time.monotonic()
    with ProcessPoolExecutor(max_workers=a.workers) as pool:
        results=list(pool.map(search,[(a.seed+j,a.out,9 if a.flex else 7,a.pop,a.gens) for j in range(a.runs)]))
    results.sort(key=lambda x:x['objective'])
    (a.out/'locked.json').write_text(json.dumps(results,indent=2))
    print('locked',a.out,time.monotonic()-t,flush=True)
