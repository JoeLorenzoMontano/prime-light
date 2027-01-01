"""Numerical comparison with an equal number of ordinary zeta tones."""
from scores import data, np, echo, labels, HOME, write
import sys
NAMES=['shared','square_only','triangle_only','p12','p8','m8','m24','p24']
def signs(n):
    a=np.where(n%4==1,1,-1)
    b=np.where(n%3==1,1,-1)
    c=np.where((n%8==1)|(n%8==7),1,-1)
    if not np.all(np.gcd(n,24)==1):raise ValueError('Use unit residues only')
    return np.array([np.ones_like(a),a,b,a*b,c,a*c,b*c,a*b*c])
def extended_ref():
    sys.path.insert(0,str(HOME.parents[1]/'horizon'/'tones'))
    from generate import frequency_samples,find
    roots=find(frequency_samples(limit=12000,step=.0125,N=2**23,alpha=np.pi/4-.00068,M=124),.0125)
    assert np.max(abs(roots[:10000]-np.loadtxt(HOME.parent/'windows'/'fourier.txt')))<1.e-6
    np.savetxt(HOME/'wide.csv',roots[:sum(len(data(k)) for k in NAMES)],header='height',comments='',fmt='%.14f')
def experiment(n,grid='A'):
    t=[data(k,grid) for k in NAMES]
    X=np.array([echo(u,n) for u in t])
    S=signs(n)
    long=np.loadtxt(HOME/'wide.csv',skiprows=1)
    assert len(long)==sum(map(len,t))
    return dict(shared=X[0],coded=(X*S).mean(0),permuted=(X*S[[0,1,2,3,4,5,7,6]]).mean(0),wide=echo(long,n,long[-1]))
if __name__=='__main__':
    extended_ref()
    v=np.loadtxt(HOME/'wide.csv',skiprows=1)
    print(len(v),'ordinary heights ending at',v[-1])
