"""Blind log-time transform and 2D phase winding. No reference data inputs."""
import os
for k in ('OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS', 'OMP_NUM_THREADS'):
    os.environ[k] = '1'
from pathlib import Path
import csv
from time import monotonic
from functools import lru_cache
import numpy as np
from scipy import fft

ROOT = Path(__file__).resolve().parent
PI = np.pi
CENTER = np.log(PI)/2
D = np.exp(2j*(PI/4-.00055))
GOLD = 2**((1+np.sqrt(5))/2)
LO, HI = 10., 6500.
SCHEMES = dict(original=(3.,1.), golden=(GOLD,.1), spread=(3.,.1), ratio=(GOLD,1.))


def samples(grid):
    h = .0001 if grid == 'A' else .00009
    n = int(np.ceil(6/h))
    return np.arange(-n, n+1)*h


def field(x, theta=0.):
    """Periodic impulse at one angle. Use Gaussian images for early times.
    x = log(t/pi)/2. The mode zero is removed. D has positive real part.
    """
    t = PI*np.exp(2*x)
    y = np.empty(len(x),complex)
    # The two convergent series exchange roles at t = pi.
    cut = np.searchsorted(x,0.)
    for start, stop, early in [(0,cut,True),(cut,len(x),False)]:
        for a in range(start,stop,256):
            b = min(a+256,stop)
            if early:
                rate = PI**2/(D*t[a:b])
                radius = int(np.ceil(np.sqrt(48/rate[-1].real)))+1
                j = np.arange(-radius,radius+1)-theta/(2*PI)
                y[a:b] = np.sqrt(PI/(D*t[a:b]))*np.exp(-rate[:,None]*(j*j)).sum(1)-1
            else:
                rate = D*t[a:b]
                j = np.arange(1,1+int(np.ceil(np.sqrt(48/rate[0].real))))
                y[a:b] = np.exp(-rate[:,None]*(j*j)) @ (2*np.cos(theta*j))
    return y


@lru_cache(maxsize=12)
def base(grid, k, probes):
    x = samples(grid)-np.log(k*probes)
    return sum(field(x, 2*PI*i/probes) for i in range(probes))/probes


def source_record(grid, b, probes=1, mode=0, bias=.01):
    taps = [1.,2.,.5,b,1/b]
    raw = np.array([base(grid,k,probes) for k in taps])
    if mode:
        # Inject in the original n-th spatial Fourier pair *before* averaging.
        angles = 2*PI*np.arange(probes)/probes
        t = PI*np.exp(2*samples(grid))[None,:]/(np.array(taps)[:,None]*probes)**2
        raw += 2*bias*np.mean(np.cos(mode*angles))*np.exp(-D*mode**2*t)
    return raw


def mixes(raw, b, weight):
    one = 3*raw[0]-raw[1]-2*raw[2]
    two = (1+b)*raw[0]-raw[3]-b*raw[4]
    return one+weight*two, one+2*two


