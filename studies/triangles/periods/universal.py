"""Exact arithmetic certificates for the bound on arbitrary fixed periods."""
from fractions import Fraction as F
from collections import Counter
from math import sqrt, lcm
from mixed import cell


def positive(matrix):
    # Sylvester's criterion via fraction-free elimination on a symmetric matrix
    mult=lcm(*(x.denominator for row in matrix for x in row))
    a=[[int(x*mult) for x in row] for row in matrix]
    n=len(a)
    assert all(a[i][j]==a[j][i] for i in range(n) for j in range(i))
    prev=1
    for k in range(n):
        pivot=a[k][k]
        assert pivot>0, (k,pivot)
        for i in range(k+1,n):
            for j in range(i,n):
                d,r=divmod(pivot*a[i][j]-a[k][i]*a[k][j],prev)
                assert not r
                a[i][j]=d
        prev=pivot
    return n


def local(ell,b0,t):
    # Constant on x^2 fibers. w is the two-square density, g the three-square density.
    q=ell**3
    counts=Counter(i*i%q for i in range(q))
    two=Counter()
    for i,ni in counts.items():
        for j,nj in counts.items():
            two[(i+j)%q]+=ni*nj
    g={i:F(sum(nj*two[(4-i-j)%q] for j,nj in counts.items()),q*q) for i in counts}
    assert sum(counts[i]*g[i] for i in counts)==q*(1-F(1,ell**2))
    mat=[[int(i==j)*b0*ni*g[i]/q + ni*nj*(g[i]*g[j]-F(two[(4-i-j)%q],q))/q**2
          for j,nj in counts.items()] for i,ni in counts.items()]
    dim=positive(mat)
    # t bounds the Hilbert-Schmidt norm of the tail.
    c=1-F(1 if ell%4==1 else -1,ell)
    assert t*t>c/ell**4
    b=F(237,1000)
    gmin=1-F(1,ell)
    gap=(b-b0)*gmin*(b*gmin-t)-(t+b/ell**2)**2
    assert b>b0 and gap>0
    print('Prime',ell,'positive leading minors',dim,'tail margin',gap)


def schur():
    m=81
    w=Counter((x*x+y*y)%m for x in range(m) for y in range(m))
    rho=[[F(9*w[(4-x*x-y*y)%m],8*m*m) for y in range(m)] for x in range(m)]
    r=[0 if x%9==0 else cell(x)+1 for x in range(m)]
    v=[1 if j in (0,1,3,5) else -1 for j in r]
    d=list(map(sum,rho))
    mu=sum(a*b for a,b in zip(d,v))/m
    assert mu==-F(50,243)
    costs=[0,0,0,0,F(3,100),F(18,100),F(133,100)]
    total=sum(costs[j] for j in r)/m
    var=F(567176,59049)
    for pos,weights in [(True,[80,78,257,576,1000,1000,1000]),
                        (False,[60,10,15,10,10,30,1000])]:
        u=[weights[j] for j in r]
        B=12*F(237,1000) if pos else 4
        slack=[]
        for i,row in enumerate(rho):
            D=v[i]*(12*sum(z*s for z,s in zip(row,v))-16*d[i]*mu)
            ru=sum(z*y for z,y in zip(row,u))
            if not pos:
                ru=F(3,2)*sum(u)/m-ru
            # At S the only changing columns are multiples of 9.
            loss=abs((12-16*mu)*u[i]-(1 if pos else -1)*B*u[0])/24 if r[i]==5 else 0
            slack.append((D+costs[r[i]])*u[i]-B*ru-loss)
        assert min(slack)>0
        print('Positive' if pos else 'Negative','eigenvalue Schur margin',min(slack))
    assert total==F(293,4050)
    assert (var+total)/var < F(1004,1000)**2
    print('Variance at most',var+total,'scaled threshold at least',sqrt(2/(var+total)))


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Run without -O.')
    local(5,F(15,100),F(36,1000))
    local(7,F(232,1000),F(22,1000))
    schur()
