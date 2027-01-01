"""Choose the common loss from a cluster of complex zeros of the undamped circuit."""
from network import *
def fit(g,width):
    z=states(*g,0.)[0]
    r=np.sort(z.real[(z.imag>5)&(z.imag<22)&(z.real>0)])
    i=np.arange(len(r))
    size=np.searchsorted(r,r+width,side='right')-i
    j=size.argmax()
    block=r[j:j+size[j]]
    return len(r),len(block),block.mean(),np.ptp(block)

def study():
    rows=[];all_dips=[]
    for name in ['','_up','_down']:
        g=synth(*input_data(name))
        for width in [1e-5,.001,.01]:
            count,cluster,a,spread=fit(g,width)
            parts=components(*g,a)
            # A very narrow cluster can select almost uncoupled modes. The ordinary
            # drive grid then fails to resolve the minima. Retain this failure in the table.
            skip=a<1e-5
            if not skip:t,y=minima(lambda x:circuit(parts,x))
            rows.append(dict(shape=name[1:] or 'base',width=width,candidates=count,cluster=cluster,
                a=a,spread=spread,status='underresolved' if skip else 'ok',
                dips='' if skip else len(t),later_dips='' if skip else sum(t>=44),
                later_deep='' if skip else sum((t>=44)&(abs(y)<1e-6)),worst_later='' if skip else max(abs(y[t>=44]))))
            if width==.001 and not skip:
                for x,r in zip(t,y):all_dips.append(dict(shape=name[1:] or 'base',a=a,t=x,magnitude=abs(r)))
    output('calibrations',rows);output('calibrated_dips',all_dips)
    for r in rows:print(*r.values())
if __name__=='__main__':study()
