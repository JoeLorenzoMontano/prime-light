"""Score recorded blind candidates with the frozen distance rule."""
from pathlib import Path
import argparse
import csv
import numpy as np
from scipy.spatial import cKDTree

ROOT = Path(__file__).resolve().parent
CUTS = [10,1420,3000,4500,6000,6500]
TOL = .001


def nearest(x,y):
    def xy(z):
        return np.stack((z.real,z.imag),axis=1)
    return cKDTree(xy(y)).query(xy(x))


def positions(path):
    a = np.loadtxt(path,skiprows=1,delimiter=',')
    return a[:,0]+1j*a[:,1]


def interior(z):
    return (z.real>0)&(z.real<1)


def select(a,b,tol=TOL):
    x = a[interior(a)]
    y = b[interior(b)]
    dist, idx = nearest(x,y)
    back = nearest(y,x)[1]
    return x, dist, (dist<tol)&(back[idx]==np.arange(len(x)))


def summary(x,ref,tol=TOL):
    d, idx = nearest(x,ref)
    e, choice = nearest(ref,x)
    closest = choice[idx]==np.arange(len(x))
    ok = (d<tol)&closest
    edge = (x.real<.1)|(x.real>.9)
    return dict(ref=len(ref), accepted=len(x), matched=int(sum(ok)), missed=len(ref)-int(sum(ok)),
                unmatched=int(sum(~ok)), near_edge=int(sum(edge)), median=float(np.median(e)),
                p95=float(np.quantile(e,.95)), worst=float(np.max(e)))


def between(x,lo,hi):
    return (x.imag>=lo)&(x.imag<hi)


def rows(path):
    with open(path) as f:
        return list(csv.DictReader(f))


def save(path,data):
    with open(path,'w',newline='') as f:
        writer = csv.DictWriter(f,fieldnames=list(data[0]),lineterminator='\n')
        writer.writeheader()
        writer.writerows(data)


def score(out):
    ref = .5+1j*np.loadtxt(ROOT/'reference.csv',delimiter=',',skiprows=1)
    data, diagnostics, extras = [], [], []
    for meta in sorted(out.glob('*_run.csv')):
        tag = meta.name[:-8]
        runs = rows(meta)
        diagnostics.extend(runs)
        a,b = [positions(out/(tag+'_'+i+'.csv')) for i in '12']
        first, gap, passed = select(a,b)
        for i in np.where((first.real<.1)|(first.real>.9))[0]:
            extras.append(dict(case=tag,real=first[i].real,height=first[i].imag,
                               gap=gap[i],passed=int(passed[i])))
        for low,high in [(10,6500),(1420,6500),*zip(CUTS,CUTS[1:])]:
            benchmark = ref[between(ref,low,high)]
            for rule,y in [('single',first),('paired',first[passed])]:
                v = y[between(y,low,high)]
                data.append(dict(case=tag,low=low,high=high,rule=rule,**summary(v,benchmark)))
    for name,val in [('results',data), ('runs',diagnostics),('edge',extras)]:
        if val:
            save(out/(name+'.csv'),val)
    return data

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('out',type=Path)
    args=parser.parse_args()
    data=score(args.out)
    print('case                            accepted/matched/unmatched/near edge, single then paired')
    for a,b in zip(data[::2],data[1::2]):
        if a['low']==10 and a['high']==6500:
            print(a['case'].ljust(29),*('/'.join(str(r[k]) for k in ('accepted','matched','unmatched','near_edge')) for r in (a,b)), 'worst first',format(a['worst'],'.3g'))
