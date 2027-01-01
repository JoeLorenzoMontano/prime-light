"""Hann readout, short-period sign inference and comparisons against reference labels."""
from predict import data, np, HOME, write
from geometry import LIMIT
CHANNELS=['shared','square_only','triangle_only','remaining']
CAP=5000
def echo(t,n,T=LIMIT):
    w=1-np.cos(2*np.pi*t/T)
    return np.concatenate([-2*np.pi/T*np.sqrt(m)/np.log(m)*(np.cos(np.outer(np.log(m),t))@w)
                           for m in np.array_split(n, max(1,len(n)//250))])
def infer(n,measured):
    # Use only high shared signals in the first 30 positions. No prime labels.
    use=(n<=31)&(measured[0]>.75)
    for channel,vec in zip(CHANNELS[1:],measured[1:]):
        y=np.rint(vec[use]).astype(int)
        for d in range(1,13):
            rule={}
            for x,z in zip(n[use]%d,y):
                if rule.setdefault(int(x),int(z))!=z:break
            else:
                yield channel,d,rule
                break
        else:raise ValueError('No short period')
def score(n,grid='A'):
    m=np.array([echo(data(k,grid),n) for k in CHANNELS])
    rules=list(infer(n,m))
    patterns=np.array([[rule.get(int(x),0) for x in n%d] for _,d,rule in rules])
    def combine(p):
        return (m[0]+np.sum(m[1:]*p,axis=0))/(1+np.sum(p**2,axis=0))
    return rules,dict(zip(CHANNELS,m))|dict(signed=combine(patterns),swapped=combine(np.roll(patterns,1,axis=0)),unsigned=m.mean(0))
def labels(n):
    z=np.zeros(n[-1]+1); flags=np.ones(len(z),bool)
    for p in range(2,len(z)):
        if flags[p]:
            flags[2*p::p]=False
            q,k=p,1
            while q<len(z):
                z[q]=1/k
                q,k=q*p,k+1
    return z[n]
if __name__=='__main__':
    n=np.arange(2,CAP+1)
    rules,s=score(n)
    print(rules)
    y=labels(n)
    for k,x in s.items():
        fail=(x>.75)!=(y==1)
        print(k, np.max(abs((x-y)[:99])),n[fail][:6], [fail[n<=j].sum() for j in [500,1000,2000,5000]])
