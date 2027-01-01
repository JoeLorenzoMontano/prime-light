"""Independent circle response by probe mixing, checked against completed L-values."""
from pathlib import Path
import csv
import math
import os

for key in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ[key] = "1"
import numpy as np
import mpmath as mp
from scipy.special import loggamma

HERE = Path(__file__).resolve().parent
TEST = np.array([15., 30., 45., 100., 350., 1420.])
SHIFT = np.pi/4 - .002
N = np.arange(24)
C4 = np.array([0,1,0,-1])[N % 4]
C3 = np.array([0,1,-1])[N % 3]
C8 = np.array([0,1,0,-1,0,-1,0,1])[N % 8]
SIGNS = {1:np.ones(24,dtype=int), -4:C4, -3:C3, 12:C3*C4, 8:C8,
         -8:C4*C8, -24:C3*C8, 24:C3*C4*C8}

def transfer(t, d):
    """Log10 of the modulus of the gamma factor normalized by its t=0 value."""
    b = .75 if d < 0 else .25
    g = loggamma(b+.5j*t).real-loggamma(b)
    if d == 1:
        g += math.log1p(4*t*t)
    return g / math.log(10)

def reference(t, d):
    """Arbitrary-precision check using the Hurwitz zeta series decomposition."""
    s = mp.mpc(.5,float(t))
    f = abs(d)
    h = (s+int(d<0))/2
    if d == 1:
        factor = s*(s-1)*mp.zeta(s)
    else:
        factor = sum(int(SIGNS[d][r])*mp.zeta(s,mp.mpf(r)/f)
                     for r in range(1,f) if SIGNS[d][r]) / mp.power(f,s)
    value = mp.power(f/mp.pi,h)*mp.gamma(h)*factor
    assert abs(value.imag) < mp.mpf('1e-26')*abs(value.real)
    return value.real

def measure(d, alpha):
    """Directly sum the damped oscillatory modes. Exploit reflection in log time."""
    f = abs(d)
    odd = int(d < 0)
    h = .000125
    z = np.arange(0,7,h) + 1j*alpha
    v = (np.pi/f)*np.exp(2*z)
    # Start with the prescribed period and compute weights of the 24 equally spaced probes.
    weights = np.fft.fft(SIGNS[d])/24
    top = int(np.sqrt(58/v[0].real))
    modes = np.arange(1,top+1)
    # Linearity lets us apply the probe sum to each mode before integrating in time.
    gain = np.exp((2j*np.pi/24)*np.outer(modes,N)) @ weights
    assert np.max(abs(gain-SIGNS[d][modes%24])) < 1e-11
    gain = np.rint(gain.real) * modes**odd
    trace = np.zeros(len(z),complex)
    for i in range(0,len(z),128):
        m = int(np.sqrt(58/v[i].real))
        if m==0:break
        x = v[i:i+128,None]*modes[None,:m]**2
        matrix = 2*np.exp(-x)
        if d == 1:
            matrix *= 2*x*(2*x-3)
        trace[i:i+128] = matrix @ gain[:m]
    trace *= np.exp((.5+odd)*z)
    trace[0] *= .5
    return 2*h*(np.exp(1j*np.outer(TEST,z.real)) @ trace).real

def rows():
    mp.mp.dps = 42
    for d in SIGNS:
        shifted = measure(d,SHIFT)
        real = measure(d,0)
        for i,t in enumerate(TEST):
            ref = reference(t,d)
            goal = float(ref*mp.exp(mp.mpf(float(SHIFT))*float(t)))
            err = abs(shifted[i]-goal)/abs(goal)
            yield dict(D=d,height=int(t),gamma_log10=f'{transfer(t,d):.9f}',
                       real_exact_log10=f'{float(mp.log10(abs(ref))):.9f}',
                       real_quadrature=f'{real[i]:.11e}',shifted_quadrature=f'{shifted[i]:.11e}',
                       shifted_reference=f'{goal:.11e}',shifted_relative_error=f'{err:.5g}')

def main():
    result = list(rows())
    worst = max(float(x['shifted_relative_error']) for x in result)
    assert worst < 1e-6
    with (HERE/'response.csv').open('w',newline='') as out:
        f = csv.DictWriter(out,fieldnames=result[0],lineterminator='\n')
        f.writeheader()
        f.writerows(result)
    print('Samples',len(result),'max shifted relative error',worst)

if __name__=='__main__':
    main()
