"""Score frozen shapes. Changing H is treated as a change in the resonator."""
import os
for key in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):os.environ[key]='1'
from guide import np,spectrum,select,shape,velocity
import sys,json,csv
from pathlib import Path
root=Path(__file__).resolve().parent
def reference():
    return np.loadtxt(root/'reference_old.csv',delimiter=',',skiprows=1,usecols=2)
def rms(a):return np.mean(a*a)**.5
def save(fname,rows):
    with fname.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def report(d,y,grid,label,n=14):
    raw=spectrum(d['heights'],grid,d['law'])
    z=select(raw)
    z=z[z.imag<grid[3]*.96]
    f=d['scale']*z[:n].imag
    a=f-y[:len(f)]
    u=np.linspace(0,1,2001)
    expected=shape(u,None)[0];b=shape(u,d['heights'])[0]
    dist=min(max(abs(b-expected)),max(abs(b[::-1]-expected)))
    law=d['law'];h=grid[0]
    t=np.linspace(b.min(),h,2001)
    mismatch=max(abs(velocity(t,law)/t-1.))
    p,q,r=law
    kw=dict(seed=d['seed'],resolution=label,H=h)
    def metric(i,j):return float(rms(a[i:j])) if len(a)>=j else None
    row=dict(**kw,p=p,q=q,r=r,scale=d['scale'],wall_max=dist,relative_speed_max=mismatch,speed_2=velocity(2.,law),
             band_count=len(z),fit_1_8=metric(0,8),test_9_14=metric(8,14),max_9_14=max(abs(a[8:14])) if len(a)>=14 else None,
             rms_9_12=metric(8,12),rms_13_14=metric(12,14),rms_15_30=metric(14,30),rms_9_30=metric(8,30))
    details=[dict(**kw,tone=j+1,reference=y[j],predicted=f[j],error=a[j],decay=-z[j].real) for j in range(len(f))]
    return row,details
def score(folder):
    y=reference();locked=json.loads((folder/'locked.json').read_text())
    allscores=[];frequencies=[]
    for i,d in enumerate(locked):
        configs=[((6.,13,50,42,8),'check')]
        if i==0 or len(locked)<=6 or str(d['seed']).startswith('q'):
            configs.append(((6.,16,58,45,10),'fine'))
        for g,l in configs:
            s,f=report(d,y,g,l)
            print(folder,d['seed'],l,'fit %.7g'%s['fit_1_8'] if s['fit_1_8'] is not None else 'unavailable','test',s['test_9_14'],'speed at 2',s['speed_2'],flush=True)
            allscores.append(s);frequencies.extend(f)
    save(folder/'metrics.csv',allscores);save(folder/'predictions.csv',frequencies)
if __name__=='__main__':
    for folder in sys.argv[1:]:score(Path(folder))
