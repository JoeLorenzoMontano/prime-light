"""Recompute two selected surfaces and one control using local finite elements."""
from nodal import base,scan,np
from pathlib import Path
import csv,json,time,argparse
from concurrent.futures import ProcessPoolExecutor

def select_cases(frozen):
    x=np.linspace(0,.5,1001)
    winner=frozen[0]
    a=base(x,winner['stages'][-1]['heights'])[0]
    for other in frozen[1:]:
        b=base(x,other['stages'][-1]['heights'])[0]
        if min(max(abs(a-b)),max(abs(a-b[::-1])))>.001:
            return [(str(row['seed']),row['stages'][-1]['heights'],row['stages'][-1]['scale']) for row in (winner,other)]
    raise ValueError('No distinct solution found')

def run(item):
    seed,c,scale,nx,ny,p,H=item
    t=time.monotonic()
    print('Begin',seed,nx,ny,p,H,flush=True)
    modes=scan(c,nx,ny,p,H,lo=5.,hi=32.,count=12,step=4.5)
    if len(modes)<14:
        modes=scan(c,nx,ny,p,H,lo=5.,hi=36.,count=14,step=4.5)
    if len(modes)<14:raise RuntimeError(f'Insufficient poles for {seed}')
    print('Done',seed,nx,ny,p,H,round(time.monotonic()-t,2),'sec',flush=True)
    return [(seed,nx,ny,p,H,scale,i+1,z.imag,-z.real,res,scale*z.imag) for i,(z,res) in enumerate(modes)]

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root',default=str(Path(__file__).resolve().parent.parent/'open_search'))
    parser.add_argument('--out',default='verification.csv')
    parser.add_argument('--workers',type=int,default=1)
    args=parser.parse_args()
    root=Path(args.root); out=Path(args.out)
    locked=json.loads((root/'results'/'locked.json').read_text())
    cases=select_cases(locked)+[('control',None,1000.)]
    tasks=[(*case,*mesh) for mesh in [(5,20,6,8.4),(6,24,7,8.8)] for case in cases]
    print('Frozen candidates and scale',cases,flush=True)
    # Entire solve uses only candidate heights and locked conversion scales.
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        records=list(pool.map(run,tasks))
    # Open labels only after all solves have returned.
    target=np.r_[np.loadtxt(root/'train.txt'),np.loadtxt(root/'test.txt')][:14]
    if len(target)!=14: raise ValueError('Eight training and six test targets required.')
    prev={}
    with out.open('w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['seed','nx','ny','degree','H','scale','mode','imag','decay','residual','hz','target_hz','error_hz'])
        for recs in records:
            for row in recs:
                i=row[6]-1
                w.writerow([*row,target[i],row[-1]-target[i]] if i<14 else [*row,'',''])
            seed=recs[0][0]; hz=np.array([row[-1] for row in recs[:14]])
            print('Case',seed,'degree',recs[0][3])
            for label,sl in [('train',slice(0,8)),('test',slice(8,14))]:
                delta=(hz-target)[sl]
                print(label,'RMSE',np.mean(delta**2)**.5,'MAE',np.abs(delta).mean(),'max',max(abs(delta)),
                      'mesh change',max(abs(hz[sl]-prev[seed][sl])) if seed in prev else 'n/a')
            prev[seed]=hz
if __name__=='__main__': main()
