"""Independent sieve for shortest-step chains. No dependence on trace or angle tables."""
from pathlib import Path
from math import isqrt,sqrt
from collections import Counter
import json
import argparse
import numpy as np

BASE=Path(__file__).resolve().parent
MAX=1_200_000_000


def split_primes(n):
    # Index k represents 6k+1. Mark the progression of multiples starting at l².
    ok=np.ones((n-1)//6+1,dtype=bool)
    ok[0]=False
    small=np.ones(isqrt(n)+1,dtype=bool)
    for l in range(2,len(small)):
        if not small[l]:
            continue
        small[l*l::l]=False
        if l>=5:
            ok[(l*l-1)//6::l]=False
    indices=np.flatnonzero(ok)
    indices*=6
    indices+=1
    return indices


def witness(p,q):
    """Recover the shortest step directly from the gap and check both representations."""
    g=(q-p)//6
    y=g-2
    t=isqrt(4*p-3*y*y)
    if g%2==0:
        a=t//2
        a=a if a%3==1 else -a
        b=y//2
        c,d=a,b+2
    else:
        t=t if t%3==1 else -t
        u=1 if (y-t)%4==0 else -1
        v=1 if y-u*t>0 else -1
        a,b=(3*u*y+t)//4,v*(y-u*t)//4
        c,d=a+3*u,b+v
    assert a*a+3*b*b==p and c*c+3*d*d==q
    assert a%3==c%3==1 and b>0 and d>0
    assert (a-c)**2+3*(b-d)**2==12
    assert (g%2==0 and a==c) or (g%2==1 and abs(a-c)==3)
    return a,b,c,d


def edges(primes):
    chunks=[]
    for i in range(0,len(primes)-1,500000):
        p=primes[i:i+500001]
        f=4*p[:-1]-3*(np.diff(p)//6-2)**2
        s=np.rint(np.sqrt(f.clip(min=0))).astype(np.int64)
        # A square is accepted only after exact integer comparison.
        chunks.append(s*s==f)
    return np.concatenate(chunks)


def report(p):
    first=edges(p)
    n=len(p)-2
    h=first[:-1]
    assert len(h)==n
    total=Counter()
    correct=Counter()
    match=Counter()
    same=Counter()
    best=0
    for i in range(0,n,500000):
        a=p[i:i+500002]
        gaps=np.diff(a)
        best=max(best,int(gaps.max()))
        t=first[i:i+len(gaps)]
        success=gaps[1:]==gaps[:-1]+24
        use=t[:-1]
        assert np.all(success[use]==t[1:][use])
        key=35*(gaps[:-1]//6)+a[1:-1]%35
        for accum,mask in [(total,~use),(correct,success&~use),(match,use),(same,success&use)]:
            ct=np.bincount(key[mask])
            accum.update({int(j):int(ct[j]) for j in np.flatnonzero(ct)})
    assert p[1]>3*(best//6)**2+4
    assert sum(total.values())+sum(match.values())==n
    expected=var=0.
    supported=hits=0
    for k,count in match.items():
        if total[k]:
            rate=correct[k]/total[k]
            expected+=count*rate
            var+=count*rate*(1-rate)
            supported+=count
            hits+=same[k]
    idx=np.flatnonzero(first)
    groups=np.split(idx,np.flatnonzero(np.diff(idx)!=1)+1)
    examples=[]
    sizes=Counter()
    for run in groups:
        if not len(run):
            continue
        chain=p[run[0]:run[-1]+2].tolist()
        coords=[]
        for left,right in zip(chain,chain[1:]):
            a,b,c,d=witness(left,right)
            if coords:
                assert coords[-1]==[a,b]
            else:
                coords.append([a,b])
            coords.append([c,d])
        if len(chain)>=3:
            assert np.all(np.diff(chain,2)==24)
            assert np.all(np.diff(coords,2,axis=0)==0)
        assert len(chain)<=6
        sizes[len(chain)]+=1
        if len(chain)>=3:
            examples.append(dict(primes=chain,points=coords))
    cnt=sum(same.values())
    assert sum((length-2)*count for length,count in sizes.items())==cnt
    assert h.sum()==sum(match.values())
    return dict(first=int(p[0]),last=int(p[-1]),triples=n,max_gap=best,edges=int(first.sum()),
                attempts=int(h.sum()),hits=cnt,other_hits=sum(correct.values()),all_hits=sum(correct.values())+cnt,
                supported=supported,supported_hits=hits,expected=round(expected,6),
                bernoulli_scale=round(sqrt(var),6),by_length={str(k):v for k,v in sorted(sizes.items())},
                examples=examples)


def self_test():
    trial=lambda x: x>=2 and all(x%d for d in range(2,isqrt(x)+1))
    assert split_primes(50000).tolist()==[n for n in range(7,50001,6) if trial(n)]
    # Exhaustive test of square criterion on all pairs of small split primes.
    p=split_primes(2500)
    points={}
    for prime in p.tolist():
        for b in range(1,isqrt(prime//3)+1):
            a=isqrt(prime-3*b*b)
            if a*a+3*b*b==prime:
                points[prime]=(a if a%3==1 else -a,b)
    for i,left in enumerate(p.tolist()):
        for right in p[i+1:].tolist():
            a,b=points[left]
            c,d=points[right]
            f=4*left-3*((right-left)//6-2)**2
            near=(a-c)**2+3*(b-d)**2==12
            assert near==(f>=0 and isqrt(f)**2==f)
            if near:
                assert witness(left,right)==(a,b,c,d)
    # Six collinear primes, without requiring them to be successive.
    assert all(trial((-206-3*k)**2+3*(195-k)**2) for k in range(6))
    for k in (-1,6):
        assert ((-206-3*k)**2+3*(195-k)**2)%49==0
    primes=split_primes(3_417_080)
    assert primes[-4:].tolist()==[3416953,3416971,3417013,3417079]
    assert np.all(edges(primes[-4:]))
    print('Independent sieve, small-pair criterion, six points and four-prime example verified.')


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--quick',action='store_true')
    parser.add_argument('--write',action='store_true')
    args=parser.parse_args()
    if not __debug__:
        raise RuntimeError("Run without -O")
    self_test()
    if args.quick:
        return
    p=split_primes(MAX)
    result=[]
    starts=[]
    for lo,hi in [(12000000,240000000),(240000000,MAX)]:
        piece=p[p.searchsorted(lo):p.searchsorted(hi)]
        row=report(piece)
        print(lo,hi,{k:v for k,v in row.items() if k!='examples'},flush=True)
        result.append(row)
        if hi==MAX:
            starts=piece[:-2][edges(piece)[:-1]].tolist()
            assert len(starts)==row["attempts"]
    path=BASE/'runs.json'
    feed=BASE/'starts.json'
    if args.write:
        feed.write_text(json.dumps(starts)+'\n')
        path.write_text(json.dumps(result,indent=1)+'\n')
    else:
        assert json.loads(path.read_text())==result
        assert json.loads(feed.read_text())==starts
        print('Both consecutive run tables agree.')


if __name__=='__main__':
    main()
