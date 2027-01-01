"""Evaluate a frozen wave-speed and shape pair with a fixed-height outlet."""
from nodal import scan,np
from pathlib import Path
import csv,json,time,argparse

HERE=Path(__file__).resolve().parent
MESHES=[(5,20,6),(6,24,7)]
H=6.

def run(case,mesh):
    seed=case['seed']
    c=case['heights']
    law=case['law']
    scale=case['scale']
    nx,ny,p=mesh
    t=time.monotonic()
    print('Begin',seed,nx,ny,p,H,law,flush=True)
    for hi,count in [(32.,12),(36.,15),(42.,18)]:
        modes=scan(c,nx,ny,p,H,lo=5.,hi=hi,count=count,step=4.5,law=law)
        if len(modes)>=14:
            break
    if len(modes)<14:raise RuntimeError(f'Insufficient poles for {seed}')
    print('Done',seed,nx,ny,p,H,round(time.monotonic()-t,2),'sec',flush=True)
    return [(seed,nx,ny,p,H,scale,i+1,z.imag,-z.real,res,scale*z.imag,*law) for i,(z,res) in enumerate(modes)]

def score(records,out,labels):
    with labels.open() as f:
        target=np.array([float(r['target_hz']) for r in csv.DictReader(f)])[:14]
    if len(target)!=14: raise ValueError('Eight training and six test targets required.')
    prev={}
    with out.open('w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['seed','nx','ny','degree','H','scale','mode','imag','decay','residual','hz','p','q','r','target_hz','error_hz'])
        for recs in records:
            for row in recs:
                i=row[6]-1
                w.writerow([*row,target[i],row[10]-target[i]] if i<14 else [*row,'',''])
            seed=recs[0][0]; hz=np.array([row[10] for row in recs[:14]])
            print('Case',seed,'degree',recs[0][3])
            for label,sl in [('train',slice(0,8)),('test',slice(8,14))]:
                delta=(hz-target)[sl]
                print(label,'RMSE',np.mean(delta**2)**.5,'MAE',np.abs(delta).mean(),'max',max(abs(delta)),
                      'mesh change',max(abs(hz[sl]-prev[seed][sl])) if seed in prev else 'n/a')
            prev[seed]=hz

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root',type=Path,default=HERE.parent/'laws')
    parser.add_argument('--labels',type=Path,default=HERE.parent/'laws'/'reference_old.csv')
    parser.add_argument('--out',type=Path,default=HERE/'verification.csv')
    parser.add_argument('--case',choices=['all','circle','power','flex'],default='all')
    args=parser.parse_args()
    cases=[]
    if args.case in ('all','circle'):
        cases.append(dict(seed='control',heights=None,scale=1000.,law=[1.,0.,0.]))
    for kind in ['power','flex']:
        if args.case in ('all',kind):
            winner=json.loads((args.root/kind/'locked.json').read_text())[0]
            cases.append(winner)
    records=[run(case,mesh) for case in cases for mesh in MESHES]
    score(records,args.out,args.labels)

if __name__=='__main__': main()
