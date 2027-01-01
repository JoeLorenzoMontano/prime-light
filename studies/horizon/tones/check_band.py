"""Independent numerical reference for the fresh band. Two contour-shifted Fourier scans."""
import numpy as np, mpmath as mp
from generate import frequency_samples,find
from pathlib import Path
def solve(step,offset,n):
    v=frequency_samples(limit=59002,step=step,N=2**25,alpha=np.pi/4-offset,M=n,U=5.2)
    z=find(v,step)
    return z[z<=59000]
if __name__=='__main__':
    a=solve(.0045,.000251,271);b=solve(.004,.000261,274)
    mp.mp.dps=25
    lower,upper=[int(mp.nzeros(n)) for n in (49000,59000)]
    print('counts',lower,upper,len(a),len(b),'worst delta',max(abs(a-b)),'band',max(abs((a-b)[lower:])),flush=True)
    assert len(a)==len(b)==upper and np.sum(a<=49000)==np.sum(b<=49000)==lower
    assert max(abs((a-b)[lower:]))<1e-6
    np.savetxt(Path(__file__).parent/'band.csv',np.column_stack([np.arange(lower+1,upper+1),a[lower:],b[lower:]]),header='rank,primary,other',comments='',delimiter=',',fmt=['%d','%.14f','%.14f'])
