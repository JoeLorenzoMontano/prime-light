"""Sensitivity test. Disturb the fitted wall, then score without any recalibration."""
import os
for name in ['OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS']:os.environ[name]='1'
from wave import np,shape,select,spectrum
import csv, json,sys
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
folder=Path(sys.argv[1] if len(sys.argv)>1 else 'results')
best=json.loads((folder/'locked.json').read_text())[0]['stages'][-1]
c=np.array(best['heights'])
g=np.linspace(0,1,2001)
te=np.loadtxt(Path(__file__).parent/'test.txt')
def worker(arg):
    j,f,d=arg
    q=c+f*d
    s=select(spectrum(q,(8.4,14,55,42,8)))
    assert len(s)>=14 and s[13].imag<40
    r=s[8:14].imag*best['scale']-te
    return [j,f,*q,np.mean(r**2)**.5,max(abs(r))]
if __name__=='__main__':
    rng=np.random.default_rng(20261231)
    draws=rng.normal(size=(32,6))
    draws=np.array([d/max(abs(shape(g,d)[0])) for d in draws])
    levels=[1.e-5,1.e-4,1.e-3,1.e-2]
    with ProcessPoolExecutor(max_workers=3) as pool:
        rows=list(pool.map(worker,[(j,f,d) for f in levels for j,d in enumerate(draws)]))
    with (folder/'tolerance.csv').open('w',newline='') as o:
        w=csv.writer(o)
        w.writerow('direction,max_wall_offset,b0,b1,b2,b3,b4,b5,test_rmse_hz,worst_error_hz'.split(','))
        w.writerows(rows)
    for f in levels:
        a=[r[-2] for r in rows if r[1]==f]
        print(f,np.percentile(a,[0,25,50,75,100]))
