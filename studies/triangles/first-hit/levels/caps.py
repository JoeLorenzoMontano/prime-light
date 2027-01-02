"""Rational upper costs for two sieve supports and for lists spanning several columns."""
from pathlib import Path
from itertools import accumulate
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'survival'))
from budget import Q, ceildiv, lower_cdf, C, G

N,g,umin=58,8,5
M=(2*N-2*umin)*g-1
assert G%(2*g)==0


def stops(f):
    integral=[0]+list(accumulate(f))
    stops=[]
    for j in range(M+1):
        k=umin*G+j*(G//(2*g))
        low=integral[k] if k<=50*G else integral[50*G]+(k-50*G)*f[-1]
        lattice=ceildiv(2*N*G*C*C,low)
        prime=k-N*G//2
        if prime>=G and f[prime]:
            lattice=min(lattice,ceildiv(C*C,f[prime]))
        stops.append(lattice)
    return stops


def deletion(n,columns,U):
    D=2*N*g*columns-M
    w=[0 if i<g else columns*ceildiv(C*(12*i*(i+1)+1),6*i*(i+1)*(2*i+1))
        for i in range(M+1)]
    child=[None]*n + U[:M+1-n]
    for r in range(1,n+1):
        d=n-r
        cost=[None]*d+U[:M+1-d]
        for j in range(d,M+1):
            if r*(j-d)<=D+j:
                continue
            y=z=0
            for v in range(g+1,j-d+1):
                i=v-1
                term=w[i]*child[j-i]
                y+=term
                z+=i*term
                den=r*v-D-j
                if den>0:
                    cost[j]=min(cost[j],ceildiv(v*y-z,C*den))
        child=cost
    return Q(child[M],C)


def main():
    assert __debug__ and N==58 and g==8 and umin==5
    f,b=lower_cdf(10),lower_cdf(20)
    U=stops(f)
    # Width one ramp for the first moment, hard cutoff for the second.
    u=(N-1)*G//2-G//(2*g)
    v=N*G//2-G//(2*g)
    assert (2*u+G)*g==(2*v)*g==G*(N*g-1)
    p=1-Q(f[u-2*G],C)
    em=5*p/(1-p)**2
    ep=(1-p)**-2-1
    b2=Q(C,b[v])
    mu=1000
    variance=b2-1+2*em+(1+ep)/mu
    print('N g M support_prime support_lattice',N,g,M,2*v/G,2*v/G+N)
    print('mean_deficit mean_excess pair_ceiling',*(f'{float(x):.10g}' for x in (em,ep,b2)))
    nine=10*deletion(10,1,U)
    ten=10*deletion(11,1,U)
    print('costs summed over ten readings',float(nine),float(ten))
    def report(name,loss):
        mean=1-em-loss
        floor=max(k for k in range(1001) if 2*(mean-Q(k,1000))>=ep
                  and (2*(mean-Q(k,1000))-ep)**2>=variance)
        print(name,'mean >=',int(10000*mean),'/10000 coverage >=',floor,'/1000')
        return floor
    report('cap9',nine)
    report('cap10',ten)
    mixed=(nine+2*ten)/3
    report('cap10_at_most_two_tens',mixed)
    for n in (85,83,81,79):
        both=deletion(n,10,U)
        print('aggregate threshold',n,'cost',float(both))
        report('cap10_and_total'+str(n-1),ten+both)
        report('mixed_and_total'+str(n-1),mixed+both)


if __name__=='__main__':
    main()
