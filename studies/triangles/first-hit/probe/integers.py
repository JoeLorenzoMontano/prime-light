"""Recover sharp finite intervals from (A,D,P), with no witness input to the DP."""
from functools import lru_cache
from itertools import combinations_with_replacement
from math import comb
from pathlib import Path


@lru_cache(None)
def costs(p):
    # For a cost, only the minimum count of multiple-defect starts is needed.
    if p==0:
        return {0:0}
    ans={}
    for d in range(2,11):
        left=p-comb(d,2)
        if left<0:
            break
        for cost,m in costs(left).items():
            x=cost+d-1
            ans[x]=min(m+1,ans.get(x,p+1))
    return ans


def feasible(a,d,p):
    return {a-d+c for c,m in costs(p).items() if a-d+c>=0 and c+m<=d}


def summary(h):
    return sum(h),sum(i*x for i,x in enumerate(h)),sum(comb(i,2)*x for i,x in enumerate(h))


def test():
    count=0
    for a in range(9):
        by={}
        for seq in combinations_with_replacement(range(11),a):
            key=(a,sum(seq),sum(comb(i,2) for i in seq))
            by.setdefault(key,set()).add(seq.count(0))
            count+=1
        for key,v in by.items():
            assert feasible(*key)==v
        if a<=2:
            assert all(len(v)==1 for v in by.values())
    assert feasible(3,6,6)=={0,1}
    assert feasible(4,6,3)=={0,1}
    print('Exhaustive histograms checked through total 8:',count)


def analyze(path):
    rows=[list(map(int,line.split())) for line in Path(path).read_text().splitlines()]
    assert len(rows)==1024 and all(len(row)==39 for row in rows)
    print('beta single_lower paired_lower paired_upper exact_count covered_lower covered_upper exact_status')
    for k,beta in enumerate((.47,.475,.49)):
        results=[]
        for row in rows:
            h=row[6+11*k:17+11*k]
            a,d,p=summary(h)
            v=feasible(a,d,p)
            assert h[0] in v and h[0]==row[6]
            lo,hi=min(v),max(v)
            results.append([max(0,a-d),lo,hi,lo==hi,lo>0,hi>0,(lo>0)==(hi>0)])
        print(beta,*map(sum,zip(*results)))


if __name__=='__main__':
    test()
    analyze('histograms.txt')
