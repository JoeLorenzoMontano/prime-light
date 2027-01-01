"""Independent analytic benchmark and labeled diagnostics only. Never used by either solver."""
from readout import *
from scipy.special import loggamma, bernoulli, factorial

def zeta_one(t,N=None,order=14):
    """Independent ideal modular check at Re=1, away from its pole."""
    if N is None:N=max(80,int(max(t)/3)+40)
    l=np.log(np.arange(1,N))
    a=np.exp(-l)
    coeffs=bernoulli(2*order)[2::2]/factorial(np.arange(2,2*order+1,2))
    s=1+1j*t
    tail=N/(s-1)+.5
    rising=s/N
    for j,b in enumerate(coeffs):
        tail+=b*rising
        rising*=((s+2*j+1)/N)*((s+2*j+2)/N)
    z=tail*np.exp(-s*np.log(N))
    for i in range(0,len(s),1024):
        z[i:i+1024]+=np.exp(-1j*np.outer(t[i:i+1024],l))@a
    return z

def exact(t,name):
    z=zeta_one(t)
    s=np.exp(-2j*(loggamma(.5+.5j*t).imag-.5*t*np.log(np.pi)))*z.conj()/z
    if name=='square_angle':
        v=np.exp(.5j*t*np.log(2))
        g=1+np.sqrt(.5)*v
        s*=g/g.conj()/v
    return s
def label(n):
    p=next(j for j in range(2,n+1) if n%j==0)
    x=n; mult=0
    while x%p==0:
        x//=p;mult+=1
    return ('mixed',0.) if x>1 else ('prime' if mult==1 else 'power',np.log(p)/n)
def numerical():
    rows=[];checks=[]; ints=np.arange(2,33); u=np.log(ints)
    for tag in ['circle','circle_fine','square_angle','fifth_angle']:
        t,s=read(tag)
        if tag!='fifth_angle':
            diff=abs(s-exact(t,tag))
            checks.append(dict(solver=tag,n=len(t),maximum=max(diff),median=np.median(diff),worst_t=t[diff.argmax()]))
            assert max(diff)<1e-6
        for span in [125,250,500,1000]:
            mask=t<=span
            res,w=phase(t[mask],s[mask])
            a=channel(t[mask],res,w,u)*u
            for n,c in zip(ints,a):
                kind,v=label(n)
                rows.append(dict(solver=tag,span=span,n=n,category=kind,base_expected=v,measured=c))
    print(checks);save('agreement',checks);save('channels',rows)
    for tag in ['circle','circle_fine']:
        for suffix,end in [('_peaks',32),('_wide',101)]:
            vals=np.genfromtxt(HERE/(tag+suffix+'.csv'),names=True,delimiter=',')['exp_frequency']
            want={n for n in range(2,end+1) if label(n)[1]>0}
            hits={round(v) for v in vals if abs(v-round(v))<.05 and round(v) in want}
            print(tag,suffix,len(vals),len(hits),'misses',want-hits, 'max offset',max(abs(vals-vals.round())))
            assert len(vals)==len(hits)
            assert want-hits==({32} if end==32 else set())
def noise():
    rng=np.random.default_rng(20261231)
    u=np.log(np.arange(2,32))
    valid=np.array([label(n)[1]>0 for n in range(2,32)])
    rows=[]
    for name in ['circle','circle_fine']:
        t,s=read(name)
        for span in [125,250,500,1000]:
            z=s[t<=span];x=t[t<=span]
            W=-2*u[:,None]*np.sin(np.outer(u,x))
            for sigma in [0.,.001,.01,.05,.1,.2]:
                n=200 if sigma else 1
                vals=[]
                for i in range(n):
                    q=z+sigma*(rng.standard_normal(len(z))+1j*rng.standard_normal(len(z)))
                    y,w=phase(x,q)
                    vals.append(W@(y*w))
                vals=np.array(vals); hits=vals>.015
                rows.append(dict(solver=name,span=span,sigma=sigma,trials=n,recall=hits[:,valid].mean(),
                        false_positive_rate=hits[:,~valid].mean(),all_correct=(hits==valid).all(axis=1).mean(),
                        median_11=np.median(vals[:,9]),std_11=np.std(vals[:,9])))
    save('noise',rows)
if __name__=='__main__':numerical();noise()
