"""Exact rational enclosure of the two singleton statistics on archived counts."""
from collections import Counter
from fractions import Fraction as F
from math import ceil, log, sqrt
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
s = F(9,4)
N = 48

def integral(n):
    """Enclose integral t (1-t)^(n-2) exp(s t) dt with positive series."""
    assert n >= 2
    term = F(1,n*(n-1))
    subtotal = term
    for j in range(1,N+1):
        term *= s*(j+1)/(j*(n+j))
        subtotal += term
    rho = s/(N+1)
    return subtotal, subtotal+term*rho/(1-rho)

def void():
    term = subtotal = F(1)
    for j in range(1,N+1):
        term *= s/j
        subtotal += term
    rho = s/(N+1)
    return 1/(subtotal+term*rho/(1-rho)),1/subtotal

def check(label,xs):
    freq = Counter(xs)
    M = len(xs)
    assert M==2048
    u,v = void()
    a_lo = (1-(1+s)*v)/s
    a_hi = (1-(1+s)*u)/s
    A = sum(F(c,M*(k+1)) for k,c in freq.items() if k)
    B_lo = B_hi = F(0)
    for k,n in freq.items():
        for j,m in freq.items():
            if not k*j:
                continue
            weight = F(n*m*k*j,M*M)
            lo,hi = integral(k+j)
            B_lo += weight*lo
            B_hi += weight*hi
    Q_lo = B_lo+s*a_lo-2*s*A
    Q_hi = B_hi+s*a_hi-2*s*A
    assert 0<=Q_lo<=Q_hi and Q_hi-Q_lo<F(1,10**40)
    mean = F(sum(xs),M)
    gap = abs(F(freq[0],M)-(u+v)/2)
    i = min(range(1,22),key=lambda j:sqrt(float(Q_hi)*j*log(2))+float(max(mean,s))/2**j)
    bound = sqrt(float(Q_hi)*i*log(2))+float(max(mean,s))/2**i
    # Certified rounded bound follows from log(2)<7/10 and rational Q upper bound.
    h = next(F(k,10000) for k in range(1,100001)
             if F(k,10000)>max(mean,s)/2**i and
             (F(k,10000)-max(mean,s)/2**i)**2 >= Q_hi*F(7*i,10))
    assert float(gap)<bound+1e-12
    print(label,"scales",M,"hits",sum(xs),"empty",freq[0])
    print("s A a B sa Q void_gap illustrative_bound delta certified_upper")
    print(*(f"{float(value):.10f}" for value in
          (s,A,a_lo,B_lo,s*a_lo,Q_lo,gap,bound,F(1,2**i),h)))
    print("rational interval for Q times 10^12",Q_lo*10**12//1,ceil(Q_hi*10**12))

if __name__=="__main__":
    assert __debug__
    rows=[list(map(int,line.split())) for line in (ROOT/'genuine/witnesses.txt').read_text().splitlines()]
    assert all(len(row)%2==0 for row in rows)
    first={c*c+3*d*d:len(pts)//2 for c,d,*pts in rows}
    rows=[line.split() for line in (ROOT/'tones/pairs.txt').read_text().splitlines()[1:]]
    second={int(line[0]):int(line[2]) for line in rows}
    assert first.keys().isdisjoint(second)
    check('genuine',list(first.values()))
    check('tones',list(second.values()))
