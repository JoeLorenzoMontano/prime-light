"""Synthesize crossings from grid positions. No stored frequencies or prime labels."""
import os
for key in ('OMP_NUM_THREADS','MKL_NUM_THREADS','OPENBLAS_NUM_THREADS'):
    os.environ[key]='1'
from pathlib import Path
import sys
import math
import time
HERE=Path(__file__).resolve().parent
SPECTRA=HERE.parents[1]/'lattice'/'spectra'
sys.path.insert(0,str(SPECTRA))
from geometry import GRIDS, LIMIT, trace, extract, np

DIRECTIONS=((0,2),(3,1),(3,-1))


def slots(m):
    """Residues admitting the inverse Y=mX+iW. Opposite steps reverse the edge."""
    table={}
    for a,b in DIRECTIONS:
        for i in range(1,m):
            key=(a*i%m,b*i%m)
            if key in table:
                raise ValueError('Parent edges overlap')
            table[key]=(a,b,i)
    return table


def shells(m,cap):
    # m=1 is the ordinary unmarked rectangle. Twisting by m scales the
    # self-reciprocal theta variable by m relative to the plain rectangle.
    area=m*math.sqrt(3)
    end=math.floor(cap*area)
    x,y=np.ogrid[-math.isqrt(end):math.isqrt(end)+1,-math.isqrt(end//3):math.isqrt(end//3)+1]
    n=x*x+3*y*y
    keep=(n>0)&(n<=end)
    weights=np.ones(n.shape,dtype=np.int64)
    if m!=1:
        eligible=np.zeros((m,m),dtype=bool)
        for pair in slots(m):
            eligible[pair]=True
        weights[eligible[x%m,y%m]]=-1
        weights[n%m==0]=0
    counts=np.bincount(n[keep],weights=weights[keep],minlength=end+1).astype(np.int64)
    j=np.flatnonzero(counts)
    return j/area,counts[j]


def signal(m,grid):
    dt,lg,tilt,cut=GRIDS[grid]
    h=2*np.pi/(2**lg*dt)
    u=h*np.arange(int(10/h)+1)
    z=u+1j*(np.pi/2-tilt)
    a=np.pi*np.exp(z)
    r,counts=shells(m,cut/a[0].real)
    val=np.zeros(len(z),complex)
    for j in range(0,len(z),32):
        n=np.searchsorted(r,cut/a[j].real,side='right')
        if not n:
            break
        arg=a[j:j+32,None]*r[:n]
        val[j:j+32]=(arg*(arg-2)*np.exp(-arg))@counts[:n]
    return trace(h*np.exp(z/2)*val,grid)


def run(grid,m):
    start=time.monotonic()
    dt=GRIDS[grid][0]
    vals=signal(m,grid)
    roots,raw=extract(vals,dt)
    print(grid,m,'bins',raw,'refined',len(roots),'min gap',min(np.diff(roots)),
          'seconds',round(time.monotonic()-start,1),flush=True)
    return roots


if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser()
    p.add_argument('--grid',choices=['A','B'])
    p.add_argument('--scale',type=int,choices=[1,5,7])
    p.add_argument('--output',type=Path,required=True)
    args=p.parse_args()
    args.output.mkdir(parents=True,exist_ok=True)
    for g in ([args.grid] if args.grid else GRIDS):
        for m in ([args.scale] if args.scale else (1,5,7)):
            np.savetxt(args.output/f'roots{m}_{g}.csv',run(g,m),header='height',
                       comments='',fmt='%.14f')
