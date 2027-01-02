"""Check joint first-radius reconstruction on equal-area shells after opening the data."""
from collections import defaultdict
from itertools import combinations
from subprocess import check_output
from sys import argv,executable
from positions import bounds, pairs, readings, sample


def candidates(design,trace):
    steps={h:(c,d) for h,c,d in design}
    rows={h:[] for h in steps}
    with open(trace) as f:
        for line in f:
            h,a,*rest=map(int,line.split())
            if not rest:
                continue
            b,*ps=rest
            ns=readings(a,b,*steps[h])
            factors=[(p,n) for p,n in zip(ps,ns) if p]
            if any(p**100<=n**47 for p,n in factors):
                continue
            stop=1
            if all(p**40>n**19 for p,n in factors):
                stop=2
                if all(p**100>n**49 for p,n in factors):
                    stop=3
            rows[h].append((max(a,abs(b)),stop,[i for i,p in enumerate(ps) if p]))
    return rows


def infer(n,s,c):
    if n<=3:
        # Complement columns of weight >n/2. Remaining nonempty columns
        # have weight 1. Intersection size identifies equal columns.
        reps=[]
        for i,x in enumerate(s):
            if x in (0,n):
                continue
            for j in reps:
                both=c[j,i]
                if 2*x>n:
                    both=s[j]-both
                if 2*s[j]>n:
                    both=min(x,n-x)-both
                assert both in (0,1)
                if both:
                    break
            else:
                reps.append(i)
        # Count rows using the equivalence classes of the reduced columns.
        if n in s:
            return 0,0
        full=set(range(n))
        bad=set()
        for i,x in enumerate(s):
            if not x:
                continue
            for u,j in enumerate(reps):
                both=x if i==j else c[min(i,j),max(i,j)]
                if 2*x>n:
                    both=s[j]-both
                if 2*s[j]>n:
                    both=min(x,n-x)-both
                if both:
                    bad.update(full-{u} if 2*x>n else {u})
                    break
            else:
                raise AssertionError
        return n-len(bad),n-len(bad)
    _,lo,hi,_,_=bounds(n,s,c)
    return lo,hi


def study(j,r,rows):
    for k,e in enumerate((.47,.475,.49)):
        data={h:[(z,bad) for z,stop,bad in pts if stop>k] for h,pts in rows.items()}
        for m in (1,2,4,8,16,32,64):
            ambiguous=0
            missed=0
            for pts in data.values():
                shell=defaultdict(list)
                for z,bad in pts:
                    shell[(z*z*m-1)//(r*r)].append(bad)
                ok=True
                for block in shell.values():
                    v=defaultdict(int)
                    for bad in block:
                        for i in bad:
                            v[i]+=1
                        for eij in combinations(bad,2):
                            v[eij]+=1
                    lo,hi=infer(len(block),[v[i] for i in range(10)],{key:v[key] for key in pairs})
                    true=block.count([])
                    assert lo<=true<=hi
                    ok &= lo==hi
                    missed+=true-lo
                ambiguous+=not ok
            print(j,e,m,ambiguous,missed)


if __name__=='__main__':
    rows=check_output([executable,'-B','../isolation/plan.py','jobs'],text=True)
    archived=[tuple(map(int,line.split()[1:4])) for line in rows.splitlines()]
    print('band beta shells scales_with_unresolved_bin genuine_starts_not_certified')
    study(18,215519,candidates(sample(),argv[1]))
    study(19,252000,candidates(archived,argv[2]))
