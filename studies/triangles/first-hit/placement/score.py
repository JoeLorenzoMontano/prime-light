"""Fixed conditional-placement test and exploratory stage diagnostics."""
from pathlib import Path
from fractions import Fraction
from math import sqrt
import numpy as np
from sympy import isprime
from plan import sample,R
import sys
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'forecast'))
from diagnose import placement,check_small

def read():
    rows=[list(map(int,line.split())) for line in (HERE/'stages.txt').read_text().splitlines()]
    witnesses=[list(map(int,line.split())) for line in (HERE/'witnesses.txt').read_text().splitlines()]
    assert len(rows)==len(witnesses)==len(sample())
    seen=set()
    for (h,*n),(c,d,*coords),step in zip(rows,witnesses,sample(),strict=True):
        assert (h,c,d)==step and h not in seen and h==c*c+3*d*d and isprime(h)
        seen.add(h)
        assert len(n)==9 and all(a>=b>=0 for a,b in zip(n,n[1:]))
        assert len(coords)==2*n[-1]
        points=list(zip(coords[::2],coords[1::2]))
        assert points==sorted(set(points))
        for a,b in points:
            assert 0<a<=R and abs(b)<=R
            vals=[(m*a-3*r*d)**2+3*(m*b+r*c)**2 for m,rs in [(1,(-1,1)),(5,(-3,-1,1,3)),(25,(-3,-1,1,3))] for r in rs]
            assert len(set([h]+vals))==11 and min(vals)>7 and max(vals)<2**64 and all(map(isprime,vals))
    return np.array(rows,dtype=np.int64)[:,1:]

def moment(data):
    n=len(data)
    k=int(data.sum()); f=int((data*(data-1)).sum()); cover=int((data>0).sum())
    if not k: return k,f,cover,0,Fraction(0)
    j=f//k+1
    lower=Fraction(2*j*k-f,j*(j+1)*n)
    assert lower<=Fraction(cover,n)
    return k,f,cover,j,lower

def report(a,x):
    k,f,u,j,lower=moment(x)
    eu,vu,ef,vf=placement(list(map(int,a)),k)
    # zero variance is handled explicitly
    zu=float(u-eu)/sqrt(float(vu)) if vu>0 else 0.
    zf=float(f-ef)/sqrt(float(vf)) if vf>0 else 0.
    return k,u,f,float(eu),sqrt(float(vu)),zu,float(ef),sqrt(float(vf)),zf,j,float(lower)

def main():
    check_small()
    # Exhaustive checks of the integer coverage bound and optimal j on small lists.
    from itertools import product
    tests=0
    for xs in product(range(6),repeat=5):
        a=np.array(xs)
        k,f,u,j,lo=moment(a)
        if k:
            assert lo==max(Fraction(2*i*k-f,i*(i+1)*len(a)) for i in range(1,9))
        tests+=1
    print(f'exhaustive moment checks {tests}')
    data=read()
    print('scales',len(data))
    print('stage initial retained covered pairs E_covered SD_covered z_covered E_pairs SD_pairs z_pairs j coverage_lower')
    for i in range(1,9):
        a,x=data[:,i-1],data[:,i]
        k,u,f,eu,su,zu,ef,sf,zf,j,lo=report(a,x)
        print(i,int(a.sum()),k,u,f,*(f'{v:.6f}' for v in (eu,su,zu,ef,sf,zf)),j,f'{lo:.6f}')
    a,x=data[:,0],data[:,-1]
    k,u,f,eu,su,zu,ef,sf,zf,j,lo=report(a,x)
    print('all',int(a.sum()),k,u,f,*(f'{v:.6f}' for v in (eu,su,zu,ef,sf,zf)),j,f'{lo:.6f}')
    rng=np.random.default_rng(20270102000118)
    sims=19999; tail=0
    for i in range(0,sims,200):
        alloc=rng.multivariate_hypergeometric(a,k,size=min(200,sims-i),method='marginals')
        tail+=int(np.count_nonzero(np.count_nonzero(alloc,axis=1)<=u))
    print('primary replicates tail plus_one_p',sims,tail,f'{(tail+1)/(sims+1):.6f}')
    print('verified all positive witnesses, distinct scales and nested stage counts')

if __name__=='__main__':
    assert __debug__
    main()
