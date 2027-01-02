"""Exploratory tests. The original precommitted score remains in results.txt."""
from math import comb, isqrt, log, sqrt
from random import Random
from sympy import isprime
from plan import N,S,SEED
from audit import select,load,RES,upper
import sys


def tail(k,p,q):
    return sum(comb(N,i)*p**i*(q-p)**(N-i) for i in range(k+1)),q**N


def main():
    assert __debug__
    data=load(sys.argv[1])
    # Without the distinctness rule, take the first N eligible proposals.
    # Abort this exploratory test on any repeated scale.
    rng=Random(SEED)
    accepted=[]
    while len(accepted)<N:
        c,d=rng.randint(1,2*S),rng.randint(1,isqrt(4*S*S//3))
        h=c*c+3*d*d
        if S*S<h<=4*S*S and isprime(h):
            accepted.append(h)
    assert len(set(accepted))==N and accepted==list(data)
    print('First N eligible proposals with replacement were distinct.')
    selected=failed=allflags=missing=0
    hist=[0]*11
    for rows in data.values():
        stop,left,row=select(rows)
        if row is None:
            missing+=1
        else:
            z=sum(i<=RES for i in row[2])
            hist[z]+=1
            allflags+=z
            failed+=int(z>0)
            selected+=1
    print('selected by number of composite readings',*hist)
    print('total composite positions, expected probe flags',allflags,allflags/10)
    print('sample coverage floor from all selected positions',selected-allflags,'of',N)
    print('genuine selected witnesses, direct 99% shell lower',selected-failed,
          f'{(selected-failed)/N-sqrt(log(100)/(2*N)):.9f}')
    scores=[list(map(int,x.split())) for x in open('probes.txt').read().splitlines()[1:]]
    B=sum(x[-1] for x in scores)
    assert len(scores)==N and sum(x[2]==0 for x in scores)==missing
    print('precommitted probe upper false count at observed flags',B,upper(selected,B))
    # A missing row contributes a flag iff its independent probe index is zero.
    z=B+sum(x[2]==0 and x[5]==0 for x in scores)
    a,b=tail(z,1,20)
    print('exploratory flag count including index-zero misses',z)
    print('iid reference lower tail at half coverage',f'{a/b:.9f}')
    # If the population coverage is at most k/1000, the flag probability
    # must be at least (1000-k)/10000. Compute the largest rejected k.
    lo,hi=-1,1000
    while hi-lo>1:
        m=(lo+hi)//2
        a,b=tail(z,1000-m,10000)
        if 100*a<=b:
            lo=m
        else:
            hi=m
    print('exploratory iid inversion, rejected coverage through',lo,'/1000')


if __name__=='__main__':
    main()
