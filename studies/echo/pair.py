"""Local sensitivity to five persistent, scale-dependent gain errors."""
from filters import bank, ROOT, np, save

def moments(u, field, center, degree=16):
    term = (u[1]-u[0])*np.exp(center*u)
    result = []
    for n in range(degree+1):
        result.append(field @ term)
        term *= u/(n+1)
    return np.array(result)

def refine(coeff):
    z = np.zeros(coeff.shape[1], complex)
    def value(c):
        return np.polynomial.polynomial.polyval(z, c, tensor=False)
    deriv = np.polynomial.polynomial.polyder(coeff)
    for _ in range(9):
        z -= value(coeff)/value(deriv)
    return z

def experiment(tag='A', seed=52272):
    u, record = bank(tag)
    field = np.stack([record[k] for k in (1, 2, .5, 3, 1/3)])
    prev = np.loadtxt(ROOT/'five_A.csv', skiprows=1, delimiter=',')
    ref = [complex(a,b) for a,b in prev if 478.9 < b < 482]
    assert len(ref) == 4
    centers = [min(ref,key=lambda s:s.real), max(ref,key=lambda s:s.real),
               min(ref,key=lambda s:s.imag), max(ref,key=lambda s:s.imag)]
    eps = np.repeat([0.,1e-8,1e-7,1e-6,1e-5,1e-4],512)
    gain = 1+eps[:,None]*np.tile(np.random.default_rng(seed).normal(size=(512,5)),(6,1))
    mixes = np.array([[7,-1,-2,-1,-3],[11,-1,-2,-2,-6]])
    weights = (gain[:,None,:]*mixes).reshape(-1,5).T
    rows = []
    for name,center in zip(['left','right','below','above'],centers):
        mat = moments(u,field,center)
        coeff = mat @ weights
        z = refine(coeff).reshape(-1,2)
        ok = np.all(abs(z)<.05,axis=1)
        # Exclude unresolved trials instead of accepting large steps.
        ok &= np.all(abs(z-refine(coeff[:13]).reshape(-1,2))<1e-9,axis=1)
        roots = z+center
        for level in np.unique(eps):
            valid = ok & (eps==level)
            pair = roots[valid]
            sep = abs(pair[:,0]-pair[:,1])
            inside = (pair.real>0)&(pair.real<1)
            agree = sep<.001
            row = dict(grid=tag,candidate=name,rms=level,trials=int(sum(eps==level)),resolved=len(pair),
                       first_inside=int(sum(inside[:,0])),second_inside=int(sum(inside[:,1])),
                       close=int(sum(agree)),both_inside_close=int(sum(agree & inside.all(axis=1))),
                       median_gap=float(np.median(sep)) if len(pair) else '',
                       first_within_001=int(sum(abs(pair[:,0]-roots[0,0])<.001)),
                       second_within_001=int(sum(abs(pair[:,1]-roots[0,1])<.001)))
            rows.append(row)
            print(tag,name,level,*list(row.values())[4:],flush=True)
    return rows

if __name__=='__main__':
    save('pair', experiment()+experiment('B',62272))
