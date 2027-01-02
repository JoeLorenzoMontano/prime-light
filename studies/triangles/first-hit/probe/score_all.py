"""Unmasked validation, using independent cross-term evaluations of the readings."""
from collections import Counter
from fractions import Fraction
from multiprocessing import Pool
from pathlib import Path
from sys import argv

from sympy import isprime

from mask import FORMS, bound
from design import R, sample

BETAS=(Fraction(47,100),Fraction(19,40),Fraction(49,100))


def check(job):
    (h,c,d),rows,audit,pts,verify=job
    assert isprime(h) and h==c*c+3*d*d
    stats=[Counter() for _ in BETAS]
    seen=set()
    correct=set()
    first=None
    nsemis=0
    order=lambda a,b:(max(a,abs(b)),a,b)
    for a,b,*ps in rows:
        assert 0<a<=R and abs(b)<=R and (a,b) not in seen and len(ps)==10
        seen.add((a,b))
        q,w=a*a+3*b*b,b*c-a*d
        ns=[m*m*q+3*r*r*h+6*m*r*w for m,r in FORMS]
        assert min(ns)>7 and max(ns)<2**64 and len(set(ns))==10 and h not in ns
        factors=[]
        for p,n in zip(ps,ns):
            if p:
                assert p>997 and p*p<=n<p**3 and n%p==0
                if verify:
                    assert isprime(p) and isprime(n//p)
                factors.append((p,n))
            elif verify:
                assert isprime(n)
        e=len(factors)
        nsemis+=e
        if e==0:
            correct.add((a,b))
        for j,beta in enumerate(BETAS):
            if any(p**beta.denominator<=n**beta.numerator for p,n in factors):
                break
            stats[j][e]+=1
        else:
            if first is None or order(a,b)<first[:3]:
                first=(*order(a,b),e,ps)
    assert correct==pts
    scale,x,y,i,flag=audit
    assert h==scale
    if first is None:
        assert (x,y,flag)==(0,0,-1)
    else:
        assert (x,y)==first[1:3] and flag==int(first[4][i]>0)
    rad=min((max(a,abs(b)) for a,b in correct),default=R+1)
    return (h,len(rows),nsemis,rad,first[0] if first else R+1,
            first[3] if first else -1,stats)


def main(trace,checkfile,verify):
    design=sample()
    records={h:[] for h,_,_ in design}
    sizes={}
    with open(trace) as f:
        for line in f:
            h,*vals=map(int,line.split())
            if len(vals)==1:
                assert h not in sizes
                sizes[h]=vals[0]
            else:
                records[h].append(vals)
    truth={}
    with open(checkfile) as f:
        for line in f:
            h,k,*s=map(int,line.split())
            assert h not in truth and sizes[h]==s[6] and len(s)==9+2*k
            truth[h]=set(zip(s[9::2],s[10::2]))
            assert len(truth[h])==k
    audit=[list(map(int,line.split())) for line in Path("masked.txt").read_text().splitlines()]
    assert len(sizes)==len(truth)==len(audit)==len(design)
    tasks=[(row,records[row[0]],a,truth[row[0]],verify) for row,a in zip(design,audit)]
    with Pool(6) as pool:
        out=pool.map(check,tasks,chunksize=4)
    print('All cube-root survivors rechecked with SymPy', verify)
    print('Through 997, cube-root starts, semiprime readings',
          sum(sizes.values()),sum(x[1] for x in out),sum(x[2] for x in out))
    print('Genuine starts, covered scales',sum(map(len,truth.values())),sum(bool(v) for v in truth.values()))
    print('beta retained semiprimes ordered_pairs linear quadratic')
    for j,beta in enumerate(BETAS):
        hist=sum((x[-1][j] for x in out),Counter())
        a=hist.total()
        d=sum(i*n for i,n in hist.items())
        p=sum(i*(i-1)*n for i,n in hist.items())
        lo=a-d
        quad=lo+Fraction(p,10)
        assert lo<=quad<=hist[0]==sum(map(len,truth.values()))
        print(float(beta),a,d,p,lo,f'{float(quad):.1f}')
    f=sum(x[5]>=0 for x in out)
    true=sum(x[5]==0 for x in out)
    flags=sum(a[-1]==1 for a in audit)
    u=bound(f,flags)
    print('First candidates, genuine, false, flagged',f,true,f-true,flags)
    print('99% lower bound and observed genuine',f-u,true)
    print('Distinct first-radius errors, including false coverage',
          sum(x[3]!=x[4] for x in out),sum(x[3]>R>=x[4] for x in out))
    print('Composite counts among the first candidates, from 0 to 10:',
          *[sum(x[5]==d for x in out) for d in range(11)])
    with open('histograms.txt','w') as g, open('witnesses.txt','w') as w:
        for h,n,m,r,r0,d,hs in out:
            print(h,n,m,r,r0,d,*[hist[i] for hist in hs for i in range(11)],file=g)
            print(h,len(truth[h]),*[z for pair in sorted(truth[h]) for z in pair],file=w)


if __name__=='__main__':
    main(argv[1],argv[2],'--quick' not in argv[3:])
