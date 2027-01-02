from fractions import Fraction as F
from math import comb,sqrt
from collections import Counter,defaultdict
from pathlib import Path
import sys
base=Path(__file__).resolve().parent
rows={'a':[],'b':[],'c':[]}
seen=set()
for s in (base/'ranks.txt').read_text().splitlines()[1:]:
    j,h,x,a,k,*_=map(int,s.split())
    assert h not in seen and (x==0)==(k==0)
    seen.add(h)
    rows['a' if j==18 else 'b'].append((a,x,k))
for s in (base/'follow.txt').read_text().splitlines()[1:]:
    h,a,x,k,*_=map(int,s.split())
    assert h not in seen and (x==0)==(k==0)
    seen.add(h)
    rows['c'].append((a,x,k))
assert len(seen)==4096
with open(sys.argv[1],'w') as f:
    for group,points in rows.items():
        for a,x,k in points:print(group,a,x,k,file=f)

def profile(groups):
    xx=[p for g in groups for p in rows[g]]
    denom=len(xx)
    rows_by_ax=Counter((a,x) for a,x,k in xx if x)
    K=Counter(F(k,a) for a,x,k in xx if x)
    data=defaultdict(float)
    for (a,x),n in rows_by_ax.items():
        for j in range(1,a-x+2):
            data[F(j,a)]+=n*comb(a-j,x-1)/comb(a,x)
    seen=e=0
    gaps=[]
    for t in sorted(data):
        seen+=K[t]
        e+=data[t]
        gaps.append((seen-e,t,seen,e))
    print(groups,len(xx),'hits',sum(x for _,x,_ in xx),'occupied',seen,'breakpoints',len(data))
    for op in (max,min):print(op(gaps),float(op(gaps)[1]))
    for j in range(1,101):
        v=sum((k>0 and 100*k<=j*a) for a,x,k in xx)
        exp=sum(1-F(comb(a-j*a//100,x),comb(a,x)) for a,x,k in xx)
        if j==1: grid=[]
        grid.append((float(v-exp),j,v,float(exp)))
    print('grid',max(grid),min(grid))
    print('quarters',*(grid[j-1] for j in (10,25,50,75,90)))
    area=sum(((a+1)/(x+1)-k)/a for a,x,k in xx if x)
    sd=sqrt(sum(x*(a+1)*(a-x)/(a*a*(x+1)**2*(x+2)) for a,x,k in xx if x))
    print('area',area/denom,'sd',sd/denom,'z',area/sd)
for g in ['abc','ab','c','a','b']:profile(g)
