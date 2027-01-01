"""Score the locked training-only ranking. Preserve each winning clock calibration."""
import os
for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ[k]='1'
from wave import np,select,spectrum,shape
from pathlib import Path
import csv,json,argparse
from scipy.optimize import brentq
root=Path(__file__).resolve().parent
def rms(y):return float(np.sqrt(np.mean(y*y)))
def main(folder):
    frozen=json.loads((folder/'locked.json').read_text())
    y=np.r_[np.loadtxt(root/'train.txt'),np.loadtxt(root/'test.txt')]
    grid=np.linspace(0,1,2001)
    arc=shape(grid,None)[0]
    pred=[];rows=[];modes=[]
    def record(name,stage,p):
        for i in range(min(14,len(p))):pred.append([name,stage,i+1,'train' if i<8 else 'test',y[i],p[i],p[i]-y[i]])
        if len(p)<14:return {'name':name,'stage':stage,'failed':True}
        d=p[:14]-y
        value={'name':name,'stage':stage,'fit':rms(d[:8]),'test':rms(d[8:]),
               'test_mae':float(np.mean(abs(d[8:]))),'test_max':float(max(abs(d[8:])))}
        print(value,flush=True)
        return value
    for i,r in enumerate(frozen):
        best=r['stages'][-1]; c=best['heights']; scale=best['scale']; label=str(r['seed'])
        b=shape(grid,c)[0]
        diff=min(max(abs(b-arc)),max(abs(b[::-1]-arc)))
        z=spectrum(c,(8.4,14,55,42,8))
        a=select(z)
        b0=record(label,'check',scale*a.imag)
        b0.update(max_wall_distance=float(diff),scale=scale)
        rows.append(b0)
        if i==0:
            z=spectrum(c,(9.,18,68,43,10))
            a1=select(z)
            hi=record(label,'high',scale*a1.imag)
            hi['max_resolution_shift']=float(np.max(abs(a1[:14].imag-a[:14].imag))*scale)
            hi['max_decay_error']=float(max(abs(a1[:14].real+.75)))
            # Report the previously excluded weak modes in a broader window, not just the selected family.
            for t in z[(z.imag>5)&(z.imag<=31.)&(-z.real>0)&(-z.real<1.5)]:
                modes.append([scale*t.imag,-t.real,int(-t.real>.6)])
            unrestricted=record(label,'include_weak',scale*select(z,lower=0.).imag)
            print(hi)
    total=sum(x['calls'] for x in frozen)
    a=np.vstack([np.loadtxt(f,skiprows=1,delimiter=',')[:,4:] for f in folder.glob('seed-*.csv')])
    baselines=[]
    for name,c in [('unit arc',None),('linear ramp',np.linspace(1.,.8660254038,6))]:
        z=select(spectrum(c,(9.,18,68,43,10)))
        v=z.imag[:8];k=(v@y[:8])/(v@v)
        baselines.append(record(name,'reference',k*z.imag))
    ii=np.arange(1,15)
    affine=np.polyval(np.polyfit(ii[:8],y[:8],1),ii)
    baselines.append(record('linear in index','reference',affine))
    smooth=np.array([500*brentq(lambda t:t/(2*np.pi)*(np.log(t/(2*np.pi))-1)+.875-(i-.5),7,120) for i in ii])
    baselines.append(record('smooth count','reference',smooth))
    info=dict(fit_winner=frozen[0]['seed'],evaluations=total,unique=len(np.unique(a,axis=0)),
              near_arc=sum(v['max_wall_distance']<1e-4 for v in rows),starts=rows,
              refined=hi,all_slow=unrestricted,baselines=baselines)
    (folder/'scores.json').write_text(json.dumps(info,indent=2))
    for name,fields,data in [('predictions','seed,resolution,index,split,target_hz,prediction_hz,error_hz',pred),
                             ('modes','frequency_hz,decay,selected',modes)]:
        with (folder/(name+'.csv')).open('w',newline='') as f:
            w=csv.writer(f);w.writerow(fields.split(','));w.writerows(data)
if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('folder',type=Path)
    main(ap.parse_args().folder)
