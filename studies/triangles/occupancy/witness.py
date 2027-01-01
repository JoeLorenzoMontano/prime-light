"""Check the minimum span in the ordered 1 mod 6 sequence. No scan archive needed."""
from math import isqrt
from sympy import isprime
from sympy.ntheory.primetest import mr

SPLIT=2424536933
ALL=1035591569467
# Sorenson & Webster, Strong pseudoprimes to twelve prime bases, Theorem 1.1.
BASES=[2,3,5,7,11,13,17,19,23,29,31,37,41]
LIMIT=3317044064679887385961981


def check(a,require_all=False):
    assert 7<a and a%7==0 and a%2==1 and a%3
    line=[a*a+12*j*j for j in range(1,7)]
    assert line[-1]<LIMIT
    ordinary=[]
    for n in range(line[0],line[-1]+1):
        decision=bool(mr(n,BASES))
        assert decision==isprime(n)
        if decision:
            ordinary.append(n)
    assert [n for n in ordinary if n%6==1]==line
    if require_all:
        assert ordinary==line
    assert [n%42 for n in line]==[19,13,31,31,13,19]
    assert (a*a)%49==(a*a+12*49)%49==0
    assert [q-p for p,q in zip(line,line[1:])]==[36,60,84,108,132]
    assert line[-1]-line[0]==420
    extra=sorted(set(ordinary)-set(line))
    print('a =',a,'first',line[0],'last',line[-1],'other prime offsets',[x-line[0] for x in extra])
    return line,extra


def small_bends():
    # For a six-point shortest-step run of span <=420, a turn requires
    # q<=3*70^2+4. The last point would then be at most 15124.
    limit=3*70**2+4+420
    points=[]
    for n in range(7,limit+1,6):
        if any(n%j==0 for j in range(2,isqrt(n)+1)):
            continue
        representations=[]
        for b in range(1,isqrt(n//3)+1):
            a=isqrt(n-3*b*b)
            if a*a+3*b*b==n:
                representations.append((a if a%3==1 else -a,b))
        assert len(representations)==1
        points.append(representations[0])
    longest=span=1
    steps=0
    for (x,y),(u,v) in zip(points,points[1:]):
        short=(x-u)**2+3*(y-v)**2==12
        steps+=short
        span=span+1 if short else 1
        longest=max(longest,span)
    assert (len(points),steps,longest)==(871,27,3)
    print('Small case:',len(points),'points,',steps,'shortest steps, longest run',longest)


def main():
    if not __debug__:
        raise RuntimeError('Use Python without -O')
    small_bends()
    check(ALL,True)
    line,extra=check(SPLIT)
    assert [n-line[0] for n in extra]==[10,82,148,328]


if __name__=='__main__':
    main()
