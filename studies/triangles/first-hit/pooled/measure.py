"""Exact replay of the fixed-screen signed test. See PLAN.md for the choices."""
from collections import Counter
from fractions import Fraction as Q
from math import ceil, comb, log, sqrt
from sys import argv
from plan import N, R, sample


def extract(trace):
    # Independent of the 48th-power stage calculation. For each surviving
    # semiprime, compare the least factor to v^(47/96) without rounding.
    steps = {h:(c,d) for h,c,d in sample()}
    retained = {h:[] for h in steps}
    finished = set()
    forms = [(1,-1),(1,1)] + [(m,r) for m in (5,25) for r in (-3,-1,1,3)]
    with open(trace) as stream:
        for line in stream:
            h,a,*rest = map(int,line.split())
            assert h not in finished
            c,d = steps[h]
            if not rest:
                finished.add(h)
                continue
            b,*ps = rest
            assert 0<a<=R and abs(b)<=R and len(ps)==10
            ok = True
            for (m,r),p in zip(forms,ps,strict=True):
                if p:
                    v = (m*a-3*r*d)**2 + 3*(m*b+r*c)**2
                    assert p>997 and v%p==0 and p*p<=v<p**3
                    if p**96<=v**47:
                        ok = False
                        break
            if ok:
                retained[h].append(sum(p>0 for p in ps))
    assert finished==steps.keys()
    for h,ds in retained.items():
        print(h,*sorted(ds))


def sums(ds):
    a,d,x = len(ds),sum(ds),ds.count(0)
    u = a-d
    f = sum((1-k)*(2-k)*(3-k)//6 for k in ds)
    g40 = 0
    for i,k in enumerate(ds):
        assert 0<=k<=10
        for l in ds[:i]:
            e = k+l
            g40 += 2*(1-e)*(2-e)*(20-e)
    diagonal = sum((1-k)**2 for k in ds)
    cross = sum((1-k)*(1-l) for i,k in enumerate(ds) for j,l in enumerate(ds) if i!=j)
    assert diagonal+cross==u*u
    assert diagonal-u==sum(2*comb(k,2) for k in ds)
    assert u<=x and f<=x and 40*x*(x-1)<=g40
    assert 7*u-u*u<=12*(x>0)
    assert 240*f-g40<=480*(x>0)
    return a,d,u,u*u,diagonal,cross,x,x*(x-1),int(x>0),f,g40,int(u>0)


def report():
    rows = []
    hist = Counter()
    with open('marks.txt') as marks, open('stages.txt') as stages:
        for line,stage,(h,c,d) in zip(marks,stages,sample(),strict=True):
            key,*ds = map(int,line.split())
            step,*sizes = map(int,stage.split())
            assert key==step==h and len(sizes)==9
            assert sorted(ds)==ds and sizes[-2]>=len(ds)>=sizes[-1]==ds.count(0)
            rows.append(sums(ds))
            hist.update(ds)
    assert N==len(rows)
    a,d,u,u2,diag,cross,x,x2,covered,f,g40,pos = map(sum,zip(*rows))
    floor = ceil(Q(7*u-u2,12))
    cubic = ceil(Q(240*f-g40,480))
    assert max(floor,cubic,pos)<=covered
    lower = floor/N-sqrt(log(100)/(2*N))
    print('scales radius',N,R)
    print('marks d=0..10',*(hist[i] for i in range(11)))
    print('survivors flags signed signed_square positive',a,d,u,u2,pos)
    print('diagonal cross',diag,cross)
    print('signed mean, variance',Q(u,N),Q(u2,N)-Q(u,N)**2)
    print('cross/N - (signed/N)^2',Q(cross,N)-Q(u,N)**2)
    print('primary numerator / 12, ceiling',7*u-u2,floor)
    print(f'one-sided finite 99% lower {lower:.9f} greater than half {lower>0.5}')
    print('secondary sum P, sum Q, ceiling',f,Q(g40,40),cubic)
    print('genuine rows pairs covered',x,x2,covered)
    print('signed deficit in rows, absolute second factorial discrepancy',
          x-u,sum(abs(r[7]-(r[3]-r[2])) for r in rows))


if __name__=='__main__':
    assert __debug__
    if len(argv)==2:
        extract(argv[1])
    else:
        assert len(argv)==1
        report()
