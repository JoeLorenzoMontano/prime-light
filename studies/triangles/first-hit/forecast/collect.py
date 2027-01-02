"""Build first-failure counts with exact integer exponent comparisons."""
from pathlib import Path
import sys
from plan import sample,R

FORMS = [(1,-1),(1,1)]+[(m,r) for m in (5,25) for r in (-3,-1,1,3)]


def values(h,c,d,a,b):
    assert 0<a<=R and abs(b)<=R and a%7==b%7==0
    ns = [(m*a-3*r*d)**2+3*(m*b+r*c)**2 for m,r in FORMS]
    assert min(ns)>7 and len(set([h]+ns))==11 and max(ns)<2**64
    return ns


def stage(v,p):
    if not p:
        return 9
    assert p>997 and v%p==0 and p*p<=v<p**3
    left = p**48
    lo,hi = 0,8
    while hi-lo>1:
        mid = (hi+lo)//2
        if left <= v**(16+mid):
            hi = mid
        else:
            lo = mid
    return hi


def build(path,out):
    steps = sample()
    state = {h:(c,d,set(),[],[0]*10) for h,c,d in steps}
    flags = [[0]*10 for _ in range(9)]
    done = set()
    small = 0
    with open(path) as trace:
        for line in trace:
            h,a,*rest = map(int,line.split())
            c,d,seen,hits,bins = state[h]
            assert h not in done
            if not rest:
                assert a>=len(seen)
                done.add(h)
                continue
            b,*ps = rest
            assert len(ps)==10 and (a,b) not in seen
            seen.add((a,b))
            ns = values(h,c,d,a,b)
            small += min(ns)<997**3
            when = [stage(v,p) for v,p in zip(ns,ps,strict=True)]
            k = min(when)
            bins[k] += 1
            if k==9:
                hits.append((a,b))
            else:
                for j,t in enumerate(when):
                    flags[k][j] += t==k
    assert done==state.keys()
    with open(out/'stages.txt','w') as f, open(out/'witnesses.txt','w') as g:
        for h,c,d in steps:
            _,_,seen,hits,bins = state[h]
            assert len(seen)==sum(bins) and len(hits)==bins[-1]
            print(h,*(sum(bins[i:]) for i in range(1,10)),file=f)
            print(c,d,*(v for pair in sorted(hits) for v in pair),file=g)
    with open(out/'flags.txt','w') as f:
        for i in range(1,9):
            print(i,*flags[i],file=f)
    (out/'small.txt').write_text(f'rows_with_reading_below_997_cubed {small}\n')


if __name__=='__main__':
    assert __debug__
    build(sys.argv[1], Path(sys.argv[2]))
