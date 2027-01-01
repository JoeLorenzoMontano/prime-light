"""Exhaustive local tests and checks on previously published rows."""
from pathlib import Path
from itertools import product
from collections import Counter
import csv

HERE=Path(__file__).resolve().parent
DIR=((0,2),(3,1),(3,-1))


def check(a,b,u,v,m):
    def n(i):
        return (m*a+i*u)**2+3*(m*b+i*v)**2
    all_n=[n(i) for i in range(m+1)]
    if m==5:
        ok=all(t%7 for t in all_n)
        assert ok==((2*a+u)%7==0 and (2*b+v)%7==0)
        if ok:
            assert [t%35 for t in all_n[1:-1]]==[27,3,3,27]
            assert all(t%7 in (3,5,6) for t in all_n[1:-1])
            for h in range(1,4):
                assert any((7*h+j)%5==0 for j in range(1,7))
            return 4
    else:
        ok=all(t%5 for t in all_n)
        assert ok==((a*v-b*u)%5!=0)
        if ok:
            count=sum(t%5 in (2,3) for t in all_n[1:-1])
            assert count in (2,3)
            return count
    return 0


def validate(m,values):
    assert all(t%6==1 and t>7 for t in values)
    assert all(t%m==12*i*i%m for i,t in enumerate(values,1))
    if m==5:
        assert [t%210 for t in values]==[97,73,73,97]
    else:
        assert sum(t%5 in (2,3) for t in values) in (2,3)


def expand(p,q,m):
    ns=[m*m*p+m*i*(q-p-12)+12*i*i for i in range(1,m)]
    validate(m,ns)
    return ns


def main():
    for m in (5,7):
        r=12-m
        positions={(i*u%m,i*v%m) for u,v in DIR for i in range(1,m)}
        assert len(positions)==3*(m-1)
        for x,y in product(range(m),repeat=2):
            assert ((x,y) in positions)==(pow(x*x+3*y*y,(m-1)//2,m)==m-1)
        print(m,'local counts',Counter(check(a,b,u,v,m) for a,b in product(range(r),repeat=2) for u,v in DIR))
    assert [n for n in range(210) if n%6==1 and n%35 in (3,27)]==[73,97]
    seen=Counter()
    with (HERE.parent/'expansion'/'examples.csv').open() as f:
        for row in csv.DictReader(f):
            p,q,m=map(int,(row['p'],row['q'],row['m']))
            assert expand(p,q,m)==[int(row['r'+str(i)]) for i in range(1,m)]
            seen[m]+=1
    for p,q,path in [(78066127929919,78066144330121,'555'),(6544978065889,6544989116383,'75'),
                     (479851425045829,479851549472803,'77')]:
        for m in map(int,path):
            ns=expand(p,q,m)
            p,q=ns[m//2-1:m//2+1]
    print('Published rows',dict(seen),'and seven rounds across three centered paths verified')


if __name__=='__main__':
    main()
