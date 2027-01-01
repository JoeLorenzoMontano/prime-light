"""Read out the positive-height spectra. Labels enter only after reconstruction."""
from ring import *
from phase import complex_channels
from forecast import truth

def load(prefix):
    d=np.loadtxt(ROOT/(prefix+'.csv'),delimiter=',',skiprows=1)
    return {int(k):d[d[:,0]==k,1] for k in np.unique(d[:,0]).astype(int)}

def readout(ch,spec,n,T=1420,negative=False):
    sign=-1 if negative else 1
    v=np.zeros(len(n))
    for k,w in ch.items():
        t=spec[k]
        W=1-np.cos(2*np.pi*t/T)
        for j in range(0,len(n),384):
            ix=slice(j,j+384)
            x=n[ix]
            arg=np.outer(np.log(x),t)
            phases=w[x%len(w)]
            v[ix]+=phases.real*(np.cos(arg)@W)
            if np.any(w.imag):v[ix]+=sign*phases.imag*(np.sin(arg)@W)
    return v*(-2*np.pi/T/len(ch))*np.sqrt(n)/np.log(n)

def candidates(cap=30000):
    out=np.arange(7,cap+1)
    return out[np.gcd(out,120)==1]

def stats(n,v):
    true=truth(int(max(n)))[n]
    fail=(v>.75)!=true
    return dict(first=int(n[fail][0]) if fail.any() else 0,
         **{'errors_'+str(m):int(sum(fail&(n<=m))) for m in [5000,10000,15000,20000,30000] if m<=n[-1]+10},
         extras=int(sum(fail&~true)),missed=int(sum(fail&true)))
def base():
    for name in ['heights','phase']:
        a,b=[load(name+'_'+tag) for tag in GRIDS]
        print(name,sum(map(len,a.values())),max(max(abs(a[k]-b[k])) for k in a),flush=True)
    n=candidates()
    ch=complex_channels()
    s=load('phase_A')
    y=readout(ch,s,n)
    print('60',stats(n,y),flush=True)
    i=np.where(n==10151)[0][0]
    print(n[i-3:i+4],y[i-3:i+4],flush=True)
    x=readout(channels(),load('heights_A'),n)
    print('24',stats(n,x),flush=True)
    np.savetxt(ROOT/'same_band.csv',np.c_[n,x,y],delimiter=',',header='n,ring24,ring60',comments='',fmt=['%d','%.9f','%.9f'])
if __name__=='__main__':base()
