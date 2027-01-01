"""Third numerical check at selected indices. The selection includes worst discrepancies."""
import mpmath as mp
from predict import array
from score import write
mp.mp.dps=25
r=array('band.csv')
out=[]
for n in [62092,69300,72332,73997,76493,76507]:
    j=int(n-r['rank'][0])
    x=mp.im(mp.zetazero(n))
    delta=float(abs(x-mp.mpf(float(r['primary'][j]))))
    out.append(dict(rank=n,mpmath=mp.nstr(x,24),primary_error=delta))
    print(n,mp.nstr(x,16),delta,flush=True)
    assert delta<1e-7
write('spotchecks.csv',out)
