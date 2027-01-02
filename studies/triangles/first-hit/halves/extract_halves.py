"""Reconstruct sign-half counts, geometry groups and complete witnesses."""
from hashlib import sha256
from pathlib import Path
import sys
from sympy import isprime
from plan import HERE, R, jobs, sample

FORMS=[(1,-1),(1,1)]+[(m,r) for m in (5,25) for r in (-3,-1,1,3)]
NEG=[i for i,(_,r) in enumerate(FORMS) if r<0]
POS=[i for i,(_,r) in enumerate(FORMS) if r>0]


def values(h,c,d,a,b):
    assert 0<a<=R and abs(b)<=R and a%7==b%7==0
    ns=[(m*a-3*r*d)**2+3*(m*b+r*c)**2 for m,r in FORMS]
    assert min(ns)>7 and len(set([h]+ns))==11 and max(ns)<2**64
    return ns


def check_rows(steps):
    with open(HERE/'counts.txt') as f,open(HERE/'witnesses.txt') as g:
        for (h,c,d),line,wit in zip(steps,f,g,strict=True):
            key,A,B,C,X,*rest=map(int,line.split())
            cc,dd,*coords=map(int,wit.split())
            assert key==h and (cc,dd)==(c,d) and len(coords)==2*X
            starts=set(zip(coords[::2],coords[1::2]))
            assert len(starts)==X and len(rest)==26
            for a,b in starts:
                assert all(map(isprime,values(h,c,d,a,b)))
            for ids,v in [(NEG,B),(POS,C)]:
                assert v<=min(rest[i] for i in ids)<=A and sum(rest[i] for i in ids)<=4*A+v
            assert all(0<=x<=A for x in rest[:10])
            groups=[rest[i:i+4] for i in range(10,26,4)]
            assert list(map(sum,zip(*groups)))==[A,B,C,X]
            for n,l,r,x in groups:
                assert max(0,l+r-n)<=x<=min(l,r)<=n and max(l,r)<=n

def extract(path,out,steps):
    state={h:(c,d,set(),[],[0]*10,[[0]*4 for _ in range(4)]) for h,c,d in steps}
    done=set()
    with open(path) as f:
        for line in f:
            h,a,*rest=map(int,line.split())
            assert h not in done
            c,d,seen,hits,cols,groups=state[h]
            if not rest:
                assert a>=len(seen)
                done.add(h)
                continue
            b,*ps=rest
            assert len(ps)==10 and (a,b) not in seen
            seen.add((a,b))
            ns=values(h,c,d,a,b)
            for i,(n,p) in enumerate(zip(ns,ps)):
                if p:
                    assert p>997 and p*p<=n<p**3 and n%p==0
                else:
                    cols[i]+=1
            left=all(ps[i]==0 for i in NEG)
            right=all(ps[i]==0 for i in POS)
            row=groups[2*(b*c>=a*d)+(2*max(a,abs(b))<=R)]
            row[0]+=1
            row[1]+=left
            row[2]+=right
            row[3]+=left and right
            if left and right:
                assert all(map(isprime,ns))
                hits.append((a,b))
    assert done==set(state)
    with open(out/'counts.txt','w') as data,open(out/'witnesses.txt','w') as rows:
        for h,c,d in steps:
            _,_,seen,hits,cols,g=state[h]
            print(h,*map(sum,zip(*g)),*cols,*(v for block in g for v in block),file=data)
            print(c,d,*(v for pair in sorted(hits) for v in pair),file=rows)


if __name__=='__main__':
    assert __debug__
    steps=sample()
    assert sha256(jobs(steps).encode()).hexdigest() in (HERE/'locked.txt').read_text()
    if len(sys.argv)==1:
        check_rows(steps)
        print("All archived positive witnesses and table identities passed.")
    else:
        extract(sys.argv[1],Path(sys.argv[2]),steps)
