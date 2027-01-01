"""Reciprocal eigenvalue verification of the 40-mode extrapolation at the original high resolution."""
from score import *
from concurrent.futures import ProcessPoolExecutor
def verify(d):
    grid=(13.,28,126,81,14)
    z=select(spectrum(d['heights'],grid,d['law'],reciprocal=True))[:40]
    assert len(z)==40
    with (root/'beyond.csv').open() as fp:
        ref=[row for row in csv.DictReader(fp) if row['seed']==str(d['seed'])]
    a=d['scale']*z.imag
    y=np.array([float(r['target']) for r in ref])
    prior=np.array([float(r['prediction']) for r in ref])
    print(d['seed'],max(abs(a-y)),max(abs(a-prior)),rms((a-y)[30:]),flush=True)
    return [dict(seed=d['seed'],index=j+1,target=y[j],reciprocal=a[j],error=a[j]-y[j],difference=a[j]-prior[j]) for j in range(40)]
if __name__=='__main__':
    c=dict(heights=None,law=[1.,0.,0.],scale=1000.,seed='circle')
    w=json.loads((root/'power'/'locked.json').read_text())[0]
    with ProcessPoolExecutor(max_workers=2) as pool:
        rows=list(pool.map(verify,[w,c]))
    save(root/'audit_beyond.csv',rows[0]+rows[1])
