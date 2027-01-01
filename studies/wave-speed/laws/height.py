"""Stress-test two higher frequency bands. Increasing H changes the physical termination."""
from score import *
from concurrent.futures import ProcessPoolExecutor
from functools import partial
def job(pair):
    d,grid=pair
    s,ff=report(d,reference(),grid,'wide',30)
    print(s['seed'],s['H'],s['test_9_14'],s['rms_15_30'],s['rms_9_30'],flush=True)
    return (s,ff)
if __name__=='__main__':
    circle={'seed':'circle','scale':1000.,'law':[1.,0.,0.],'heights':None}
    cases=[json.loads((Path(a)/'locked.json').read_text())[0] for a in sys.argv[1:]]+[circle]
    grids=[(6.,20,80,64,11),(10.,22,95,64,11),(13.,23,106,65,12)]
    with ProcessPoolExecutor(max_workers=2) as pool:
        data=list(pool.map(job,[(d,g) for d in cases for g in grids]))
    save(root/'heights.csv',[s for s,f in data])
    save(root/'high_tones.csv',[r for s,f in data for r in f])
