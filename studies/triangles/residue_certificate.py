"""Exact finite checks for PERIODIC.md. Python 3.10+, standard library only."""
from fractions import Fraction as F
from math import lcm, sqrt
from collections import Counter


def sign(x,m):
    r=(4-x*x)%m
    return 1 if x%3==0 or (m>=27 and r%27==18) or (m>=81 and r%81==0) else -1


def model(m):
    # Convolve one variable four times, retaining count of positive phases.
    a=Counter({(0,0):1})
    for _ in range(4):
        b=Counter()
        for (r,n),count in a.items():
            for x in range(m):
                b[(r+x*x)%m,n+(sign(x,m)>0)]+=count
        a=b
    hist=[a[4%m,i] for i in range(5)]
    assert sum(hist)==8*m**3//9
    mu=F(sum((2*i-4)*c for i,c in enumerate(hist)),sum(hist))
    var=F(sum((2*i-4)**2*c for i,c in enumerate(hist)),sum(hist))-mu*mu
    return hist,mu,var


def positive(matrix):
    # Clear denominators by one common positive scalar, then use fraction-free
    # elimination. Pivots are the leading principal minors of the scaled matrix.
    n=len(matrix)
    L=lcm(*(v.denominator for row in matrix for v in row))
    a=[[int(x*L) for x in row] for row in matrix]
    assert all(a[i][j]==a[j][i] for i in range(n) for j in range(n))
    prev=1
    for k in range(n):
        pivot=a[k][k]
        assert pivot>0
        for i in range(k+1,n):
            for j in range(k+1,n):
                x,r=divmod(a[i][j]*pivot-a[i][k]*a[k][j],prev)
                assert r==0
                a[i][j]=x
        prev=pivot
    print('Positive leading minors:',n,' common multiplier:',L)


def certificate():
    m=81
    I=range(m)
    w=Counter((x*x+y*y)%m for x in I for y in I)
    rho=[[F(9*w[(4-x*x-y*y)%m],8*m) for y in I] for x in I]
    d=[sum(row)/m for row in rho]
    v=[sign(x,m) for x in I]
    H=[[12*rho[x][y]-16*d[x]*d[y] for y in I] for x in I]
    D=[v[x]*sum(H[x][y]*v[y] for y in I)/m for x in I]
    assert sum(d)==m and sum(d[i]*v[i] for i in I)/m==-F(50,243)
    assert 4+sum(D)/m==F(567176,59049)
    cost=[]
    for x in I:
        r=(4-x*x)%m
        neighbors=sum((y*y-r)%m==0 for y in I)
        if x%3==0:
            price=1
            assert neighbors==2
        elif r==0:
            price=F(5,4)
            assert neighbors==9 and x in (2,79)
        elif r%27==9:
            price=F(1,3)
            assert neighbors==6
        else:
            price=0
            assert neighbors==0
        cost.append(price)
        assert D[x]>price
    assert (12+16*F(50,243))/24<F(64,100)
    assert 2560*F(2,81)/24**2<F(11,100)
    G=[[int(i==j)*(D[i]-cost[i])+(-H[i][j]+20*v[i]*v[j]-d[i]*d[j]/10)/m
        for j in I] for i in I]
    positive(G)
    print('Smallest diagonal slack:',min(x-y for x,y in zip(D,cost)))


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Run without -O.')
    for m,v in [(3,8),(27,F(760,81)),(81,F(567176,59049))]:
        hist,mu,var=model(m)
        print(m,hist,mu,var,sqrt(2/var))
        assert var==v
    certificate()
