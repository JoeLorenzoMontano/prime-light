from pathlib import Path
import os
for name in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS','NUMEXPR_NUM_THREADS'):
    os.environ[name]='1'
import numpy as np
import sys
import runpy
root=Path.cwd()
P=runpy.run_path(str(root/'third'/'plan.py'))
sys.path.insert(0,str(root/'paired'))
from inputs import rates

def read():
    out=[]
    for j in (18,19):
        n,R,_=P['BANDS'][j]
        rows=P['sample'](j)
        lines=(root/'third'/f'lists{j}.txt').read_text().splitlines()[1:]
        assert len(rows)==len(lines)==n
        for (h,c,d),line in zip(rows,lines):
            H,A,x,k,*r=map(int,line.split())
            assert H==h and x*3==len(r)-22
            rr=[max(a,abs(b)) for a,b in zip(r[23::3],r[24::3])]
            assert len(rr)==x and rr==sorted(rr) and max(rr,default=0)<=R
            out.append((j,h,c,d,R,rr))
    return out

if __name__=='__main__':
    js=np.array([r[0] for r in read()],int)
    print('n by band',np.bincount(js))
