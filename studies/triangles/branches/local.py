"""Local divisibility checks for whole fivefold rows and the scattered example."""
from math import isqrt
from minimum import PRIMES, EXAMPLE


def forms(depth):
    return [(1,-1),(1,1)]+[(5**r,k) for r in range(1,depth+1) for k in (-3,-1,1,3)]


def good(terms,p,d,t):
    return all(((m*t)**2+3*(m*d+2*k)**2)%p for m,k in terms)


def check():
    for depth in range(1,7):
        terms=forms(depth)
        rules={}
        for p in PRIMES:
            if p<5 or p>2*len(terms):
                continue
            choices={d for d in range(p) if any(good(terms,p,d,t) for t in range(p))}
            if len(choices)<p:
                rules[p]=choices
        if depth==4:
            assert rules=={7:{0},19:set(range(19))-{2,3,4,15,16,17}}
        if depth==6:
            assert all(not good(terms,19,d,t) for d in range(19) for t in range(19) if d or t)
        minimum=next(d for d in range(3,134) if all(d%p in vals for p,vals in rules.items()))
        assert minimum==[7,7,7,7,14,133][depth-1]
    d,t=EXAMPLE
    assert (d+5*t)%19==16 and ((625*t)**2+3*(625*d-6)**2)%19==0
    hits=[]
    for r in range(6):
        scale=5**r
        for k in ((-1,1) if r==0 else (-3,-1,1,3)):
            n=(-317*scale)**2+3*(213*scale+k)**2
            if all(n%j for j in range(2,isqrt(n)+1)):
                hits.append((r,k,n))
    assert hits==[(0,1,237877),(2,1,147904453),(4,1,92421111253)]
    print('Fivefold local restrictions and three isolated primes verified.')


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Use assertions')
    check()
