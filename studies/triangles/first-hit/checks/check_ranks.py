"""Exact identities and retrospective rank diagnostics. Run from first-hit."""
from bisect import bisect_right
from fractions import Fraction as F
from math import comb,exp
from pathlib import Path


def Fbin(n,j):
    return comb(n,j) if n>=j else 0


for n in range(21):
    for j in range(1,11):
        assert sum(Fbin(m-1,j-1)*(n-m) for m in range(1,n+1))==Fbin(n,j+1)
        assert sum(Fbin(m-1,j-1) for m in range(1,n+1))==Fbin(n,j)


def reports(path,cap,offset,fitted=False):
    rows=[]
    for line in Path(path).read_text().splitlines():
        h,k,*rest=map(int,line.split())
        assert len(rest)==offset+2*k
        rs=sorted(max(a,abs(b)) for a,b in zip(rest[offset::2],rest[offset+1::2]))
        assert all(1<=r<=cap for r in rs)
        rows.append(rs)
    size=len(rows)
    mu=F(sum(map(len,rows)),size)
    radii=sorted(r for rs in rows for r in rs)
    def clock(r):
        return F(bisect_right(radii,r),size) if fitted else mu*F(r*r,cap*cap)
    times=[[clock(r) for r in rs] for rs in rows]
    print(path,'cap',cap,'scales',size,'mean',float(mu),'clock','pooled' if fitted else 'area')
    print('area u    covered target    G0       G2       G3       B1       B2       neg      error_budget')
    for area in (F(1,4),F(1,2),F(3,4),F(1)):
        t=F(sum(F(r*r,cap*cap)<=area for r in radii),size) if fitted else mu*area
        counts=[sum(v<=t for v in row) for row in times]
        def average(values):
            return F(sum(values),size)
        def moment(j):
            return average(Fbin(n,j) for n in counts)
        coverage=average(n>0 for n in counts)
        g=[moment(1)-t]
        for m in range(1,max(map(len,rows))+1):
            g.append(average(max(0,n-m) for n in counts)-
                     average(max(0,t-row[m-1]) for row in times if len(row)>=m))
        b=[0]
        for j in range(1,len(g)):
            integral=average(Fbin(i,j-1)*(t-v) for row in times
                             for i,v in enumerate(row) if v<=t)
            b.append(moment(j+1)-integral)
            assert b[j]==sum(Fbin(m-1,j-1)*g[m] for m in range(1,len(g)))
        neg=sum((m-1)*max(0,-g[m]) for m in range(2,len(g)))
        budget=abs(b[1]-g[0])+max(0,b[2])+neg
        assert abs(g[1]-g[0])<=budget
        assert g[1]-g[0]==-coverage+average(min(t,row[0]) if row else t for row in times)
        print(str(area),*(f'{float(v):.5f}' for v in
             [t,coverage,1-exp(-float(t)),g[0],g[2],g[3],b[1],b[2],neg,budget]))


if __name__=='__main__':
    for fitted in (False,True):
        reports('probe/witnesses.txt',215519,0,fitted)
        reports('isolation/starts.txt',252000,9,fitted)
