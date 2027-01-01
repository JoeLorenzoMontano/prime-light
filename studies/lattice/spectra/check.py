"""Read-only checks. Compare the archive to direct sums, independent labels and two grids."""
from predict import data, pair, np, HOME
from sweep import candidates, experiment, signs, NAMES, diagnostic, score, LIMITS, trial
from gaps import gap_rows
from mpmath import mp
import csv, hashlib, math, sys

def read(name):
    with (HOME/(name+'.csv')).open() as f:
        return list(csv.DictReader(f))
def isprime(m):
    return all(m%j for j in range(2,math.isqrt(m)+1))

def check():
    reference=np.loadtxt(HOME/'zeros.csv',delimiter=',',skiprows=1)[:,1]
    assert len(reference)==1000 and mp.nzeros(1420)==1000
    for k in [1,100,1000]:
        assert abs(float(mp.zetazero(k).imag)-reference[k-1])<1e-8
    for g in 'AB':
        s,t=data('square',g),data('triangle',g)
        i,j=pair(s,t)
        assert len(i)==1000 and max(abs(s[i]-reference))<1e-8 and max(abs(t[j]-reference))<1e-8
        assert np.array_equal(data('shared',g),s[i])
        for tag,expected in dict(rect=0,shear=0,sum=1000,unbalanced=16,difference=0,stretch=0,plus15=1000).items():
            assert len(pair(data(tag,g),reference)[0])==expected
        a,b=np.delete(s,i),np.delete(t,j)
        d=data('difference',g)
        u,v=pair(a,d)
        assert len(u)==len(a)==1312 and len(b)==1246
        r=np.delete(d,v)
        assert len(r)==1360
        for tag,h in [('square_only',a),('triangle_only',b),('remaining',r)]:
            assert np.array_equal(h,data(tag,g))
        p=np.sort(np.r_[b,r])
        assert np.array_equal(p,data('predicted',g))
        observed=data('challenge',g)
        assert len(p)==len(observed)==2606 and max(abs(p-observed))<2e-9
        assert len(pair(p,data('wrong_weight',g))[0])==80 and not len(pair(p,data('plus15',g))[0])
    for line in (HOME/'forecast.sha256').read_text().splitlines():
        code,file=line.split()
        assert hashlib.sha256((HOME/file).read_bytes()).hexdigest()==code
    for p in HOME.glob('*_A.csv'):
        if p.read_text().startswith('height'):
            a,b=[data(p.stem[:-2],g) for g in 'AB']
            assert min(np.diff(a))>0 and len(a)==len(b) and max(abs(a-b))<1e-8
    assert mp.nzeros(11127.60)==11476 and sum(len(data(k)) for k in NAMES)==11476
    long=np.loadtxt(HOME/'wide.csv',skiprows=1)
    assert len(long)==11476 and max(abs(long[:10000]-np.loadtxt(HOME.parent/'windows'/'fourier.txt')))<1e-6
    assert abs(float(mp.zetazero(11476).imag)-long[-1])<1e-8
    n=np.arange(2,1001)
    rules,scores=score(n)
    assert [d for k,d,r in rules]==[4,3,5]
    known=np.array([isprime(int(m)) for m in n])
    use=known&(n>31)
    assert sum(use)==157
    for k,d,r in rules:
        assert np.array_equal(np.sign(scores[k][use]),[r[int(m%d)] for m in n[use]])
    for k,x in scores.items():
        assert max(abs(x-[float(r[k]) for r in read('readout')]))<1e-8
    n=candidates()
    assert len(n)==3332
    S=signs(n[:8])
    assert np.array_equal(S.T@S,8*np.eye(8))
    table=read('comparison')
    y=np.array([float(row['target']) for row in table])
    assert np.array_equal(n,[int(r['n']) for r in table])
    assert np.array_equal(y==1,[isprime(int(m)) for m in n])
    values=experiment(n,'B')
    for k,x in values.items():
        assert max(abs(x-[float(r[k]) for r in table]))<2e-6
        d=diagnostic(n,y,x)
        if k=='coded':assert list(d.values())==[4153,40,356,0]
        if k=='wide':assert list(d.values())==[2969,93,296,0]
    sweeps=read('sweep')
    assert len(sweeps)==184
    for w in ['Hann','Bartlett']:
        for h in LIMITS:
            z={r['method']:int(r['first']) for r in sweeps if r['window']==w and int(r['limit'])==h}
            assert z['coded']>z['wide']
    for a,b in zip(gap_rows(),read('gaps'),strict=True):
        assert a['has_neighbor'] and all(str(a[k])==b[k] for k in ['window','limit','method','actual','first_1','first_10'])
    if '--full' in sys.argv:
        robust=read('robustness')
        for w,h,c,T,s in trial(n,'B'):
            for k,x in s.items():
                row=next(r for r in sweeps if r['window']==w and int(r['limit'])==h and r['method']==k)
                assert int(row['total_tones'])==c
                assert all(int(row[a])==v for a,v in diagnostic(n,y,x).items())
            for row in robust:
                if row['window']!=w or int(row['limit'])!=h:continue
                for k in ('wide','coded'):
                    bad=n[(s[k]>float(row['cut']))!=(y==1)]
                    assert int(row['first_'+k])==(bad[0] if len(bad) else 10001)
    print('Verified shared heights, 2,606 predictions, phase signs, 3,332 candidate scores and collision diagnostics.')
if __name__=='__main__':check()
