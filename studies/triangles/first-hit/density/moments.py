"""Recover counts from per-scale binomial sums. No hit file or scale list needed."""
from functools import lru_cache
from itertools import combinations
from math import comb,prod
from pathlib import Path

if not __debug__:
    raise RuntimeError("Leave assertions enabled.")
D=range(11)


def encode(hist,k):
    # A[j] = total j-subsets of semiprime positions, counted within each start.
    return tuple(sum(comb(d,j)*x for d,x in enumerate(hist)) for j in range(k+1))


@lru_cache(None)
def basis(k):
    lower,upper=[],[]
    for roots in combinations(range(1,11),k):
        samples=[prod(r-d for r in roots) for d in D]
        if max(samples[1:])>0 and min(samples[1:])<0:
            continue
        # Newton forward coefficients of the integer numerator.
        seq=samples
        weights=[]
        for _ in range(k+1):
            weights.append(seq[0])
            seq=[b-a for a,b in zip(seq,seq[1:])]
        assert all(sum(comb(d,j)*c for j,c in enumerate(weights))==samples[d] for d in D)
        item=tuple(weights),samples[0]
        if max(samples[1:])<=0:
            lower.append(item)
        if min(samples[1:])>=0:
            upper.append(item)
    return lower,upper


def recover(A):
    """This function receives only the k+1 numbers, never the histogram."""
    lower,upper=basis(len(A)-1)
    def value(w):
        return sum(x*y for x,y in zip(w,A,strict=True))
    # Exact integer ceiling on lower bounds and floor on upper bounds.
    lo=max([0]+[-((-value(w))//den) for w,den in lower])
    hi=min([A[0]]+[value(w)//den for w,den in upper])
    assert 0<=lo<=hi<=A[0]
    return lo,hi


def multiply(a,b):
    out=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            out[i+j]+=x*y
    return out


def sharpness():
    for k,tail,size in [(7,[1,2,1],56),(8,[1,1],126),(9,[1],512)]:
        p=multiply([(-1)**j*comb(k+1,j) for j in range(k+2)],tail)
        assert len(p)==11
        a,b=[tuple(max(0,s*x) for x in p) for s in (1,-1)]
        assert a[0]==1 and b[0]==0 and sum(a)==sum(b)==size
        assert encode(a,k)==encode(b,k) and encode(a,k+1)!=encode(b,k+1)
        assert recover(encode(a,k))[0]==0 and recover(encode(b,k))[1]>=1
        print("Indistinguishable at degree",k,"with mass",size,"difference",*p)


def main():
    sharpness()
    data=[list(map(int,line.split()))[2:] for line in
          Path(__file__).with_name("histogram.txt").read_text().splitlines()]
    assert len(data)==1152 and all(len(r)==22 for r in data)
    print("gate k covered_lower covered_upper starts_lower starts_upper counts_determined")
    for start,label in ((0,"1/3"),(11,"2/5")):
        table=[row[start:start+11] for row in data]
        print("Mass range",min(map(sum,table)),max(map(sum,table)))
        for k in range(1,11):
            intervals=[recover(encode(r,k)) for r in table]
            assert all(a<=r[0]<=b for r,(a,b) in zip(table,intervals))
            low,high=zip(*intervals)
            print(label,k,sum(v>0 for v in low),sum(v>0 for v in high),
                  sum(low),sum(high),sum(l==h for l,h in intervals))
            if (label,k) in (("2/5",7),("1/3",9)):
                assert low==high and sum(low)==2550 and sum(v>0 for v in low)==1030


if __name__=="__main__":
    main()
