"""Rebuild the frozen comparison, with independent checks of late labels."""
from collections import Counter
from hashlib import sha256
from math import comb, cos, exp, fsum, log, sqrt
import sys

from plan import HERE, ROOT, S, R, N, HEIGHTS, jobs, pairs, sample, score, tones, rates

sys.path.insert(0,str(ROOT/'genuine'))
from extract import FORMS, check


def extract(steps, path):
    lookup = {h:(c,d) for h,c,d in steps}
    done = set()
    rows = {h:{} for h in lookup}
    for line in open(path):
        h,a,*rest = map(int,line.split())
        assert h in lookup and h not in done
        if not rest:
            done.add(h)
            assert a>=len(rows[h])
            continue
        c,d = lookup[h]
        b,*ps = rest
        assert len(ps)==10 and 0<a<=R and abs(b)<=R
        for (m,r),p in zip(FORMS,ps):
            if not p:
                continue
            v = (m*a-3*r*d)**2+3*(m*b+r*c)**2
            assert 1<p<v and v%p==0
            if p**40 <= v**19:
                break
        else:
            key = max(a,abs(b)),a,b
            assert key not in rows[h]
            rows[h][key] = [(i,p) for i,p in enumerate(ps) if p]
    assert done==set(lookup)
    for h,c,d in steps:
        print(h)
        for (_,a,b),slots in sorted(rows[h].items()):
            print(a,b,*(item for slot in slots for item in slot))


def read(steps):
    data = {}
    for line in (HERE/'late.txt').read_text().splitlines():
        a,*more = map(int,line.split())
        if not more:
            h=a
            assert h not in data
            data[h]=[]
            continue
        b,*more=more
        flags=dict(zip(more[::2],more[1::2],strict=True))
        assert len(flags)*2==len(more) and all(0<=i<10 for i in flags)
        data[h].append((a,b,[flags.get(i,0) for i in range(10)]))
    assert list(data)==[h for h,c,d in steps]
    for h,c,d in steps:
        true,false=[],[]
        last=None
        for a,b,ps in data[h]:
            key = max(a,abs(b)),a,b
            assert last is None or last<key
            last=key
            assert check(h,c,d,a,b,ps)
            ns = [(m*a-3*r*d)**2+3*(m*b+r*c)**2 for m,r in FORMS]
            (false if any(ps) else true).append((a,b,ns))
        yield h,true,false


def describe(steps):
    t,w=tones()
    freqs,weights=list(t),list(w)
    def independent(row):
        return -fsum(fsum(v*cos(g*log(n)) for v,g in zip(weights,freqs)) for n in row)/10
    print('h total true a_hit b_hit a_miss b_miss hit_score miss_score win')
    for h,pos,neg in read(steps):
        if pos and neg:
            (a,b,yes),(c,d,no)=pairs(h,pos,neg)
            u,v=score(yes,t,w),score(no,t,w)
            assert abs(u-independent(yes))<1e-11 and abs(v-independent(no))<1e-11
            result = int(u>v) if abs(u-v)>1e-10 else -1
            print(h,len(pos)+len(neg),len(pos),a,b,c,d,f'{u:.12f}',f'{v:.12f}',result)
        else:
            print(h,len(pos)+len(neg),len(pos))


def summary(steps):
    lines=(HERE/'pairs.txt').read_text().splitlines()[1:]
    flags=Counter()
    a1=a2=x1=x2=covered=0
    for (h,c,d),line in zip(steps,lines,strict=True):
        hh,n,x,*more=line.split()
        n,x=int(n),int(x)
        assert int(hh)==h and 0<=x<=n
        a1+=n
        a2+=n*(n-1)
        x1+=x
        x2+=x*(x-1)
        covered+=int(x>0)
        if 0<x<n:
            assert len(more)==7
            flags[int(more[-1])]+=1
        else:
            assert not more
    k=flags[1]
    n=k+flags[0]
    print('scales mixed wins losses ties',N,sum(flags.values()),k,flags[0],flags[-1])
    p=sum(comb(n,j) for j in range(k,n+1))/2**n
    t=1.959963984540054
    center=(k+t*t/2)/(n+t*t)
    half=t*sqrt(k*(1-k/n)+t*t/4)/(n+t*t)
    print('win_rate Wilson_low Wilson_high one_sided_p',
          *(f'{v:.9f}' for v in (k/n,center-half,center+half,p)))
    print('stage hits ordered_pairs')
    print('initial',a1,a2)
    print('prior_rates',f'{a1*exp(-.9457383):.5f}',f'{a2*exp(-2*.9482577):.5f}')
    lambdas=rates(steps,R,0,64)
    print('finite',f'{lambdas.sum():.5f}',f'{(lambdas**2).sum():.5f}')
    print('observed',x1,x2)
    print('covered',covered)


if __name__=='__main__':
    assert __debug__
    steps=sample()
    locked=(HERE/'locked.txt').read_text()
    assert sha256(jobs(steps).encode('ascii')).hexdigest() in locked
    assert sha256(HEIGHTS.read_bytes()).hexdigest() in locked
    if sys.argv[1]=='extract':
        extract(steps,sys.argv[2])
    elif sys.argv[1]=='pairs':
        describe(steps)
    elif sys.argv[1]=='summary':
        summary(steps)
    else:
        raise SystemExit('choose extract, pairs or summary')
