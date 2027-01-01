"""Trial division for all twelve norms from one segment. Python standard library."""
from math import isqrt

D, T = 5_067_699, 9_724_043


def coordinates(d, t):
    signed = t if t%3 == 1 else -t
    u = 1 if (d - 2 - signed)%4 == 0 else -1
    b = (d - 2 - u*signed)//4
    return (3*u*(d-2) + signed)//4, abs(b), u, (1 if b>0 else -1)


def prove(values):
    limit = isqrt(max(values))
    sieve = bytearray([1])*(limit + 1)
    for d in range(2, isqrt(limit)+1):
        if sieve[d]:
            sieve[d*d::d] = bytes((limit-d*d)//d+1)
    divisors = [p for p in range(2,limit+1) if sieve[p]]
    for n in values:
        assert n > 19 and all(n%p for p in divisors if p*p<=n)
    print("All twelve verified by trial division with primes through",limit)


def main():
    if not __debug__:
        raise RuntimeError('Use Python without -O')
    a,b,u,v = coordinates(D,T)
    print('a b u v:',a,b,u,v)
    assert a%3==1 and (a+b)%2==1 and 3*u*u+v*v==4
    assert D==a*u+b*v+2 and T==abs(a*v-3*b*u)
    scores = {}
    values = []
    for m in (1,5,7):
        scores[m] = []
        for i in (range(2) if m==1 else range(1,m)):
            x,y = m*a+3*u*i,m*b+v*i
            h = 2*(-x if m==5 else x)
            n = x*x + 3*y*y
            assert y>0 and h%3==2 and n%6==1
            assert 4*n == m*m*T*T + 3*(m*(D-2)+4*i)**2
            scores[m].append(h)
            values.append(n)
            print(m,i,n,h,n%42)
    assert len(set(values)) == 12
    assert all(h+k==sum(scores[1]) for h,k in zip(scores[5],scores[7][1:-1]))
    prove(values)


if __name__=='__main__':
    main()
