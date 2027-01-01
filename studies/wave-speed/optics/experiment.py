"""Unrefitted comparison of TMz materials and terminations on the fixed arc."""
from pathlib import Path
import csv,json
from tm import scan,np

ROOT=Path(__file__).resolve().parent
CASES={
    'ideal':{}, 'contrast_6.9':{'contrast':6.9}, 'contrast_6.5':{'contrast':6.5},
    'contrast_6':{'contrast':6.}, 'contrast_5':{'contrast':5.}, 'contrast_4':{'contrast':4.},
    'contrast_3':{'contrast':3.}, 'uniform':{'contrast':1.},
    'short_5':{'H':5.},'short_4':{'H':4.},'short_3':{'H':3.},
    'loss_0.99':{'loss':.99},'loss_0':{'loss':0.},'load_0.99':{'load':.99},
    'metal_walls':{'pec':True}, 'closed':{'load':0.}
}
GRIDS={'coarse':(3,13,6),'fine':(4,17,6)}
def write(name,rows):
    with (ROOT/name).open('w',newline='') as out:
        w=csv.DictWriter(out,fieldnames=rows[0].keys())
        w.writeheader()
        w.writerows(rows)
def evaluate(name,params,grid,arc):
    h=params.get('H',6.)
    poles=scan(arc['heights'],*GRIDS[grid],**params)
    scale=arc['scale']
    rows=[]; f=[]; errors=[]
    for j,(z,r) in enumerate(poles,1):
        pick=.6 < -z.real <1.5
        if pick: f.append(scale*z.imag)
        scored=pick and len(f)<=14
        target=arc['targets'][len(f)-1] if scored else None
        if scored: errors.append(f[-1]-target)
        rows.append(dict(case=name,grid=grid,rank=j,frequency_hz=scale*z.imag,decay=-z.real,
                         accepted_rank=len(f) if pick else None,target_hz=target,
                         error_hz=errors[-1] if scored else None,residual=r))
    result=dict(case=name,grid=grid,H=h,contrast=params.get('contrast',(h/arc['heights'][-1])**params.get('power',1.)),
                loss=params.get('loss',1.),load=params.get('load',1.),
                wall='PEC' if params.get('pec') else 'PMC',total=len(poles),accepted=len(f),
                max_residual=max((r for z,r in poles),default=None))
    for label,begin,end in [('fit',0,8),('test',8,14)]:
        e=np.array(errors[begin:end])
        full=len(e)==end-begin
        result[label+'_rmse_hz']=float(np.sqrt(np.mean(e**2))) if full else None
        result[label+'_max_hz']=float(np.max(abs(e))) if full else None
    print(name,grid,len(poles),len(f),result['test_rmse_hz'],flush=True)
    return rows,result,np.array(f[:14])

def run():
    arc=json.loads((ROOT/'frozen.json').read_text())
    logs=[]; summary=[]; earlier={}
    for grid in GRIDS:
        for name,params in CASES.items():
            rows,info,f=evaluate(name,params,grid,arc)
            logs.extend(rows)
            old=earlier.get(name)
            shift=float(np.max(abs(old-f))) if old is not None and len(old)==len(f)==14 else None
            info['max_change_14_hz']=shift
            summary.append(info)
            earlier[name]=f
            write('resonances.csv',logs)
            write('metrics.csv',summary)
if __name__=='__main__':run()
