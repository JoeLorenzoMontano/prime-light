"""Dimension-seven mixed-period check using density and contraction bounds."""
from fractions import Fraction as R
from math import isqrt
from mixed_check import matrix, pair, cells


def solve(lam,cap):
    # 81-side matrix. Common scaling in mixed_check.matrix must be removed
    # because new covariance bounds are on probability-normalized quantities.
    J = matrix(1)
    scale = sum(J[6])/R(160,59049)
    A = [[R(k)/scale for k in row] for row in J]
    D = list(map(sum,A))
    P,d,u = pair(81,cells)
    v = [1,1,-1,1,-1,1,-1]
    I = range(7)
    C = [[12*v[i]*v[j]*P[i][j] for j in I] for i in I]
    assert D[6] == (R(40,729)*R(4,81))
    count = depth = 0

    def visit(center,width,level):
        nonlocal count,depth
        count+=1
        depth=max(depth,level)
        if level>150:
            raise RuntimeError('Subdivision failed to resolve a box')
        # Construct an upper envelope for the covariance in each pair.
        U=[t*(1-t) for t in center]
        B=[row.copy() for row in A]
        d=D.copy()
        M=[R(0)]*7
        const=R(0)
        for i in I:
            for j in range(i,7):
                c=C[i][j]
                if not c: continue
                x,y=center[i],center[j]
                p=abs(c)*(cap-1 if c>0 else 1)
                l=p*x*y
                h=p*(1-x)*(1-y)
                if min(l,h)**2<=(c*lam)**2*U[i]*U[j]:
                    B[i][j]+=p
                    if i!=j:B[j][i]+=p
                    if h<l:
                        const+=p if i==j else 2*p
                        d[i]+=p if i==j else 2*p
                        d[j]+=p if i==j else 2*p
                elif i==j:
                    M[i]+=abs(c)*lam
                else:
                    # Any positive t gives a valid quadratic by Young's inequality.
                    # Round to a convenient dyadic approximation of sqrt(U[j]/U[i]).
                    t=R(max(1,isqrt(int(2**24*U[j]/U[i]))),2**12)
                    M[i]+=abs(c)*lam*t
                    M[j]+=abs(c)*lam/t
        for i in I:
            d[i]-=M[i]
            B[i][i]-=M[i]
        # Certify the resulting quadratic over the current box first.
        m,w=center.copy(),width.copy()
        while True:
            a=[sum(row[j]*m[j] for j in I) for row in B]
            g=[d[i]-2*a[i] for i in I]
            r=[sum(abs(row[j])*w[j] for j in I if i!=j) for i,row in enumerate(B)]
            fix=[i for i in I if w[i] and abs(g[i])>=2*(r[i]+max(-B[i][i],0)*w[i])]
            if not fix:break
            for i in fix:
                m[i]+=w[i] if g[i]<0 else -w[i]
                w[i]=0
        value=sum(m[i]*(d[i]-a[i]) for i in I)-const
        cost=[w[i]*(abs(g[i])+r[i]+max(B[i][i],0)*w[i]) for i in I]
        if value>=sum(cost):return
        k=max(I,key=lambda i:max(cost[i],width[i]*sum(map(abs,C[i]))/20))
        # Subdivide the original box. The discarded endpoints are only valid
        # for the temporary quadratic envelope, not for either child.
        W=width.copy()
        W[k]/=2
        for sign in [-1,1]:
            x=center.copy()
            x[k]+=sign*W[k]
            visit(x,W,level+1)

    initial=[R(1,4)]+[R(1,2)]*6
    visit(initial,initial,0)
    return count,depth


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Use Python without -O')
    for lam,cap in [(R(1,7),R(2)),(R(1,5),R(4,3))]:
        print(lam,cap,solve(lam,cap),flush=True)
