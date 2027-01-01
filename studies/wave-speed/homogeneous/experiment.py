"""Fit with one scale using only train.txt. Only score() reads test.txt."""
from control import np,flat,poles,select,TOP
from pathlib import Path
import argparse,csv,json
from scipy.stats import qmc

ROOT = Path(__file__).resolve().parent
TRAIN = np.loadtxt(ROOT/'train.txt')
GRIDS = [(6,12,15,6),(11,15,19,8),(16,18,21,8),(22,22,24,10)]
SEED = 799
N = 384

def rms(d):
    return float(np.sqrt(np.mean(d**2)))

def fit(z):
    x = z.imag[:8]
    scale = x@TRAIN/(x@x)
    return rms(scale*x-TRAIN),float(scale)

def search():
    box = .55+.85*qmc.LatinHypercube(6,seed=SEED).random(N)
    rng = np.random.default_rng(SEED)
    rows = []
    def evaluate(c,stage,source):
        z = select(poles(c,*GRIDS[stage]))
        count = int(np.sum(z.imag<.96*GRIDS[stage][2]))
        loss,scale = fit(z) if count>=8 else (30000.,0.)
        rows.append([len(rows),source,stage,count,loss,scale,*map(float,c)])
    for c in box:
        evaluate(c,0,'latin')
    print('Initial',min(r[4] for r in rows),flush=True)
    for radius in [.1,.05,.025,.0125]:
        parents = sorted(rows,key=lambda r:r[4])[:10]
        for r in parents:
            for _ in range(8):
                evaluate(np.clip(r[6:]+radius*rng.normal(size=6),.55,1.4),0,'local')
        print('Local',radius,min(r[4] for r in rows),flush=True)
    for stage,n in [(1,30),(2,8),(3,3)]:
        candidates = sorted((r for r in rows if r[2]==stage-1),key=lambda r:r[4])[:n]
        for r in candidates:
            evaluate(r[6:],stage,'refine')
        print(stage,min(r[4] for r in rows if r[2]==stage),flush=True)
    winner = min((r for r in rows if r[2]==3),key=lambda r:r[4])
    with open(ROOT/'search.csv','w',newline='') as f:
        w = csv.writer(f)
        w.writerow('id,source,grid,count_below_96pct_edge,train_rms_hz,scale,c0,c1,c2,c3,c4,c5'.split(','))
        w.writerows(rows)
    flat_rows = []
    for c in np.linspace(.55,1.4,8501):
        z = select(flat(c))
        loss,scale = fit(z)
        flat_rows.append([loss,scale,c])
    flatbest = min(flat_rows)
    info = dict(seed=SEED,latin=N,searches=len(rows)-41,unique=len(set(tuple(r[6:]) for r in rows)),
        min_count=min(r[3] for r in rows),failed=sum(r[3]<8 for r in rows),
        grids=GRIDS,winner=winner[0],heights=winner[6:],scale=winner[5],
        best_flat_height=flatbest[2],best_flat_scale=flatbest[1])
    print(info,flush=True)
    (ROOT/'locked.json').write_text(json.dumps(info,indent=2)+'\n')

CHECK = (30,25,25,11)

def score():
    lock = json.loads((ROOT/'locked.json').read_text())
    y = np.r_[TRAIN,np.loadtxt(ROOT/'test.txt')]
    result = {}
    records = []
    def add(name,z,scale):
        accepted = select(z)
        assert len(accepted)>=14
        v = accepted[:14]
        pred = scale*v.imag
        err = pred-y
        for i in range(14):
            records.append([name,i+1,'train' if i<8 else 'test',v[i].imag,
                            -v[i].real,y[i],pred[i],err[i]])
        result[name] = dict(scale=float(scale),train_rms_hz=rms(err[:8]),
          test_rms_hz=rms(err[8:]),test_mae_hz=float(np.mean(abs(err[8:]))),
          test_max_hz=float(max(abs(err[8:]))),ratio_8_to_1=float(v[7].imag/v[0].imag),
          selected_in_5_16=int(np.sum(accepted.imag<16.)))
        return v
    c = lock['heights']
    scale = lock['scale']
    winner = add('winner',poles(c,*GRIDS[-1]),scale)
    high = poles(c,*CHECK)
    held = add('check',high,scale)
    result['check'].update(max_change_hz=float(np.max(abs(held.imag-winner.imag))*scale),
        max_decay_change=float(np.max(abs(held.real-winner.real))),grid=CHECK)
    with open(ROOT/'modes.csv','w',newline='') as f:
        w = csv.writer(f)
        w.writerow(['imag','decay','selected','hz'])
        for z in high[(high.imag>4.)&(high.imag<16.)]:
            w.writerow([z.imag,-z.real,int(len(select(np.array([z])))>0),z.imag*scale])
    fixed = flat(1.)
    add('flat_one',fixed,fit(select(fixed))[1])
    add('flat_best',flat(lock['best_flat_height']),lock['best_flat_scale'])
    arc = np.sqrt(1.-(.5*np.arange(6)/5)**2)
    # Interpolate the circular arc in the Bernstein basis for a sanity comparison.
    from control import bernstein
    approx = np.linalg.solve(bernstein(np.arange(6)/5,5),arc)
    z = poles(approx,*GRIDS[-1])
    add('arc_interpolant',z,fit(select(z))[1])
    result['arc_interpolant']['heights'] = approx.tolist()
    result['target_ratio_8_to_1'] = float(y[7]/y[0])
    with open(ROOT/'predictions.csv','w',newline='') as f:
        w = csv.writer(f)
        w.writerow('model,index,split,imag,decay,target_hz,prediction_hz,error_hz'.split(','))
        w.writerows(records)
    (ROOT/'scores.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))

if __name__=='__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('step',choices=['train','score'])
    args = parser.parse_args()
    (search if args.step=='train' else score)()
