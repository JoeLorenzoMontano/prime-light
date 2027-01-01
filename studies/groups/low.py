"""Extend the previous 60-position numerical ring archive down to height 0."""
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parent
RING=ROOT.parent/'ring'
sys.path.append(str(RING))
import ring
from phase import complex_channels
from ring import np
import csv

def save(path,rows):
    with open(path,'w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
        w.writeheader()
        w.writerows(rows)


def generate(tag):
    ch=complex_channels()
    obs=ring.signals(ch,tag,60)
    dt=ring.spec(tag)[0]
    rows=[]
    for k,(y,_) in obs.items():
        v=ring.response(y,len(ch[k]),tag)
        indices,=np.where(np.signbit(v[:-1])!=np.signbit(v[1:]))
        indices=indices[(indices*dt<10)]
        print(tag,k,len(indices),min(indices*dt,default=0),v[0],flush=True)
        assert not len(indices) or min(indices)>6
        off=np.arange(-5,7)
        p=np.linalg.solve(np.vander(off-.5,increasing=True),v[indices[:,None]+off].T)
        x=np.zeros(len(indices))
        for _ in range(7):
            x-=np.polynomial.polynomial.polyval(x,p,tensor=False)/np.polynomial.polynomial.polyval(x,np.polynomial.polynomial.polyder(p),tensor=False)
        t=(indices+.5+x)*dt
        rows.extend(dict(channel=k,height='%.13f'%h) for h in t if 0<h<=10)
    save(ROOT/('low_'+tag+'.csv'),rows)


if __name__=='__main__':
    for tag in 'AB':
        generate(tag)
