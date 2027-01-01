"""Local-density models. No observations are read by this module."""
import math
import numpy as np

WINDOWS=[1_200_000_000,100_000_000_000,1_000_000_000_000,100_000_000_000_000]
GAPS=[g for g in range(1,101) if g!=2]
CAP=1_000_000
SCREENS=(1,31,97)


def primes(n):
    flags=np.ones(n+1,bool)
    flags[:2]=False
    for l in range(2,math.isqrt(n)+1):
        if flags[l]:
            flags[l*l::l]=False
    return np.flatnonzero(flags)


def roots(g,k,l):
    """How many s mod l kill at least one norm? l is prime and >=5."""
    squares={(g-2+4*j)**2%l for j in range(k)}
    return (0 in squares)+2*(l%3==1)*len(squares-{0})


def linear(g,k,l):
    return len(set(i%l for i in [0,6*g,12*(g+2)][:k]))


def row_factor(g,l,fn):
    return (l-fn(g,3,l))/(l-fn(g,2,l))


def constants():
    """Return tuple constants, a linear conditional constant and finite survival fractions."""
    ell=primes(CAP)[2:]
    # For j<k<=6, both |g-2+4j| and half any sum are <=118.
    # Non-generic local factors therefore occur only at primes below 127.
    small=ell[ell<127].tolist()
    large=ell[ell>=127].astype(float)
    chi=np.where(large%3==1,1.,-1.)
    tail={k:np.exp(np.sum(np.log1p(-k*(1+chi)/large)
                           -k*np.log1p(-1/large)-k*np.log1p(-chi/large)))
          for k in range(2,7)}
    line_tail=np.exp(np.sum(np.log1p(-3/large)-np.log1p(-2/large)-np.log1p(-1/large)))
    result={}
    for g in GAPS:
        tuple_c={}
        for k in range(2,7):
            c=(6*math.sqrt(3)/math.pi)**k*tail[k]
            for l in small:
                x=1 if l%3==1 else -1
                c*=(1-roots(g,k,l)/l)/((1-1/l)*(1-x/l))**k
            tuple_c[k]=float(c)
        line=3*line_tail
        for l in small:
            line*=row_factor(g,l,linear)/(1-1/l)
        survival={b:[math.prod(row_factor(g,l,fn) for l in small if l<=b)
                     for fn in (linear,roots)] for b in SCREENS}
        result[g]=(tuple_c,float(line),survival)
    assert abs(result[3][1]/result[6][1]-1.25)<1e-10
    assert abs((result[3][0][3]/result[3][0][2])/(result[6][0][3]/result[6][0][2])-3)<1e-10
    return result


def absolute(lo,hi,constants_by_g):
    """Modified Bateman–Horn expectation by Gauss–Legendre quadrature in s.

    The 1/3 or 1/6 multiplier accounts for the allowed residue progressions.
    The integration bounds use p, the starting norm.
    """
    x,w=np.polynomial.legendre.leggauss(128)
    forecasts={}
    for g in GAPS:
        a=math.sqrt(4*lo-3*(g-2)**2)
        b=math.sqrt(4*hi-3*(g-2)**2)
        s=(a+b)/2+(b-a)*x/2
        weights=w*(b-a)/2/(3 if g%2 else 6)
        forecasts[g]={}
        for j in range(6):
            weights=weights/np.log((s*s+3*(g-2+4*j)**2)/4)
            if j:
                forecasts[g][j+1]=float(constants_by_g[g][0][j+1]*weights.sum())
    return forecasts


def forecast():
    c=constants()
    stages=[]
    for lo,hi in zip(WINDOWS,WINDOWS[1:]):
        f=absolute(lo,hi,c)
        totals=[round(sum(f[g][k] for g in GAPS),3) for k in range(2,7)]
        ratio=(f[3][3]/f[3][2])/(f[6][3]/f[6][2])
        stages.append(dict(low=lo,high=hi,predicted=totals,contrast=round(ratio,7)))
    return stages


if __name__=='__main__':
    for line in forecast():
        print(line)
