"""Locked extrapolation. 31-40 were not used in fitting, profiles or tuning."""
from score import *
import mpmath
from concurrent.futures import ProcessPoolExecutor
def solve(d):
    rows=[]
    for grid in [(13.,24,111,77,12),(13.,28,126,81,14)]:
        z=select(spectrum(d['heights'],grid,d['law']))
        assert len(z)>=40 and z[39].imag<73
        rows.append(z[:40]*d['scale'])
    print('locked',d['seed'],rows[-1][-1],flush=True)
    return (d,rows[0].imag,rows[1].imag,-rows[1].real/d['scale'])
if __name__=='__main__':
    circle=dict(heights=None,law=[1.,0.,0.],scale=1000.,seed='circle')
    cases=[json.loads((Path(k)/'locked.json').read_text())[0] for k in sys.argv[1:]]+[circle]
    with ProcessPoolExecutor(max_workers=2) as pool:
        data=list(pool.map(solve,cases))
    mpmath.mp.dps=25
    y=np.array([float(mpmath.im(mpmath.zetazero(i))*500) for i in range(1,41)])
    rows=[]
    for d,a,b,r in data:
        e=b-y
        print(d['seed'],rms(e[30:]),max(abs(e[30:])),max(abs((b-a)[30:])),rms(e[8:]),flush=True)
        for j in range(40):
            rows.append(dict(seed=d['seed'],index=j+1,target=y[j],prediction=b[j],error=e[j],decay=r[j],grid_shift=b[j]-a[j]))
    save(root/'beyond.csv',rows)
