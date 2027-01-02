"""Evaluate the signed coefficients without using the row coordinates or labels."""
from itertools import product
from math import isqrt
from sympy import isprime

def signed(n):
    assert n > 0 and n % 6 == 1
    target = (n-1)//6
    # Euler's pentagonal number identity times Jacobi's cubic identity.
    # j(3j-1)/2 >= j^2 for every integer j.
    total = 0
    for j in range(-isqrt(target),isqrt(target)+1):
        rest = target - j*(3*j-1)//2
        if rest<0:
            continue
        odd = isqrt(8*rest+1)
        if odd*odd == 8*rest+1:
            total += (-1 if (j+odd//2)%2 else 1)*odd
    return total

def quartets(n):
    size = (n-1)//2
    tri = [j*(j+1)//2 for j in range(isqrt(2*size)+1)]
    zero = three = 0
    for indices in product(range(len(tri)),repeat=4):
        if sum(tri[i] for i in indices)!=size:
            continue
        marks = sum((2*i+1)%3==0 for i in indices)
        assert marks in (0,3)
        zero += marks==0
        three += marks==3
    return zero,three

def row(a,b):
    print('a b',a,b)
    print('stretch r reading signed expected prime')
    values = {13}
    failed = []
    for i in range(3):
        m = 5**i
        for r in ((-1,1) if i==0 else (-3,-1,1,3)):
            x,y = m*a-6*r,m*b+r
            n = x*x+3*y*y
            assert n>7 and n not in values
            values.add(n)
            measured = signed(n)
            expected = 2*x*(1 if x%3==1 else -1)
            prime = isprime(n)
            print(m,r,n,measured,expected,int(prime))
            if not prime:
                failed.append(n)
            assert (measured==expected) == (measured%3==2) == prime
    return failed

if __name__=='__main__':
    assert __debug__
    for n in range(1,152,6):
        z,t = quartets(n)
        assert z-2*t == signed(n)
    print('13 zero three signed',*quartets(13),signed(13))
    assert row(2464,-16408)==[]
    only, = row(10822,9590)
    p = 6637
    q, rem = divmod(only,p)
    assert rem==0 and p<=q and isprime(p) and isprime(q) and p**3>only
    print('exception',only,p,q)
    assert 7*31*211==45787==(-128)**2+3*99**2 and signed(45787)==-256
    print('unscreened composite',45787,signed(45787))
