"""Extend the *unchanged* fit and its clock to the first 30 heights."""
import os
for key in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):
    os.environ[key]='1'
from wave import np,select,spectrum
from pathlib import Path
import json, csv, sys
import mpmath as mp
folder=Path(sys.argv[1] if len(sys.argv)>1 else 'results')
best=json.loads((folder/'locked.json').read_text())[0]['stages'][-1]
c=best['heights']
scale=best['scale']
N=30
high=(13.,26,114,65,12)
def solve(c,s,grid):
    z=spectrum(c,grid)
    a=select(z)[:N]
    print(grid,len(a),a[-1],flush=True)
    assert len(a)==N
    return a.imag*s,-a.real,z
med,_,_=solve(c,scale,(13.,22,107,63,11))
p,d,z=solve(c,scale,high)
circle,_,_=solve(None,1000.,high)
mp.mp.dps=25
t=np.array([float(mp.im(mp.zetazero(i+1))*500) for i in range(N)])
with (folder/'extension.csv').open('w',newline='') as f:
    w=csv.writer(f)
    w.writerow('index,split,target_hz,predicted_hz,error_hz,decay,grid_shift_hz,exact_arc_error_hz'.split(','))
    for i in range(N):
        w.writerow([i+1,('fit' if i<8 else 'test' if i<14 else 'extension'),t[i],p[i],p[i]-t[i],d[i],p[i]-med[i],circle[i]-t[i]])
for s in (slice(8),slice(8,14),slice(14,None),slice(8,None)):
    e=p[s]-t[s]
    print(s,'RMSE, max, max shift, max circle error, range of decays',np.mean(e**2)**.5,max(abs(e)),max(abs(p[s]-med[s])),max(abs(circle[s]-t[s])),min(d[s]),max(d[s]))
for lo in [.0,.501,.51,.55,.6,.65,.7,.74]:
    a=select(z,lo).imag[:N]*scale
    print(lo,np.mean((a[8:]-t[8:])**2)**.5)
