"""Independent score and rigorous upper-tail enclosure with integer arithmetic.

Run from first-hit, with Python 3.10+ and SymPy and assertions enabled:
    python3 -B audit.py jobs18 trace18 jobs19 trace19
The cube-root trace contains 13-integer point rows and a 2-integer terminator
per scale. Every recorded genuine candidate is checked with SymPy. A proper
divisor suffices to disprove a genuine hit. Full screening of composites and
completeness are checked separately by the original verification process.
"""
import sys
from decimal import Decimal, getcontext
from fractions import Fraction
from hashlib import sha256
from itertools import product
from math import comb, prod
from pathlib import Path
from sympy import isprime

getcontext().prec=65
bands={
    18:(1024,215519,'264aa55b14eeb70ba624666e56220353974d36226ee0f6fb4b3d9af683d3680c'),
    19:(2048,252000,'ccaf5ca3bbb6226caaae1584e75d76ad03cce08580273b0b2967c8f4af429887'),
}
forms=[(1,-1),(1,1)]+list(product((5,25),(-3,-1,1,3)))
B=10**45

def inputs(idx,jobs,old):
    count,R,digest=bands[idx]
    raw=Path(jobs).read_bytes()
    assert sha256(raw).hexdigest()==digest
    points={}
    for row in raw.splitlines():
        band,h,c,d,pad1,pad2,r=map(int,row.split())
        assert (band,r,pad1,pad2)==(idx,R,0,0)
        assert h not in old and h not in points
        assert c>0 and d>0 and h==c*c+3*d*d and isprime(h)
        assert h%6==1 and 4**idx<h<=4**(idx+1)
        points[h]=(c,d)
    assert len(points)==count
    old.update(points)
    return points

def evaluate(idx,jobs,trace,old):
    points=inputs(idx,jobs,old)
    R=bands[idx][1]
    alive={h:{} for h in points}
    results={}
    composite_rows=0
    tied_lists=0
    with open(trace) as src:
        for line in src:
            h,a,*extra=map(int,line.split())
            record=alive[h]
            if not extra:
                del alive[h]
                A=len(record)
                assert A<=a
                good=[key for key,ok in record.items() if ok]
                x=len(good)
                rank=0
                if x:
                    # Direct counting, with no sort of the list.
                    top=min(good)
                    rank=1+sum(key<top for key in record)
                    tied_lists+=sum(key[0]==top[0] for key in record)>1
                j=17*A//50
                indicator=int(0<rank<=j)
                ways=comb(A,x)
                bad=comb(A-j,x)
                p=1-Fraction(bad,ways)
                assert p==1-prod((Fraction(A-j-i,A-i) for i in range(x)),start=Fraction(1))
                assert not (indicator and not p)
                results[h]=(A,x,rank,j,indicator,p)
                continue
            b,*factors=extra
            key=(max(a,abs(b)),a,b)
            assert 0<a<=R and abs(b)<=R and key not in record and a%7==b%7==0
            c,d=points[h]
            ns=[(m*a-3*r*d)**2+3*(m*b+r*c)**2 for m,r in forms]
            assert len(factors)==len(set(ns))==10 and h not in ns and min(ns)>7
            if any(factors):
                for n,p in zip(ns,factors):
                    if p:
                        assert p>997 and p*p<=n<p**3 and n%p==0
                composite_rows+=1
                record[key]=False
            else:
                assert all(isprime(n) for n in ns)
                record[key]=True
    assert not alive and set(results)==set(points)
    assert composite_rows==sum(a-x for a,x,*_ in results.values())
    print(idx,'verified digest and input, all genuine starts, all rejected starts have a proper divisor')
    print(idx,'lists with another survivor at the first hit radius',tied_lists)
    return [results[h] for h in points]

def bracket(probabilities,k):
    # Approximate one integer grid point downward at each recurrence.
    # T(i,k) = p_i*T(i-1,k-1) + (1-p_i)*T(i-1,k) is a convex combination.
    # Thus after n steps the global error is at most n/B, including ties.
    assert k>=0
    row=[B]+[0]*k
    for i,p in enumerate(probabilities,1):
        a,b=p.numerator,p.denominator
        if a==0:
            continue
        for j in range(min(i,k),0,-1):
            row[j]=(a*row[j-1]+(b-a)*row[j])//b
    return row[k],min(B,row[k]+len(probabilities))

def dec(f):
    return Decimal(f.numerator)/Decimal(f.denominator)

def summarize(tag,data,compute=True):
    n=len(data)
    starts=sum(a for a,*r in data)
    hits=sum(x for a,x,*r in data)
    full=sum(x>0 for a,x,*r in data)
    trials=sum(j for a,x,rank,j,i,p in data)
    T=sum(i for a,x,rank,j,i,p in data)
    ps=[p for a,x,rank,j,i,p in data]
    E=sum(ps,Fraction(0))
    var=sum((p*(1-p) for p in ps),Fraction(0))
    print(f'{tag} n={n} A={starts} tested={trials} hits={hits} full={full} T={T} E={dec(E):.12f} excess={dec(T-E)/n:.12f} sd={dec(var).sqrt():.12f}')
    if compute:
        lo,hi=bracket(ps,T)
        # Opposite event as number of failures > n-T. This checks both tails.
        l2,h2=bracket([1-p for p in reversed(ps)],n-T+1)
        assert lo<=B-l2 and hi>=B-h2
        lo,hi=max(lo,B-h2),min(hi,B-l2)
        assert lo<=hi
        print(tag,'inclusive tail enclosure',dec(Fraction(lo,B)),dec(Fraction(hi,B)))
    return T

def self_check():
    ps=[Fraction(0),Fraction(2,7),Fraction(7,11),Fraction(1),Fraction(3,5)]
    for k in range(len(ps)+2):
        exact=sum(prod(p if b else 1-p for p,b in zip(ps,bits))
                  for bits in product((0,1),repeat=len(ps)) if sum(bits)>=k)
        lo,hi=bracket(ps,k)
        assert Fraction(lo,B)<=exact<=Fraction(hi,B)

if __name__=='__main__':
    assert __debug__ and len(sys.argv)==5
    self_check()
    used=set()
    for filename,skip,column in [('rank/ranks.txt',1,1),('rank/follow.txt',1,0),('validation/bands.txt',0,1)]:
        used.update(int(s.split()[column]) for s in Path(filename).read_text().splitlines()[skip:])
    assert len(used)==6400
    pieces=[]
    for j,job,trace in [(18,*sys.argv[1:3]),(19,*sys.argv[3:5])]:
        pieces.append(evaluate(j,job,trace,used))
    pooled=pieces[0]+pieces[1]
    assert len(used)==9472
    summarize('pooled',pooled)
    for tag,piece in zip(('18','19'),pieces):
        summarize(tag,piece,False)
    for x in sorted(set(line[1] for line in pooled)):
        summarize(f'x={x}',[line for line in pooled if line[1]==x],False)
