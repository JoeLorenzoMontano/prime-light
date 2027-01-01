"""Create all held-out numerical predictions without access to a prime table."""
from spectral import *
import argparse
from concurrent.futures import ProcessPoolExecutor
import hashlib

SETTINGS={'forty':(60000,1.4,.15),'six':(50000,1.7,.21)}
FIRST=30001

def compute(args):
    name,tag,control,ns=args
    cap,angle,width=SETTINGS[name]
    styles=[(name,width)] if control else [(name,width),('point',width),('hann',0)]
    ys,count=signal(ns,1420,styles,tag,control=control,cap=angle)
    power,aux=corrections(ns,1420,styles,tag,cap=angle)
    assert count==24843
    y=ys-power-aux
    if control:
        return y[:,0]
    return np.column_stack([ys[:,0],power[:,0],aux[:,0],y[:,0],y[:,1],y[:,2]])


def generate(folder,workers):
    folder.mkdir(parents=True,exist_ok=True)
    manifest=[]
    with ProcessPoolExecutor(max_workers=workers) as pool:
        for name,(stop,_,_) in SETTINGS.items():
            ns=np.arange(FIRST,stop+1)
            ns=ns[np.gcd(ns,Q)==1]
            chunks=np.array_split(ns,workers)
            arrays=[]
            for tag,control in [('A',False),('B',False),('A',True)]:
                jobs=[(name,tag,control,g) for g in chunks]
                arr=np.concatenate(list(pool.map(compute,jobs)))
                arrays.append(arr)
                print(name,tag,control,len(ns),flush=True)
            out=folder/(name+'.csv')
            a,b,c=arrays
            np.savetxt(out,np.column_stack([ns,a,b[:,3],c]),delimiter=',',comments='',
                       header='n,raw,powers,induced,estimate,point,hann,grid_b,scrambled',
                       fmt=['%d']+['%.11f']*8)
            manifest.append(hashlib.sha256(out.read_bytes()).hexdigest()+'  '+out.name)
        (folder/'predictions.sha256').write_text('\n'.join(manifest)+'\n')
        n,y=small()
        np.savetxt(folder/'bases.csv',np.c_[n,y],header='n,hann',delimiter=',',comments='',fmt=['%d','%.12f'])


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('out',type=type(ROOT))
    p.add_argument('--workers',type=int,default=1)
    a=p.parse_args()
    generate(a.out,a.workers)
