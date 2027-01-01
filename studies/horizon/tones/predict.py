"""No reference heights or prime labels are read. Continue the measured phase coefficients."""
import numpy as np
from pathlib import Path
from scipy.special import lambertw
BASE=Path(__file__).resolve().parent
def array(name):return np.genfromtxt(BASE/name,delimiter=',',names=True)
def smooth(n):
    x=n-11/8
    return 2*np.pi*x/lambertw(x/np.e).real
def steps(t,f):
    b=2/np.log(t/(2*np.pi))
    first=t+b*f(t)
    return first,t+b*f(first)
def measured(t,lines):
    return steps(t,lambda z:np.sin(np.outer(z,lines['frequency']))@lines['count_weight'])
if __name__=='__main__':
    rank=np.arange(50001,60001)
    t=smooth(rank)
    cols={'rank':rank,'smooth':t}
    for name in ['circle','circle_fine','square_angle']:
        lines=array('../chamber/'+name+'_peaks.csv')
        cols[name+'_first'],cols[name+'_repeat']=measured(t,lines)
    np.savetxt(BASE/'predictions.csv',np.column_stack(list(cols.values())),header=','.join(cols),comments='',delimiter=',',fmt=['%d']+['%.14f']*(len(cols)-1))
