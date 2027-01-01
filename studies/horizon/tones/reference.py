"""Generate comparison values separately. No access to the wave-solver output."""
import numpy as np, mpmath as mp
from generate import frequency_samples,find
from pathlib import Path
def solve(step,offset,n):
    v=frequency_samples(limit=49000,step=step,N=2**25,alpha=np.pi/4-offset,M=n,U=5.2)
    return find(v,step)
if __name__=='__main__':
    a=solve(.0045,.00029,250);b=solve(.004,.00030,252)
    print('scans',len(a),len(b),a[-1],b[-1],min(np.diff(a)),min(np.diff(b)),flush=True)
    mp.mp.dps=25
    n=int(mp.nzeros(49000))
    assert n==len(a)==len(b) and n>60000
    print('worst index',np.argmax(abs(a-b))+1,'nzeros',n,'max error',max(abs(a-b)),'in new band',max(abs(a[50000:60000]-b[50000:60000])),flush=True)
    assert max(abs(a-b))<1.e-6
    np.savetxt(Path(__file__).parent/'reference.csv',np.column_stack([np.arange(50001,60001),a[50000:60000],b[50000:60000]]),header='rank,primary,other',comments='',delimiter=',',fmt=['%d','%.14f','%.14f'])
