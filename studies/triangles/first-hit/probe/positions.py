"""Retain counts by reading position. Reconstruct without giving the solver a hit label."""
from collections import defaultdict
from itertools import combinations
from pathlib import Path
from sys import argv
from mask import sample, readings
from integers import feasible

pairs=list(combinations(range(10),2))
triangles=list(combinations(range(10),3))


def collect(trace,design,path):
    steps={h:(c,d) for h,c,d in design}
    data={h:defaultdict(int) for h in steps}
    with open(trace) as f:
        for line in f:
            h,a,*more=map(int,line.split())
            if not more:
                continue
            b,*ps=more
            ns=readings(a,b,*steps[h])
            if all(not p or p**100>n**49 for p,n in zip(ps,ns)):
                bad=[i for i,p in enumerate(ps) if p]
                v=data[h]
                v[None]+=1
                for i in bad:
                    v[i]+=1
                for e in combinations(bad,2):
                    v[e]+=1
    with open(path,'w') as f:
        for h,v in data.items():
            print(h,v[None],*[v[i] for i in range(10)],*[v[e] for e in pairs],file=f)


def bounds(a,s,c):
    # No access to individual starts, true counts, or prime scales.
    d,p=sum(s),sum(c.values())
    allowed=feasible(a,d,p)
    base=a-d+p
    cap=sum(min(c[i,j],c[i,k],c[j,k]) for i,j,k in triangles)
    mandatory=max([0]+[sum(c[e] for e in pairs if i in e)-s[i] for i in range(10)])
    allowed2={v for v in allowed if base-cap<=v<=base-mandatory}
    assert allowed2
    return len(allowed),min(allowed2),max(allowed2),cap,mandatory


def report(path,truth):
    rows={}
    for line in Path(path).read_text().splitlines():
        h,a,*v=map(int,line.split())
        assert h not in rows and len(v)==55
        rows[h]=bounds(a,v[:10],dict(zip(pairs,v[10:])))
    assert rows.keys()==truth.keys()
    assert all(lo<=truth[h]<=hi for h,(_,lo,hi,_,_) in rows.items())
    print(path,'scales, exact by totals, exact by positions, exact coverage statuses')
    print(len(rows),sum(t[0]==1 for t in rows.values()),sum(t[1]==t[2] for t in rows.values()),
          sum((t[1]>0)==(t[2]>0) for t in rows.values()))
    print('starts interval',sum(t[1] for t in rows.values()),sum(t[2] for t in rows.values()))
    print('covered interval',sum(t[1]>0 for t in rows.values()),sum(t[2]>0 for t in rows.values()))
    print('cases ambiguous by totals: h lower upper triangle_cap mandatory')
    for h,(n,lo,hi,u,l) in rows.items():
        if n>1:
            print(h,lo,hi,u,l)


def counts(path):
    return {int(v[0]):int(v[1]) for v in map(str.split,Path(path).read_text().splitlines())}


if __name__=='__main__':
    old=Path('../isolation')
    if len(argv)>1:
        from subprocess import check_output
        from sys import executable
        jobs=check_output([executable,"-B",str(old/"plan.py"),"jobs"],text=True)
        archived=[tuple(map(int,line.split()[1:4])) for line in jobs.splitlines()]
        collect(argv[1],sample(),'positions18.txt')
        collect(argv[2],archived,'positions19.txt')
    report('positions18.txt',counts('witnesses.txt'))
    report('positions19.txt',counts(old/'starts.txt'))
