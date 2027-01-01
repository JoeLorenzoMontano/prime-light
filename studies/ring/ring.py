"""One continuum ring. Generate its signal and crossings before loading any labels."""
import os
for name in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):
    os.environ[name]='1'
import numpy as np
from scipy.fft import ifft
from pathlib import Path
import csv,sys,math
ROOT=Path(__file__).resolve().parent
LIMIT=1420
GRIDS={'A':(.0125,20,.00225,56.),'B':(.01,20,.00275,62.)}
def write(filename,rows):
    with (ROOT/filename).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
        w.writeheader();w.writerows(rows)

def primitive(row,m):
    """Recover the least period compatible with values on invertible labels."""
    for q in range(1,m+1):
        if m%q:continue
        d={}
        if all(d.setdefault(k%q,v)==v for k,v in row.items()):
            v=np.array([d.get(i,0) for i in range(q)],complex)
            assert sum(abs(v)>.5)==sum(math.gcd(i,q)==1 for i in range(q))
            return v
    raise ValueError('No period')

def channels():
    with (ROOT/'routing'/'signs.csv').open() as f:rows=list(csv.DictReader(f))
    out={}
    for r in rows:
        w=primitive({int(k[5:]):int(v) for k,v in r.items() if k.startswith('sign_')},24)
        out[len(w)*int(w[-1].real)]=w
    assert len(out)==8
    return out

def spec(tag):
    dt,lg,delta,tail=GRIDS[tag]
    L=2**lg
    return dt,L,np.pi/4-delta,tail,2*np.pi/(L*dt)

def bases(q,tag):
    dt,L,alpha,tail,h=spec(tag)
    u=h*np.arange(1+int(np.ceil(.5*np.log(tail*q/(np.pi*np.cos(2*alpha)))/h)))
    return u,alpha

def sample(q,tag,sites=24,detune=0.,spread=0.,scramble=False):
    """Sample the common field at q of the sites. Grouping by q avoids storing unused data."""
    assert sites%q==0
    u,alpha=bases(q,tag)
    tau=np.pi*np.exp(2*u)/q
    n=np.arange(1,1+int(np.ceil(np.sqrt(spec(tag)[3]/(tau[0]*np.cos(2*alpha))))))
    angle=np.arange(sites)*2*np.pi/sites
    if detune:angle+=detune*np.random.default_rng(418).standard_normal(sites)
    theta=angle[::sites//q]
    # Complex, decaying Fourier modes of a point pulse with its spatial mean removed.
    gen=n**2*(np.cos(2*alpha)+1j*np.sin(2*alpha)*(1+spread*(n/100)**2))
    F=np.exp(-tau[:,None]*gen)
    if scramble:F*=np.exp(2j*np.pi*np.random.default_rng(24).random(len(n)))
    B=np.outer(n,theta)
    return F@(2*np.cos(B)),F@(-2*n[:,None]*np.sin(B))

def project(w,tag,field):
    q=len(w);a=int(w[-1].real<0)
    u,alpha=bases(q,tag)
    mask=np.fft.fft(w)/(2*q*(1j**a))
    eps=1 if q==1 else np.sum(w*np.exp(2j*np.pi*np.arange(q)/q))/(1j**a*np.sqrt(q))
    assert abs(abs(eps)-1)<1e-9
    pref=np.exp((.5+a)*(u+1j*alpha)-.5j*np.angle(eps))
    f=field[a]
    # Independent circular complex noise per probe, referenced to the spatial RMS at each time.
    noise_scale=abs(pref)*np.linalg.norm(mask)*np.sqrt(np.mean(abs(f)**2,axis=1))
    return pref*(f@mask),noise_scale

def response(y,q,tag):
    dt,L,alpha,tail,h=spec(tag)
    buf=np.zeros(L,complex);buf[:len(y)]=y
    buf[0]*=.5
    count=int((LIMIT+1)/dt)+1
    z=ifft(buf,overwrite_x=True,workers=1)[:count].copy()*L
    if q==1:
        # Trapezoidal finite part for the missing spatial mean (pole regularization).
        s=.5+1j*np.arange(count)*dt
        z+=.5*np.exp(.5j*alpha)*(.5+1/np.expm1(-s*h))
    return z.real*(2*h)

def roots(v,tag):
    dt=spec(tag)[0]
    j=np.where(np.signbit(v[:-1])!=np.signbit(v[1:]))[0]
    j=j[(j*dt>=10-dt)&(j*dt<LIMIT)]
    off=np.arange(-4,6)
    p=np.linalg.solve(np.vander(off-.5,increasing=True),v[j[:,None]+off].T)
    lo=np.full(len(j),-.5);hi=-lo
    for _ in range(38):
        x=(lo+hi)/2
        rising=np.signbit(np.polynomial.polynomial.polyval(x,p,tensor=False))==np.signbit(v[j])
        lo=np.where(rising,x,lo);hi=np.where(rising,hi,x)
    t=(j+.5+(lo+hi)/2)*dt
    return t[(t>10)&(t<LIMIT)]

def signals(ch,tag,sites=24,**kwargs):
    out={}
    for q in sorted(set(map(len,ch.values()))):
        f=sample(q,tag,sites,**kwargs)
        for key,w in ch.items():
            if len(w)==q:out[key]=project(w,tag,f)
    return out

def generate(tag):
    ch=channels()
    obs=signals(ch,tag)
    rows=[]
    for k,(y,_) in obs.items():
        t=roots(response(y,len(ch[k]),tag),tag)
        print(tag,k,len(t),t[:2],t[-1],min(np.diff(t)),flush=True)
        rows.extend(dict(channel=k,height='%.13f'%x) for x in t)
    write('heights_'+tag+'.csv',rows)
if __name__=='__main__':
    for tag in sys.argv[1:] or GRIDS:generate(tag)
