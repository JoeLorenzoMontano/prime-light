"""Project measured heights to a locally weighted sum. No prime table used here."""
from low import ROOT,RING,np,complex_channels,save
from scipy.special import spherical_jn

Q=60
WEIGHTS={
 'point':[1],
 'four':[4,3,1],
 'six':[6,5,3,1],
 'dozen':[12,10,6,2],
 'forty':[40,37,29,19,10,4,1],
 'twentytwo':[22,20,15,9,4,1],
 'lobes':[4,3,2,4,8,10,8,4,1],
 'small':[0,5,14,17,12,5,1],
 'ten':[10,8,5,2,1],
}
def spectrum(tag):
    low,hi=[np.loadtxt(d/(name+'_'+tag+'.csv'),delimiter=',',skiprows=1)
            for d,name in [(ROOT,'low'),(RING,'phase')]]
    z=np.vstack([low,hi])
    return {int(k):np.sort(z[z[:,0]==k,1]) for k in range(16)}

def polynomial(cs,y):
    """Arguments y = 2 cos(theta)."""
    v,w=0.,0.
    for a in cs[:0:-1]:
        v,w=a+y*v-w,v
    return cs[0]+y*v-2*w

def signal(ns,T,styles,tag='A',control=False,cap=np.pi):
    # Positive heights suffice after conjugate channels are combined.
    # The smooth edge depends on local frequency theta = q gamma / n.
    ch=complex_channels()
    spec=spectrum(tag)
    masses=np.array([0 if s=='hann' else 2*sum(WEIGHTS[s])-WEIGHTS[s][0] for s,h in styles])
    out=np.zeros((len(ns),len(styles)))
    maxima=0
    for k,chi in ch.items():
        g=spec[k][spec[k]<=T]
        maxima+=len(g)
        scramble=np.random.default_rng(108+k).uniform(-np.pi,np.pi,len(g)) if control else 0.
        for i in range(0,len(ns),192):
            ix=slice(i,i+192)
            n=ns[ix,None]
            r=np.log(n)*g+scramble
            theta=(Q/n)*g
            y=2*np.cos(theta)
            edge=np.minimum(Q*T/n,cap)
            w=chi[n%len(chi)]
            cross=w.real*np.cos(r)
            if np.any(w.imag):cross+=w.imag*np.sin(r)
            si={}
            for j,(s,h) in enumerate(styles):
                if s=='hann':
                    W=(1-np.cos(2*np.pi*g/T))*(g>10)*np.pi*n/(T*Q)
                else:
                    if h not in si:
                        x=np.clip((edge-theta)/h,0,1)
                        si[h]=x*x*x*(10+x*(-15+6*x))
                    W=polynomial(WEIGHTS[s],y)*si[h]
                out[ix,j]+=(cross*W).sum(axis=1)
    vals=(Q/len(ch))/np.log(ns[:,None])*(masses-2*out/np.sqrt(ns[:,None]))
    return vals,maxima


def kernel0(x,edge,h):
    # Average the sinc response over a Beta(3,3) distribution of cutoffs.
    s=abs(x)*(h/2)
    near=s<1e-5
    phi=np.where(near,1-s*s/14,15*spherical_jn(2,s)/np.where(near,1,s*s))
    mid=edge-h/2
    return mid/np.pi*np.sinc(mid*x/np.pi)*phi


def kernel(x,c,edge,h):
    return sum(c[abs(j)]*kernel0(x+j,edge,h) for j in range(1-len(c),len(c)))


def small(tag='A',limit=300):
    n=np.arange(7,limit+1)
    n=n[np.gcd(n,60)==1]
    y,_=signal(n,1420,[('hann',0)],tag)
    return n,y[:,0]


def corrections(ns,T,styles,tag='A',cap=np.pi,cutoff=300000):
    # Positive powers of 2,3,5 contribute through primitive inducing characters.
    # Higher powers of the other small bases are estimated from low-n scores.
    a,b=small(tag)
    ch=complex_channels()
    total=np.zeros((len(ns),len(styles)))
    aux=np.zeros_like(total)
    edge=np.minimum(Q*T/ns,cap)
    for p in [2,3,5]+list(map(int,a[b>.75])):
        m=p if p<=5 else p*p
        while m<=cutoff:
            if p<=5:
                coeff=sum((w[m%len(w)]*w[ns%len(w)].conj()).real for w in ch.values())/len(ch)
                dst=aux
            else:
                coeff=(ns%Q==m%Q).astype(float)
                dst=total
            # Include only nearby log distances. No unbounded sum is used.
            v=ns/Q*np.log(m/ns)
            ix=(abs(v)<240)&(abs(coeff)>0)
            if np.any(ix):
                weight=coeff[ix]*np.sqrt(ns[ix]/m)*np.log(p)/np.log(ns[ix])
                for j,(s,h) in enumerate(styles):
                    if s!='hann':
                        dst[ix,j]+=weight*kernel(v[ix],WEIGHTS[s],edge[ix],h)
            m*=p
    return total,aux
