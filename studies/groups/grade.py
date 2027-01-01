"""Independent labels are first introduced here, after the spectral decisions."""
from decode import SETTINGS,WEIGHTS,Q,FIRST,save,np,Path,argparse,hashlib

def sieve(N):
    p=np.ones(N+1,bool)
    p[:2]=False
    for j in range(2,int(np.sqrt(N))+1):
        if p[j]:
            p[j*j::j]=False
    return p


def read(path):
    return np.genfromtxt(path,names=True,delimiter=',')


def grade(folder):
    for check in ('predictions.sha256','bits.sha256'):
        for row in (folder/check).read_text().splitlines():
            digest,name=row.split()
            assert hashlib.sha256((folder/name).read_text().encode()).hexdigest()==digest
    p=sieve(61000)
    bases=read(folder/'bases.csv')
    print('Small base errors',sum(p[bases['n'].astype(int)]!=(bases['hann']>.75)))
    summary=[]
    blocks=[]
    for group,(N,_,_) in SETTINGS.items():
        data=read(folder/(group+'.csv'))
        bits=read(folder/('bits_'+group+'.csv'))
        n=bits['n'].astype(int)
        assert np.all(n==data['n'])
        expected=p[n]
        print(group,len(n),sum(expected),sum(p[FIRST:N+1]))
        coeff=WEIGHTS[group]
        r=len(coeff)-1
        target=sum(w*p[n+Q*j] for j,w in enumerate(coeff[:0:-1]+coeff,start=-r))
        internal=(n-Q*r>=FIRST)&(n+Q*r<=N)
        for col in ('estimate','grid_b','raw','scrambled'):
            diff=abs(data[col]-target)
            print(col,'wrong total',sum(diff>=.5),'max abs',max(diff),'inner',sum(diff[internal]>=.5),'max abs',max(diff[internal]))
        print('grid discrepancy',max(abs(data['estimate']-data['grid_b'])))
        for col in ('path','grid_b','point','hann','scrambled','none','all'):
            label=np.full(len(n),col=='all') if col in ('none','all') else bits[col].astype(bool)
            fp=int(sum(label & ~expected))
            fn=int(sum(~label & expected))
            summary.append(dict(group=group,method=col,candidates=len(n),primes=int(sum(expected)),false_positives=fp,missed=fn,errors=fp+fn))
            print(col,fp,fn)
        for a in range(30000,N,1000):
            mask=(n>a)&(n<=a+1000)
            blocks.append(dict(group=group,low=a+1,high=a+1000,candidates=int(mask.sum()),
                primes=int(expected[mask].sum()),max_error=float(max(abs(data['estimate'][mask]-target[mask]))),
                **{key:int(sum(bits[key][mask]!=expected[mask])) for key in ('path','point','hann','scrambled')}))
    save(folder/'scores.csv',summary)
    save(folder/'blocks.csv',blocks)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('out',type=Path)
    grade(p.parse_args().out)
