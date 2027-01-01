"""Exact leakage certificates on a UNIFORM grid. Uses no arithmetic labels."""
import argparse
from fractions import Fraction as Q
from math import factorial

SCALE = 10**36
HALF = {'six': (6, 5, 3, 1), 'forty': (40, 37, 29, 19, 10, 4, 1)}
CASES = [
    ('forty','1.4','.15','.69'),
    ('six','1.7','.21','.83'),
    ('six','1.8','.31','.80'),
]


def floor_scaled(r):
    return (r.numerator*SCALE)//r.denominator


def pi_lower():
    # Machin's identity and the alternating series. Count is even.
    def atan(k, count=36):
        lower = sum(Q((-1)**j, (2*j+1)*k**(2*j+1)) for j in range(count))
        return lower, lower+Q(1, (2*count+1)*k**(2*count+1))
    a, b = atan(5), atan(239)
    lo, hi = 16*a[0]-4*b[1], 16*a[1]-4*b[0]
    assert hi-lo < Q(1,SCALE)
    return floor_scaled(lo)


def multiples(theta, m):
    # Approximate exp(i theta) in fixed point, then multiply and round down.
    # Errors are bounded by 3/SCALE for the first angle, 8*j/SCALE at j.
    assert 0 < theta < 4
    degree = 66
    assert theta**(degree+1)/factorial(degree+1) < Q(1,SCALE)
    val = [theta**j/factorial(j)*((-1)**(j//2)) for j in range(degree+1)]
    p, q = floor_scaled(sum(val[::2])), floor_scaled(sum(val[1::2]))
    x, y = SCALE, 0
    for j in range(1,m+1):
        x, y = (x*p-y*q)//SCALE, (x*q+y*p)//SCALE
        assert 24*j < SCALE
        yield x,y


def kernels(b, d, m):
    """Cosine integrals of the passed window, multiplied by SCALE."""
    a = b-d
    result = [floor_scaled(b-d/2)]
    u,v = d.numerator,d.denominator
    for j, ((ca,sa),(cb,sb)) in enumerate(zip(multiples(a,m),multiples(b,m)),1):
        w = j*u
        value = 60*v**3*((w*w-12*v*v)*(cb-ca)-6*v*w*(sb+sa))
        result.append(value//(j*w**5))
    err = 1+16*(60/d**3+360/d**4+720/d**5)
    return result,err


def certificate(name,b,d,cut=2048):
    """Two-sided rational bounds on the absolute sum of the residual taps."""
    b,d = Q(b),Q(d)
    pi = pi_lower()
    assert 0 < d < b < Q(pi,SCALE)
    h = HALF[name]
    r = len(h)-1
    assert cut > r
    norm = 2*sum(map(abs,h))-abs(h[0])
    kernel,err = kernels(b,d,cut+r)
    num = 0
    for j in range(cut+1):
        retained = sum(h[abs(l)]*kernel[abs(j-l)] for l in range(-r,r+1))
        ideal = pi*h[j] if j<=r else 0
        num += (1 if j==0 else 2)*abs(ideal-retained)
    # Work in units of 1/SCALE for the whole finite sum.
    error = norm*(2+(2*cut+1)*err)
    z = d*(cut-r)
    tail = 2*norm*(40/z**3+180/z**4+288/z**5)
    return (num-error)/(pi+2), (num+error+SCALE*tail)/pi


def certify():
    if not __debug__:
        raise RuntimeError('Use Python without -O for all assertions')
    for name,b,d,cap in CASES:
        low,high = certificate(name,b,d)
        assert 0 < low <= high < Q(cap) < 1, (name,b,d,high)
    return True


if __name__=='__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check',action='store_true')
    opts = parser.parse_args()
    certify()
    if not opts.check:
        for name,b,d,cap in CASES:
            low,high=certificate(name,b,d)
            print(name,b,d,f'{float(low):.8f} .. {float(high):.8f}', 'bound',cap)
    print('All uniform-grid leakage certificates passed.')
