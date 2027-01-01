"""References enter only here. Check both the raw samples and the extracted near-nulls."""
from readout import *
from scipy.special import bernoulli,factorial,loggamma

def zeta(v,N=512,order=14):
    x=np.log(np.arange(1,N))
    coeff=bernoulli(order*2)[2::2]/factorial(np.arange(2,order*2+1,2))
    tail=N/(v-1)+.5
    f=v/N
    for j,b in enumerate(coeff):
        tail+=b*f
        f*=((v+2*j+1)/N)*((v+2*j+2)/N)
    u=tail*np.exp(-v*np.log(N))
    for j in range(0,len(v),512):
        u[j:j+512]+=np.exp(-v[j:j+512,None]*x).sum(axis=1)
    return u

def analytic(t,a):
    s=.5+a+.5j*t
    return np.exp(.5*np.log(np.pi)+loggamma(s-.5)-loggamma(s))*zeta(2*s-1)/zeta(2*s)

def table(f):
    return np.genfromtxt(HERE/(f+'.csv'),delimiter=',',names=True,encoding='utf8',dtype=None)

def run():
    ref=table('zeros')['gamma']
    out=[]
    cal=table('calibration')['shift'].mean()
    for tag in list(RUNS)+['extended_18','extended_28']+(['confirm_18'] if (HERE/'confirm_18.csv').exists() else []):
        ext=tag.startswith(('extended','confirm'))
        source=tag.split('_')[0] if ext else tag
        t,r=data(source)
        a=cal if ext else RUNS[tag].get('a',.25)
        g=ref[(ref>10)&(ref<t[-1]-2)]
        sel=(t>=10)&(t<=t[-1]-2)
        agreement=''
        if not tag.startswith('angle'):
            agreement=max(abs(r[sel]-analytic(t[sel],a)))
        if tag=='plain':
            n=0;u=np.array([]);res=None
        else:
            v=table(tag if ext else tag+'_minima')
            n=len(v);z=v[v['deep']==1];u=z['t'];res=z['amplitude']
        d=abs(u[:,None]-g)
        hit=d.min(axis=1)<1e-5
        assert len(set(d.argmin(axis=1)[hit]))==hit.sum()
        err=d.min(axis=1)[hit]
        row=dict(sweep=tag,shift=a,n_reference=len(g),n_minima=n,n_deep=len(u),matched=int(hit.sum()),
             missed=len(g)-int(hit.sum()),extra=len(u)-int(hit.sum()),max_deep_amplitude=max(res) if len(u) else '',
             max_matched_error=max(err) if len(err) else '',median_matched_error=np.median(err) if len(err) else '',
             max_wave_discrepancy=agreement)
        print(row,flush=True);out.append(row)
        if tag=='extended_28':
            assert len(v)==len(g)
            save('heights',[dict(rank=j+1,reference=h,location=f['t'],error=f['t']-h,amplitude=f['amplitude'],deep=f['deep']) for j,(f,h) in enumerate(zip(v,g))])
    save('scores',out)
if __name__=='__main__':run()
