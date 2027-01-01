"""Derive travel-time geometry and spread of the decay rates for each candidate."""
from score import *
from scipy.integrate import quad
def analyze(d,group):
    name=d['seed']
    folder=root/group
    p,q,r=d['law']
    t=np.linspace(0.,np.log(6.),1001)
    v=velocity(np.exp(t),d['law'])
    # In the travel-time metric ds²=(dx²+dy²)/v(y)²,
    # K = v² (log v)'' with derivatives in y.
    K=(v/np.exp(t))**2*(2*q+6*r*t-p-2*q*t-3*r*t*t)
    def interval(a,b):
        return quad(lambda y: 1/velocity(y,d['law']),a,b)[0]
    with (folder/'predictions.csv').open() as f:
        rates=[float(a['decay']) for a in csv.DictReader(f) if a['seed']==str(name) and a['resolution']=='fine' and int(a['tone'])<=8]
    assert len(rates)==8
    with (folder/'metrics.csv').open() as f:
        m=next(m for m in csv.DictReader(f) if m['seed']==str(name) and m['resolution']=='fine')
    return dict(group=group,seed=name,p=p,q=q,r=r,clock=d['scale'],time_1_to_2=interval(1,2),time_2_to_4=interval(2,4),
                Kmin=K.min(),Kmax=K.max(),decay_mean=np.mean(rates),decay_cv=np.std(rates)/np.mean(rates),
                speed_at_2=m['speed_2'],fit_1_8=m['fit_1_8'],rms_9_14=m['test_9_14'],rms_13_14=m['rms_13_14'])
if __name__=='__main__':
    rows=[]
    for g in ['power','flex','family','damping','more']:
        data=json.loads((root/g/'locked.json').read_text())
        if g in ('power','flex'):data=data[:1]
        rows.extend(analyze(d,g) for d in data)
    save(root/'features.csv',rows)
