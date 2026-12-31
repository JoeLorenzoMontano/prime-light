"""Build and test geometry versus electronics. Reference heights enter only in score()."""
from network import *
import json
def score(z,truth,tol=.05):
    rows=2*band(z).imag
    errors=[min(abs(t-rows),default=1.e4) for t in truth]
    return sum(x<=tol for x in errors),sum(x<=tol for x in errors)==len(rows)==len(truth),max(errors)
def truth10():
    import mpmath as mp
    return np.array([float(mp.im(mp.zetazero(k))) for k in range(1,11)])
def tolerances(p,truth,trials=300):
    with open('tolerances.csv','w',newline='') as f:
        w=csv.writer(f);w.writerow(['uniform_fraction','trials','mean_matches','mean_extras','perfect_trials'])
        for sigma in [0,.00001,.0001,.001,.005,.01,.02,.05]:
            rng=np.random.default_rng(541)
            data=[]
            for i in range(trials):
                dev=lambda a:a*rng.uniform(1-sigma,1+sigma,np.shape(a))
                z=poles(matrix(*map(dev,p),load=dev(1)))
                n,ok,_=score(z,truth)
                data.append([n,len(band(z))-n,ok])
            a=np.array(data);row=[sigma,trials,*a.mean(0)[:2],int(sum(a[:,2]))]
            w.writerow(row);print(row,flush=True)
if __name__=='__main__':
    m=Model(1,8,15,62);p=parts(m)
    z=poles(matrix(*p))
    t,y=ring(p)
    z2=pencil(y)
    truth=truth10()
    print('Max errors',score(z,truth),score(z2,truth))
    np.savetxt('matched.csv',np.stack([truth,band(z).imag*2,-band(z).real,band(z2).imag*2,-band(z2).real],axis=1),delimiter=',',header='reference,twice_rate,decay,twice_pulse_rate,pulse_decay',comments='')
    tolerances(p,truth)
