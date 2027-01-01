"""Run only after locking both real and shuffled fits. Control with fixed training endpoints."""
from wave import spectrum,select,np,shape
import sys,json,csv
from pathlib import Path
root=Path(__file__).resolve().parent
a,b=[Path(t) for t in sys.argv[1:3]] if len(sys.argv)>1 else [root/'results',root/'scrambled']
data=lambda p:json.loads((p/'locked.json').read_text())
real={x['seed']:x['stages'][-1] for x in data(a)}
tr=np.loadtxt(root/'train.txt')
te=np.loadtxt(root/'test.txt')
out=[]
u=np.linspace(0,1,2001)
arc=shape(u,None)[0]
for item in data(b):
    s=item['seed']
    v=item['stages'][-1]
    c=v['heights']
    z=select(spectrum(c,(8.4,14,55,42,8)))
    y=np.array(item['target_hz'])
    assert np.allclose(np.sort(np.diff(y)),np.sort(np.diff(tr)))
    h=shape(u,c)[0]
    diff=min(max(abs(h-arc)),max(abs(h[::-1]-arc)))
    p=z.imag*v['scale']
    def rms(x):return np.mean(x**2)**.5
    e=rms(p[:8]-y) if len(p)>=8 else None
    f=rms(p[8:14]-te) if len(p)>=14 and p[13]/v['scale']<40 else None
    out.append([s,real[s]['train_rmse'],v['train_rmse'],e,f,diff])
print(np.array(out))
with (b/'compare.csv').open('w',newline='') as f:
    w=csv.writer(f);w.writerow('seed,real_fit_objective,shuffled_fit_objective,shuffled_checked_fit_hz,shuffled_checked_test_hz,arc_distance'.split(','));w.writerows(out)
print(np.median(np.array(out,dtype=float),axis=0))
