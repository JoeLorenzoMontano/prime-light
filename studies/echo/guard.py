"""Finite-band bound, near-edge root predictions and direct check with high precision."""
from wave import *
from mpmath import mp
mp.dps=54
d=mp.log(2)
def parameter(name):
    return dict(natural=mp.log(3)/d, golden=(1+mp.sqrt(5))/2,
             tuned=(251+mp.sqrt(2)/100000)/158,locked=mp.mpf(251)/158)[name]
def F(z,r):
    return sum(1+mp.exp(t)-mp.exp(t*z)-mp.exp(t*(1-z)) for t in (d,d*r))
def cert(r,top):
    # Over the whole band, rounding the first phase gives an integer from 1 to M.
    M=int(mp.floor(top*d/(2*mp.pi)+.5))
    delta,m,n=min((abs(m*r-mp.nint(m*r)),m,int(mp.nint(m*r))) for m in range(1,M+1))
    bound=8*delta**2/(r**2/(2*mp.sqrt(2))+1/(2*mp.power(2,r/2)))
    # Use the two neighboring phase recurrences for an initial iterate.
    k=mp.power(2,r)
    a=(k-1)/(d*(1+(k-1)*r))
    eps=2*mp.pi*(m*r-n)
    phase=2*mp.pi*m/d-a*eps
    pred=(3*(d*a)**2+(1+k)*(1-r*d*a)**2)/(2*d*(1+(k-1)*r))*eps**2
    z=mp.findroot(lambda s:F(s,r),1+1j*phase,tol=mp.mpf('1e-42'))
    assert abs(F(z,r))<mp.mpf('1e-36')
    realdist=z.real-1
    edge=abs(F(1+1j*z.imag,r))
    if 10<=z.imag<=top:assert edge+mp.mpf('1e-39')>=bound
    return dict(max_m=M,m=m,n=n,phase_gap=float(delta),bound=float(bound),near_height=float(z.imag),
                predicted_offset=float(pred),outside_by=float(realdist),edge_value=float(edge))
def run():
    rows=[]
    for key in ('natural','golden','tuned','locked'):
        r=parameter(key)
        for top in [1420,1500,10000]:
            row=dict(design=key,scale=float(mp.power(2,r)),top=top,**cert(r,top))
            if top!=10000:print(key,top,row['m'],row['phase_gap'],row['bound'],row['near_height'],row['outside_by'],row['edge_value'])
            rows.append(row)
    save('guard',rows)
if __name__=='__main__':run()


def mixture_gap(top):
    """Exterior filter zero separation for the two weight settings."""
    r = parameter('natural')
    g = cert(r, top)
    first = mp.findroot(lambda z: F(z,r), 1+1j*g['near_height'])
    second = mp.findroot(lambda z: F(z,r)+4-3**z-3**(1-z), first)
    assert first.real>1 and second.real>1
    return float(abs(first-second))
