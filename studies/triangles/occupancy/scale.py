"""Exploratory follow-up. Contract each six-prime line by seven.
Standard Python only. Check primality by trial division using a sieve of divisors.
"""
import csv
from collections import Counter
from math import isqrt
from pathlib import Path

BASE = Path(__file__).resolve().parent


def small_primes(limit):
    flags = bytearray([1])*(limit+1)
    flags[:2] = b'\0\0'
    for d in range(2, isqrt(limit)+1):
        if flags[d]:
            start = d*d
            flags[start::d] = bytes((limit-start)//d+1)
    return [i for i, v in enumerate(flags) if v]


def coordinates(g, s):
    """Initial canonical point and integer displacement, omitting sqrt(3)."""
    if g%2 == 0:
        a = s//2
        return (a if a%3 == 1 else -a), (g-2)//2, 0, 2
    signed = s if s%3 == 1 else -s
    u = 1 if (g-2-signed)%4 == 0 else -1
    b = (g-2-u*signed)//4
    return (3*u*(g-2)+signed)//4, abs(b), u, (1 if b>0 else -1)


def counts13():
    return [sum(all((49*t*t+3*(7*(d-2)+4*i)**2)%13 for i in range(8))
                for t in range(13)) for d in range(13)]


def main():
    if not __debug__:
        raise RuntimeError('Use Python without -O')
    assert counts13() == [5,2,0,1,4,3,0,0,3,4,1,0,2]
    with (BASE/'sixes.csv').open() as f:
        rows = list(csv.DictReader(f))
    end = max(int(r['p5']) for r in rows)
    divisors = small_primes(isqrt(end))

    def prime(n):
        assert 2 <= n <= end
        for p in divisors:
            if p*p > n:
                break
            if n%p == 0:
                return False
        return True

    tally = Counter()
    matches = []
    for r in rows:
        g, s = int(r['g']), int(r['s'])
        line = [int(r['p'+str(i)]) for i in range(6)]
        a, b, u, v = coordinates(g, s)
        assert 3*u*u+v*v == 4 and a%3 == 1 and (a+b)%2 == 1
        assert (a-3*u)%7 == (b-v)%7 == 0
        x, y = (a-3*u)//7, (b-v)//7
        assert x%3 == 1 and (x+y)%2 == 1
        assert min(y,y+v)>=0  # Left endpoint is on the axis when g = 6.
        assert (y==0) == (g==6)
        for i, p in enumerate(line, 1):
            h, k = 7*x+3*u*i, 7*y+v*i
            assert h*h+3*k*k == p and h%3 == 1 and k>0
            assert (2*h-14-6*u*i)%42 == 0
        p, q = x*x+3*y*y, (x+3*u)**2+3*(y+v)**2
        d, t = (g+8)//7, s//7
        assert g == 7*d-8 and s == 7*t and q-p == 6*d
        assert [4*p,4*q] == [t*t+3*(d+e)**2 for e in (-2,2)]
        status = prime(p), prime(q)
        tally[status] += 1
        if all(status):
            assert d%13 not in {2,6,7,11}
            assert all(prime(n) for n in line)
            assert not any(prime(n) for n in range(p+6,q,6))
            assert int(r["adjacent"]) == 1
            matches.append((p,q,x,y,u,v,line[0],line[-1]))
    assert tally == {(False,False):60,(True,False):8,(False,True):5,(True,True):1}
    assert matches == [(1581171700453,1581171700531,-628715,628726,1,1,77477413322671,77477413325401)]
    print('Checked 74 contractions and wave residues. Counts for neither, left, right, both:',60,8,5,1)
    print('One prime pair and six interior primes verified by trial division.', matches[0])


if __name__ == '__main__':
    main()
