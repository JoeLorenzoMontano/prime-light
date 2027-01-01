"""Targeted high-band edge scan predicted by horizon.py. No zeta inputs."""
from detector import np, samples, source_record, GOLD, ROOT, taper
from score import save
import argparse


def local(grid, smooth=False):
    x = samples(grid)
    h = (x[-1]-x[0])/(len(x)-1)
    raw = source_record(grid,GOLD)
    if smooth:
        raw *= taper(x)
    t0 = 14476.36
    # Evaluate a short transform on each side of each edge.
    # Centering the frequency avoids multiplying the large carrier twice.
    raw *= h*np.exp(1j*x*t0)
    dy = .005
    t = np.arange(-25,26)*dy
    kernel = np.exp(1j*x[:,None]*t)
    offsets = np.arange(-6,8)
    op = np.linalg.inv(np.vander(offsets-.5,increasing=True))
    a = np.array([3,-1,-2,0,0])
    b = np.array([1+GOLD,0,0,-1,-GOLD])
    mixing = np.array([a+.1*b,a+2*b])
    data = []
    for edge in (0,1):
        xs = edge+np.array([-.012,-.004,.004,.012])
        trans = np.stack([(raw*np.exp(r*x))@kernel for r in xs])
        for seed in [0,*range(9100,9108)]:
            gain = 1 if not seed else 1+np.random.default_rng(seed).normal(size=5)*1e-4
            roots = []
            for channel in mixing*gain:
                z = np.einsum('ijk,j->ik',trans,channel)
                across=np.angle(z[1:]*z[:-1].conj())
                vert=np.angle(z[:,1:]*z[:,:-1].conj())
                w=np.rint((across[:,:-1]+vert[1:]-across[:,1:]-vert[:-1])/(2*np.pi))
                assert np.count_nonzero(w)==1 and w.sum()==1
                i,j = np.argwhere(w==1)[0]
                assert 6<=j<len(t)-7
                poly=op@z[i,j+offsets]
                deriv=np.polynomial.polynomial.polyder(poly)
                u=-.5j*(xs[i+1]-xs[i])/dy
                for _ in range(8):
                    delta=np.polynomial.polynomial.polyval(u,poly)/np.polynomial.polynomial.polyval(u,deriv)
                    u-=delta
                assert abs(delta)<1e-10 and abs(u)<2
                roots.append(xs[i]+1j*(t0+t[j]+dy*(u+.5)))
            p,q=roots
            inside=0<p.real<1 and 0<q.real<1
            data.append(dict(grid=grid,edge=edge,seed=seed,first_real=p.real,first_height=p.imag,
                             second_real=q.real,second_height=q.imag,distance=abs(p-q),
                             accepted=int(inside and abs(p-q)<.001)))
    return data


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--check',action='store_true')
    p.add_argument('--smooth',action='store_true')
    args=p.parse_args()
    first,second=local('A',args.smooth),local('B',args.smooth)
    for x,y in zip(first,second):
        assert x['accepted']==y['accepted']
        print(x['edge'],x['seed'],format(x['distance'],'.10f'),x['accepted'],
              format(max(abs(x[k]-y[k]) for k in ('first_real','second_real','first_height','second_height')),'.2g'))
    print(sum(i['accepted'] for i in first),'of 16 perturbed candidates accepted')
    if not args.check:
        save(ROOT/('tapered_window.csv' if args.smooth else 'window.csv'),first+second)
