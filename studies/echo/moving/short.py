"""A nonorthogonal single-probe scan retaining the damping of ring grid A."""
from drift import ROOT,np,csv,sys
from scipy.linalg import eigh


def assess(K):
    n=np.arange(-K,K+1)
    N=32*((25*K+255)//256)
    T=2*np.pi/(12*K)
    t=np.arange(N)*T/N
    D=np.tan(.0045)
    v=16*K
    def matrix(offset):
        return np.exp(-np.outer(t,D*n*n+1j*((1+offset)*n*n+v*n)))/np.sqrt(N)
    A=matrix(0)
    lam,U=eigh(A.conj().T@A)
    assert lam[0]>0
    def invert(y):
        return U@((U.conj().T@(A.conj().T@y))/lam[:,None])
    rng=np.random.default_rng(75000+K)
    def signals(count):
        return (rng.standard_normal((count,12))+1j*rng.standard_normal((count,12)))/np.sqrt(2)
    x=signals(len(n))
    field=A@x
    noise=signals(N)*np.linalg.norm(field,axis=0)/np.sqrt(N)
    def error(y):
        return np.linalg.norm(invert(y)-x,axis=0)/np.linalg.norm(x,axis=0)
    clean=error(field)
    noisy=error(field+.001*noise)
    perturbed=error(matrix(.0001)@x)
    assert max(clean)<1e-9 and max(noisy)<.003
    return dict(K=K,samples=N,drift=v,period=T,condition=np.sqrt(lam[-1]/lam[0]),
                edge_at_end=np.exp(-T*D*K*K),max_clean=max(clean),
                median_noisy=np.median(noisy),max_noisy=max(noisy),
                median_offset=np.median(perturbed))


if __name__=='__main__':
    rows=[assess(k) for k in [488,309,512]]
    path=ROOT/'short.csv'
    if '--check' in sys.argv:
        with path.open() as f:
            for a,b in zip(rows,csv.DictReader(f),strict=True):
                assert all(np.isclose(v,float(b[k]),atol=1e-9,rtol=1e-7) for k,v in a.items())
    else:
        with path.open('w',newline='') as f:
            w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
            w.writeheader();w.writerows(rows)
    print('Verified three finite bands and twelve test vectors per band.')
