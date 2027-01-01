"""Apply the known targets only after the rational fits have been saved."""
from infer import HERE,LEFT,RIGHT,nearest,sources,csv,np

TOL=.01
def result(name):
    x,y,q,_ = np.loadtxt(HERE/(name+'.csv'),delimiter=',',skiprows=1).T
    z = x+1j*y
    return z,z[q==1]

def expected():
    g = np.loadtxt(HERE/'reference.csv',delimiter=',',skiprows=1)[:,1]
    return g[(g>=LEFT)&(g<RIGHT)]-.5j

def score():
    truth=expected()
    print('Reference roots in strip',len(truth))
    rows=[]
    with (HERE/'runs.csv').open() as f:
        tests=list(csv.DictReader(f))
    for r in tests:
        case=r['test']
        target=np.r_[truth,sources()] if case=='injected' else truth
        assert np.min(np.abs(target[:,None]-target+np.eye(len(target))))>2*TOL
        for selection,z in zip(['raw','agreement'],result(case)):
            d,j=nearest(target,z)
            ok=d<=TOL
            assert len(set(j[ok]))==sum(ok)
            e=z[j[ok]]-target[ok]
            row=dict(test=case,selection=selection,candidates=len(z),expected=len(target),matches=sum(ok),
                     misses=len(target)-sum(ok),extra=len(z)-sum(ok),max_real_error=max(abs(e.real)),
                     max_imag_error=max(abs(e.imag)),max_distance=max(abs(e)),median_distance=np.median(abs(e)))
            rows.append(row)
            print(case,selection,len(z),sum(ok),'max',max(abs(e)),'median',np.median(abs(e)))
    return rows

if __name__=='__main__':
    rows=score()
    with (HERE/'summary.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
