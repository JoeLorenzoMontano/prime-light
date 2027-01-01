"""Finite diagnostics for BOUND.md. The proof handles arbitrary fixed depth."""
from fractions import Fraction
from math import prod
import numpy as np


def paths(max_depth):
    def visit(nodes,left,den,depth):
        for m in (5,7):
            base=left*m
            new=nodes+[(den*m,base+i) for i in range(1,m)]
            yield new
            if depth<max_depth:
                for i in range(1,m-1):
                    yield from visit(new,base+i,den*m,depth+1)
    yield from visit([(1,0),(1,1)],0,1,1)


def local_count(positions,p):
    x,y=np.ogrid[:p,:p]
    slopes={a*pow(m,-1,p)%p for m,a in positions}
    q=p*p-(p-len(slopes))**2
    for u,v in ((0,2),(3,1),(3,-1)):
        bad=np.zeros((p,p),bool)
        for m,a in positions:
            bad|=((m*x+a*u)**2+3*(m*y+a*v)**2)%p==0
        assert bad.sum()==q
    return bad,q


def main():
    paths_tested=0
    for positions in paths(4):
        assert len(set(Fraction(a,m) for m,a in positions))==len(positions)
        for p in (13,19,31):
            local_count(positions,p)
        paths_tested+=1
    assert paths_tested==1170
    # For one 5x step, compute actual kernel sums on the full joint period.
    primes=(31,37)
    nodes=next(paths(1))
    period=prod(primes)
    g={}
    matrices=[]
    x,y=np.ogrid[:period,:period]
    for p in primes:
        bad,n=local_count(nodes,p)
        assert n==p*p-(p-6)**2 and n*2<p*p
        g[p]=Fraction(n,p*p-n)
        matrices.append(np.where(bad[x%p,y%p],-g[p].denominator,g[p].numerator))
    den=prod(t.denominator for t in g.values())
    assert (4*den)**2*period**2<2**63
    for D in (1,31,37,period):
        kernel=np.full((period,period),den,dtype=np.int64)
        G=Fraction(1)
        for p,v in zip(primes,matrices):
            if p<=D:
                kernel+=v*(den//g[p].denominator)
                G+=g[p]
        if D==period:
            kernel+=matrices[0]*matrices[1]
            G+=prod(g.values())
        assert (kernel**2).sum().item()==period**2*den**2*G
        assert np.all(kernel[(matrices[0]>0)&(matrices[1]>0)]==int(den*G))
    print('Checked 1,170 path histories and the joint sieve moment.')


if __name__=='__main__':
    main()
