"""Sweep the termination height with the same fitted wall, clock, and power law."""
from score import *
from concurrent.futures import ProcessPoolExecutor
def simulate(item):
    case,d,h=item
    g=(h,20,82,64,11) if h<=7 else (h,21,91,65,11)
    row,details=report(d,reference(),g,'sweep',30)
    errors=np.array([abs(v['error']) for v in details])
    first=next((j for j,v in enumerate(errors) if v>1.),len(errors))
    row.update(case=case,consecutive_under_1=first,contrast=velocity(h,d['law'])/velocity(min(shape(np.linspace(0,1,2001),d['heights'])[0]),d['law']))
    print(case,h,len(errors),first,row['test_9_14'],row['rms_15_30'],flush=True)
    return row,details
if __name__=='__main__':
    win=json.loads((Path(sys.argv[1])/'locked.json').read_text())[0]
    control=dict(heights=None,law=[1.,0.,0.],seed='circle',scale=1000.)
    jobs=[(k,d,h) for k,d in [('learned',win),('exact',control)] for h in np.arange(4.,10.1,.5)]
    with ProcessPoolExecutor(max_workers=3) as pool:
        data=list(pool.map(simulate,jobs))
    save(root/'sweep.csv',[s for s,f in data]);save(root/'sweep_tones.csv',[r for s,f in data for r in f])
