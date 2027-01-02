"""Descriptive checks at the three archived largest cutoffs. Run from density."""
from pathlib import Path
import subprocess,sys
import numpy as np
here=Path(__file__).resolve().parent
study=Path.cwd().parent
sys.path.insert(0,str(study/'density'))
import followup
from design_holdout import rates


def raw(path):
    for line in path.read_text().splitlines():
        yield list(map(int,line.split()))


def rows():
    vals={}
    for path in (study/'validation'/'bands.txt',study/'density'/'scales.txt'):
        for j,h,c,d in raw(path):
            vals[h]=(c,d)
    for path in [study/'validation'/'counts.txt']+[study/'density'/f'hits{j}.txt' for j in (13,17,20,24,27)]:
        for j,h,k,r,n,*xy in raw(path):
            if k==10:
                assert len(xy)==2*n
                yield j,h,*vals[h],r,n
    for j,selected in followup.model.draw():
        data=raw(study/'density'/f'repeat{j}.txt')
        for (h,c,d),(h2,*xy) in zip(selected,data,strict=True):
            assert h2==h and len(xy)%2==0
            yield j,h,c,d,followup.cutoffs[j],len(xy)//2


def main():
    jobs=np.array(list(rows()),dtype=np.int64)
    assert len(set(jobs[:,1]))==len(jobs)==10496
    data="".join(" ".join(map(str,row[:5]))+"\n" for row in jobs)
    process=subprocess.run([sys.argv[1]],text=True,check=True,input=data,capture_output=True)
    wheel=np.loadtxt(process.stdout.splitlines())
    assert np.array_equal(jobs[:,1].astype(float),wheel[:,1])
    totals=np.zeros(11)
    print("band scales starts forecast covered forecast_covered conditional_starts SD z max_grid_ppm")
    for j in np.unique(jobs[:,0]):
        take=jobs[:,0]==j
        batch=jobs[take]
        h,c,d,r,n=np.float64(batch[:,1:].T)
        grid=wheel[take,-1]
        lam=rates(batch[:,1:4],r[0],64)
        p=-np.expm1(-lam)
        # Independent Poisson counts conditional on which scales have a hit.
        mean=lam/p
        v=mean*(1-mean*np.exp(-lam))
        positive=n>0
        a=mean[positive].sum()
        b=v[positive].sum()
        u=(c*c-3*d*d)/h
        u-=lam@u/lam.sum()
        totals+=np.array([len(n),n.sum(),lam.sum(),positive.sum(),p.sum(),a,b,lam@grid,u@(n-lam),lam@(u**2),(p*(1-p)).sum()])
        print(f"{j} {len(n)} {int(n.sum())} {lam.sum():.3f} {positive.sum()} {p.sum():.3f} {a:.3f} {b**.5:.3f} {(n.sum()-a)/b**.5:+.3f} {abs(grid).max()*1e6:.2f}")
    N,n,l,H,P,A,B,G,U,V,W=totals
    print(f"All {int(N)} {int(n)} {l:.3f} {int(H)} {P:.3f} {A:.3f} {B**.5:.3f} {(n-A)/B**.5:+.3f} {abs(wheel[:,-1]).max()*1e6:.2f}")
    print(f"Rate z {(n-l)/l**.5:+.3f}   Coverage z {(H-P)/W**.5:+.3f}   Orientation z {U/V**.5:+.3f}   Grid adjustment on starts {G:+.4f}")


if __name__=='__main__':
    main()
