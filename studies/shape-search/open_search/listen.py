"""Can one microphone recover frequencies from samples only?
No known mode count or damping window in the readout. We reject growing exponentials.
"""
import os
for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'):os.environ[k]='1'
from wave import spectrum,np
from scipy.linalg import svd,eigvals,expm
from pathlib import Path
import csv,json,sys
DT=.032
N=720
LAG=300
START=10.
BANDS=(31,51)
GRIDS={'medium':(9.,18,68,43,10),'wide':(12.,23,100,66,14),'wider':(13.,28,118,75,16)}
def strike(c,grid):
    L,d=spectrum(c,grid,return_state=True)
    b=np.r_[np.zeros(len(d)),d]
    state=expm(START*L)@b
    step=expm(DT*L)
    y=[]
    for _ in range(N):
        y.append(b@state)
        state=step@state
    return np.array(y)
def listen(y,relative_floor=1.e-10):
    H=np.lib.stride_tricks.sliding_window_view(y,LAG+1)
    U,S,Vh=svd(H[:,:-1],full_matrices=False)
    # Conservative median threshold for noise. Neighboring entries overlap.
    # This is a heuristic. No assumed number of frequencies.
    cut=max(S[0]*relative_floor,4.*np.median(S))
    rank=sum(S>cut)
    A=(U[:,:rank].T@H[:,1:]@Vh[:rank].T)/S[:rank]
    z=np.log(eigvals(A))/DT
    return rank,sorted(z[(z.real<0)&(z.imag>5.)&(z.imag<51.)],key=lambda a:a.imag)
def run(folder):
    w=json.loads((folder/'locked.json').read_text())[0]['stages'][-1]
    c=w['heights'];s=w['scale']
    records=[]; traces=[]; modes=[]
    for name,grid in GRIDS.items():
        y=strike(c,grid)
        traces.extend([[name,j,START+j*DT,u] for j,u in enumerate(y)])
        for noise in [0,1.e-6,1.e-5,1.e-4,1.e-3,.01]:
            for seed in range(16 if noise else 1):
                v=y+np.std(y)*noise*np.random.default_rng(78000+seed).normal(size=N)
                rank,z=listen(v)
                records.append((name,noise,seed,rank,z))
                modes.extend([[name,noise,seed,rank,i+1,x.imag*s,-x.real] for i,x in enumerate(z)])
    def write(name,head,rows):
        with (folder/(name+'.csv')).open('w',newline='') as f:
            a=csv.writer(f);a.writerow(head.split(','));a.writerows(rows)
    write('trace','grid,index,time,velocity',traces)
    write('listened','grid,noise,trial,rank,index,frequency_hz,decay',modes)
    # Open the labels only after recording every inferred frequency.
    target=np.loadtxt(folder/'extension.csv',delimiter=',',skiprows=1,usecols=2)
    report=[]
    for name,noise,seed,rank,z in records:
        for band,count in zip(BANDS,[14,30]):
            if name=='medium' and band>31:continue
            est=np.array([x.imag*s for x in z if x.imag<band])
            rmse=maxerr=None
            if len(est)==count:
                e=est[8:]-target[8:count];rmse=np.mean(e**2)**.5;maxerr=max(abs(e))
            report.append([name,noise,seed,rank,band,len(est),rmse,maxerr])
    write('microphone','grid,noise,trial,rank,upper_imag,count,test_rmse_hz,test_max_hz',report)
    for name in GRIDS:
        for band in BANDS:
            for noise in sorted(set(r[1] for r in report)):
                q=[r for r in report if r[0]==name and r[1]==noise and r[4]==band]
                if not q:continue
                errs=[r[6] for r in q if r[6] is not None]
                print(name,band,noise,'range',min(r[5] for r in q),max(r[5] for r in q),'right count',len(errs),'of',len(q),'median rms',np.median(errs) if errs else '-')
if __name__=='__main__':run(Path(sys.argv[1] if len(sys.argv)>1 else 'results'))
