"""Equal retained-tone controls. Each extended sweep is compared on two numerical grids."""
import ring
from evaluate import *
from mpmath import mp
sys.path.insert(0,str(ROOT.parent/'horizon'/'tones'))
from generate import frequency_samples, find

def ordinary(total):
    vec=[]
    for step,d,n in [(.00625,.00035,195),(.006,.00038,180)]:
        r=find(frequency_samples(limit=23000,step=step,N=2**24,alpha=np.pi/4-d,M=n),step)
        vec.append(r[:total])
    assert len(vec[0])==total and max(abs(vec[0]-vec[1]))<1e-6
    z=vec[0]
    print('ordinary',total,z[-1],max(abs(z-vec[1])),flush=True)
    mp.dps=23
    assert abs(float(mp.zetazero(total).imag)-z[-1])<1e-6
    return {1:z}

def extra(total):
    ch=channels()
    ring.GRIDS.update(C=(.01,21,.00125,56.),D=(.008,21,.00145,61.))
    old=ring.LIMIT
    ring.LIMIT=3200
    sets=[]
    for g in 'CD':
        obs=signals(ch,g)
        sets.append({k:roots(response(y,len(ch[k]),g),g) for k,(y,_) in obs.items()})
    ring.LIMIT=old
    a,b=sets
    assert all(len(a[k])==len(b[k]) for k in a)
    err=max(max(abs(a[k]-b[k])) for k in a)
    assert err<1e-6
    x=np.sort(np.concatenate(list(a.values())))
    assert len(x)>=total
    t=x[total-1]
    z={k:v[v<=t] for k,v in a.items()}
    assert sum(map(len,z.values()))==total
    print('extended 24',total,t,err,flush=True)
    return z

def compare():
    n=candidates()
    y=np.loadtxt(ROOT/'same_band.csv',delimiter=',',skiprows=1)
    assert np.array_equal(y[:,0],n)
    v60=y[:,2]
    count=sum(map(len,load('phase_A').values()))
    a=extra(count)
    b=ordinary(count)
    out={'ring60':v60}
    rows=[]
    for key,x,ch in [('ring60',load('phase_A'),complex_channels()),('ring24',a,channels()),('ordinary',b,{1:np.ones(1,dtype=complex)})]:
        T=1420 if key=='ring60' else max(u[-1] for u in x.values())
        if key!='ring60':out[key]=readout(ch,x,n,T)
        rows.append(dict(method=key,tones=count,upper=T,**stats(n,out[key])))
        print(rows[-1],flush=True)
    write('budget.csv',rows)
    np.savetxt(ROOT/'equal_count.csv',np.c_[n,out['ordinary'],out['ring24'],out['ring60']],delimiter=',',header='n,ordinary,ring24,ring60',comments='',fmt=['%d']+['%.9f']*3)
if __name__=='__main__':compare()
