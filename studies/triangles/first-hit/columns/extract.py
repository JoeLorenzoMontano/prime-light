"""Extract column totals, square adjustments and witnessed starts per scale."""
from hashlib import sha256
from pathlib import Path
import sys
from sympy import isprime
from plan import HERE, R, jobs, sample

FORMS = [(1,-1),(1,1)] + [(m,r) for m in (5,25) for r in (-3,-1,1,3)]


def values(h,c,d,a,b):
    assert 0<a<=R and abs(b)<=R and a%7==b%7==0
    ns=[m*m*(a*a+3*b*b)+3*r*r*h+6*m*r*(b*c-a*d) for m,r in FORMS]
    assert min(ns)>7 and len(set([h]+ns))==11 and max(ns)<2**64
    return ns


def read(path, steps):
    state={h:(c,d,set(),[],[0]*10,[0]*10,[0]) for h,c,d in steps}
    done=set()
    for line in open(path):
        h,a,*tail=map(int,line.split())
        assert h not in done
        c,d,rows,hits,cols,squares,extras=state[h]
        if not tail:
            assert a>=len(rows)
            done.add(h)
            continue
        b,*ps=tail
        assert len(ps)==10 and (a,b) not in rows
        rows.add((a,b))
        ns=values(h,c,d,a,b)
        parity=True
        for i,(n,p) in enumerate(zip(ns,ps)):
            if p:
                assert p>997 and p*p<=n<p**3 and n%p==0
                if p*p==n and p%6==1:
                    assert isprime(p)
                    squares[i]+=1
                else:
                    parity=False
            else:
                cols[i]+=1
        if not any(ps):
            assert all(map(isprime,ns))
            hits.append((a,b))
        elif parity:
            extras[0]+=1
    assert done==set(state)
    return state


def check(h,c,d,line,witness):
    key,n,x,*cols=map(int,line.split())
    cc,dd,*starts=map(int,witness.split())
    assert (h,c,d)==(key,cc,dd) and len(starts)==2*x
    rows=set(zip(starts[::2],starts[1::2]))
    assert len(rows)==x and len(cols) in (10,21)
    assert all(x<=y<=n for y in cols[:10])
    assert sum(cols[:10])-9*n<=x
    for a,b in rows:
        assert all(map(isprime,values(h,c,d,a,b)))


if __name__=='__main__':
    assert __debug__
    steps=sample()
    assert sha256(jobs(steps).encode()).hexdigest() in (HERE/'locked.txt').read_text()
    if len(sys.argv)==1:
        with open(HERE/'counts.txt') as data, open(HERE/'witnesses.txt') as rows:
            for step,line,witness in zip(steps,data,rows,strict=True):
                check(*step,line,witness)
        print("All archived positive witnesses passed.")
    else:
        state=read(sys.argv[1],steps)
        out=Path(sys.argv[2])
        with open(out/'counts.txt','w') as data, open(out/'witnesses.txt','w') as rows:
            for h,c,d in steps:
                _,_,seen,hits,cols,squares,extras=state[h]
                print(h,len(seen),len(hits),*cols,*(extras+squares if any(squares) else []),file=data)
                print(c,d,*(v for pair in sorted(hits) for v in pair),file=rows)