def readout(x, grid, signal):
    """FFT on vertical lines, with local degree-13 interpolation and Newton refinement."""
    h = (x[-1]-x[0])/(len(x)-1)
    length = 2097152 if grid=='A' else 2621440
    dy = 2*PI/(length*h)
    j = np.arange(int(LO/dy)-10,int(HI/dy)+11)
    y = j*dy
    # Multiplying by exp(-s*CENTER) leaves all zeros unchanged.
    phase = h*np.exp(1j*x[0]*y)
    sigma = np.arange(-.122,1.17,.05) if grid=='A' else np.arange(-.135,1.17,.036)
    previous = None
    bad = 0
    low = []
    offset = np.arange(-6,8)
    for r in sigma:
        z = fft.ifft(signal*np.exp(x*r),length,norm='forward')[j]*phase
        vertical = np.angle(z[1:]*z[:-1].conj())
        if previous is not None:
            across = np.angle(z*previous.conj())
            w = np.rint((across[:-1]+vertical-across[1:]-up)/(2*PI)).astype(int)
            bad += np.count_nonzero((w<0)|(w>1))
            col, = np.where(w==1)
            col = col[(col>=7)&(col<len(y)-8)]
            if len(col):
                low.append((r0+1j*(y[col]+dy*.5), previous[col[:,None]+offset]))
        previous, up, r0 = z, vertical, r
    if not low:
        return np.array([],complex), int(bad), 0
    centers = np.concatenate([v[0] for v in low])
    table = np.vstack([v[1] for v in low])
    # Precompute the interpolation operator. Each polynomial uses 14 samples.
    op = np.linalg.inv(np.vander(offset-.5,increasing=True))
    coeff = op @ table.T
    deriv = np.polynomial.polynomial.polyder(coeff)
    shift = np.full(len(centers), -.5j*(sigma[1]-sigma[0])/dy)
    with np.errstate(all='ignore'):
        for _ in range(9):
            step = (np.polynomial.polynomial.polyval(shift,coeff,tensor=False) /
                    np.polynomial.polynomial.polyval(shift,deriv,tensor=False))
            shift -= step
        roots = centers+1j*dy*shift
        valid = (abs(shift)<3.8)&(abs(step)*dy<1e-10)&np.isfinite(roots)
    reject = np.count_nonzero(~valid)
    v = roots[valid&(roots.imag>LO)&(roots.imag<HI)]
    v = v[np.argsort(v.imag)]
    return v, int(bad), int(reject)


def perturb(raw, grid, b, seed, gain, noise, kind):
    rng = np.random.default_rng(seed)
    perturbed = raw*(1+gain*rng.normal(size=(5,1)))
    if not noise:
        return perturbed
    # Gaussian complex noise. For shared noise, shift a single band-limited
    # realization to all scales. A smooth gate suppresses wraparound.
    x = samples(grid)
    h = (x[-1]-x[0])/(len(x)-1)
    w = 2*PI*fft.fftfreq(len(x), h)
    for i,k in enumerate([1.,2.,.5,b,1/b]):
        if i==0 or kind=='taps':
            z = rng.normal(size=len(x))+1j*rng.normal(size=len(x))
            z = fft.ifft(fft.fft(z)*np.exp(-(w/13000)**8))
            env = .5+.5*np.cos(PI*np.clip((abs(x)-3.7)/.9,0,1))
            z = z*env/np.sqrt(np.mean(abs(z)**2))
            spectrum = fft.fft(z)
        perturbed[i] += noise*fft.ifft(spectrum*np.exp(-1j*w*np.log(k)))
    return perturbed


def taper(x):
    """Exploratory smooth window. Unity for |x| <= 5.94, zero past 6."""
    from scipy.special import betainc
    return betainc(8,8,np.clip((6.-abs(x))/.06,0.,1.))


def detect(out, tag, scheme='original', grid='A', seed=9100, gain=0., noise=0.,
           kind='taps', mode=0, probes=1, bias=.01, smooth=False):
    timer = monotonic()
    b, weight = SCHEMES[scheme]
    raw = source_record(grid,b,probes,mode,bias)
    raw = perturb(raw,grid,b,seed,gain,noise,kind)
    pair = mixes(raw,b,weight)
    if smooth:
        pair = [y*taper(samples(grid)) for y in pair]
    name = tag+'_'+scheme
    out = Path(out)
    out.mkdir(exist_ok=True,parents=True)
    paths = []
    for i, signal in enumerate(pair,1):
        v, bad, rejected = readout(samples(grid),grid,signal)
        path = out/(name+'_'+str(i)+'.csv')
        np.savetxt(path,np.c_[v.real,v.imag],delimiter=',',header='real,height',comments='',fmt='%.13f')
        paths.append([i,len(v),bad,rejected])
    print(name,paths,round(monotonic()-timer,2),'s',flush=True)
    with (out/(name+'_run.csv')).open('w',newline='') as f:
        w = csv.writer(f,lineterminator='\n')
        w.writerow(['tag','scheme','grid','seed','gain','noise','kind','mode','probes','bias',
                    'mix','found','nonunit','unresolved'])
        for entry in paths:
            w.writerow([tag,scheme,grid,seed,gain,noise,kind,mode,probes,bias,*entry])
