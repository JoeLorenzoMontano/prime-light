"""Generate fresh spectral scores, or decode and grade saved binary decisions."""
from pathlib import Path
import sys,argparse
from concurrent.futures import ProcessPoolExecutor
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT.parent/'groups'))
from spectral import np, WEIGHTS, Q, signal, corrections, save
from decode import reconstruct

WEIGHTS['wide']=[114,106,85,58,33,15,5,1]
STYLES=[('point',.15),('forty',.15),('wide',.15)]
T=1420
CAP=1.4

def slots():
    n=np.arange(60001,78001)
    return n[np.gcd(n,Q)==1]


def sample(args):
    tag,n=args
    vals,count=signal(n,T,STYLES,tag,cap=CAP)
    assert count==24843
    power,aux=corrections(n,T,STYLES,tag,cap=CAP)
    return vals-power-aux


def generate(folder,workers):
    folder.mkdir(exist_ok=True,parents=True)
    n=slots()
    with ProcessPoolExecutor(max_workers=workers) as pool:
        for tag in 'AB':
            raw=np.concatenate(list(pool.map(sample,[(tag,k) for k in np.array_split(n,workers)])))
            np.savetxt(folder/f'{tag}.csv',np.c_[n,raw],fmt=['%d']+['%.11f']*3,delimiter=',',
                       header='n,point,forty,wide',comments='')
            print('Measured grid',tag,len(n),flush=True)


def records(folder,tag):
    m=np.genfromtxt(folder/f'{tag}.csv',delimiter=',',names=True)
    n=slots()
    assert np.array_equal(m['n'],n)
    yield 'point',m['point'],[1]
    for kind,_ in STYLES[1:]:
        h=WEIGHTS[kind]
        yield kind,m[kind],h
        # Each 60-step stride has 16 eligible slots. Trim both ends in reconstruct.
        w=h[:0:-1]+h
        y=np.empty(len(n))
        for a in np.unique(n%Q):
            k=np.flatnonzero(n%Q==a)
            y[k]=np.convolve(m['point'][k],w,'same')
        yield kind+'_shift',y,h


def decode(folder):
    n=slots()
    for tag in 'AB':
        columns=[n]
        names=['n']
        for label,y,h in records(folder,tag):
            if len(h)==1:
                bits=(y>.5).astype(int)
            else:
                bits,_=reconstruct(n,y,h)
            columns.append(bits)
            names.append(label)
        np.savetxt(folder/f'decisions_{tag}.csv',np.array(columns).T,fmt='%d',delimiter=',',
                   header=','.join(names),comments='')
        print('Decoded grid',tag,flush=True)


def grade(folder):
    from grade import sieve
    n=slots()
    truth=sieve(max(n))[n]
    results=[]
    blocks=[]
    for tag in 'AB':
        pred=np.genfromtxt(folder/f'decisions_{tag}.csv',delimiter=',',names=True,dtype=int)
        assert np.array_equal(pred['n'],n)
        for label,y,h in records(folder,tag):
            r=len(h)-1
            inside=(n-Q*r>=60001)&(n+Q*r<=78000)
            w=h[:0:-1]+h
            target=np.zeros(len(n))
            unique=0
            for a in np.unique(n%Q):
                k=np.flatnonzero(n%Q==a)
                assert np.all(np.diff(n[k])==Q)
                target[k]=np.convolve(truth[k],w,'same')
            if r:
                _,stats=reconstruct(n,y,h)
                unique=sum(s['solutions']==1 for s in stats)
                if label=="wide":
                    assert all(s["solutions"]==0 for s in stats)
            err=np.abs(y-target)
            wrong=(err>=.5)&inside
            miss=pred[label]!=truth
            row=dict(grid=tag,method=label,slots=len(n),primes=int(sum(truth)),totals=int(sum(inside)),
                bad_totals=int(sum(wrong)),first_bad=min(n[wrong],default=''),max_error=round(max(err[inside]),8),
                unique=unique if r else '',false_positive=int(sum(miss&~truth)),
                false_negative=int(sum(miss&truth)),errors=int(sum(miss)),first_error=min(n[miss],default=''))
            results.append(row)
            print(row,flush=True)
            for first in range(60001,78001,3000):
                ix=(n>=first)&(n<first+3000)
                blocks.append(dict(grid=tag,method=label,first=first,last=first+2999,slots=sum(ix),primes=sum(ix&truth),
                                   totals=sum(ix&inside),bad_totals=sum(wrong&ix),max_error=round(max(err[ix&inside]),8),
                                   errors=sum(miss&ix)))
    save(folder/'results.csv',results)
    save(folder/'blocks.csv',blocks)


def pack(folder):
    """Archive the pre-grading candidate bits and quantized direct 15-slot totals."""
    from robustness import S
    rows=[]
    n=slots()
    for tag in 'AB':
        pred=np.genfromtxt(folder/f'decisions_{tag}.csv',delimiter=',',names=True,dtype=int)
        assert np.array_equal(n,pred['n'])
        y,h=next((y,h) for key,y,h in records(folder,tag) if key=='wide')
        for a in np.unique(n%Q):
            ix=np.flatnonzero(n%Q==a)
            q=np.rint(S*y[ix[7:-7]]).astype(np.int64)
            assert max(abs(y[ix[7:-7]]-q/S))<5.1e-9
            rows.append(dict(grid=tag,residue=a,bits=''.join(map(str,pred['wide'][ix])),
                             scaled_totals=' '.join(map(str,q))))
    save(folder/'records.csv',rows)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('folder',type=Path)
    p.add_argument('--workers',type=int,default=2)
    args=p.parse_args()
    generate(args.folder,args.workers)
    decode(args.folder)
    pack(args.folder)
    grade(args.folder)
