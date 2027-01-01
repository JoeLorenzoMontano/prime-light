"""Further convergence on the newly learned wave law with a local outlet."""
from tm import scan,np
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
import csv,json
root=Path(__file__).resolve().parent
def calculate(item):
    H,nx,ny,p,hi=item
    fit=json.loads((root/'power_input.json').read_text())
    v=fit['law'][0]
    poles=scan(fit['heights'][::-1],nx,ny,p,H=H,hi=hi,power=v,count=17,step=3.6)
    z=np.array([z for z,r in poles if -z.real>.6])
    y=np.loadtxt(root.parent/'laws'/'reference_old.csv',skiprows=1,delimiter=',',usecols=2)
    f=fit['scale']*z.imag
    n=min(30,len(f));a=f[:n]-y[:n]
    print(item,'accepted',len(f),'test',np.mean(a[8:14]**2)**.5,'later',np.mean(a[14:]**2)**.5 if n>14 else None,flush=True)
    return [[H,nx,ny,p,hi,len(poles),len(f),j+1,y[j],f[j],a[j],-z[j].real] for j in range(n)]
if __name__=='__main__':
    jobs=[(6,6,24,7,32),(6,7,28,8,32),(9,7,31,7,52),(9,8,36,8,52)]
    with ProcessPoolExecutor(max_workers=2) as pool:
        with (root/'height_check.csv').open('w',newline='') as f:
            w=csv.writer(f);w.writerow('H,nx,ny,degree,upper,scanned,accepted,index,target,prediction,error,decay'.split(','))
            for rows in pool.map(calculate,jobs):
                w.writerows(rows);f.flush()
