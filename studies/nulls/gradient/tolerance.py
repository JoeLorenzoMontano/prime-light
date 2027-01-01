"""Exploratory component stress around nominal circuit minima. Positions are anchored to the nominal circuit."""
from network import *
def locate(parts,t):
    # Independent bounded searches near each nominal minimum, assuming unimodality locally.
    lo=t-.6;hi=t+.6
    for _ in range(42):
        left=(2*lo+hi)/3;right=(lo+2*hi)/3
        test=abs(circuit(parts,left))<abs(circuit(parts,right))
        lo,hi=np.where(test,lo,left),np.where(test,right,hi)
    x=(lo+hi)/2
    return x,abs(circuit(parts,x))
def run():
    dips=np.genfromtxt(H/'dips.csv',delimiter=',',names=True,dtype=None,encoding='utf8')
    t=dips[(dips['geometry']=='base')&(dips['a']==.25)]['t']
    assert min(np.diff(t))>1.2
    parts=components(*synth(*input_data()),.25)
    rng=np.random.default_rng(413701)
    rows=[]
    for i in range(100):
        jitter=[rng.uniform(-1.,1.,size=x.shape) for x in parts]
        for eps in [.0001,.001,.01]:
            perturbed=[x*(1+eps*z) for x,z in zip(parts,jitter)]
            y,m=locate(perturbed,t)
            rows.append(dict(trial=i,multiplier=eps,within_001=sum(abs(y-t)<.01),max_shift=max(abs(y-t)),median_shift=np.median(abs(y-t)),max_magnitude=max(m),median_magnitude=np.median(m),at_boundary=sum(abs(y-t)>.5999)))
    output('tolerance',rows)
    for eps in [.0001,.001,.01]:
        r=[row for row in rows if row['multiplier']==eps]
        print(eps,'within 0.01',sum(x['within_001'] for x in r),'median of worst |R|',np.median([x['max_magnitude'] for x in r]),'at boundary',sum(x['at_boundary'] for x in r),flush=True)
if __name__=='__main__':run()
