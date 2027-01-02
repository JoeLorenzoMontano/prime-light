"""Encode a scan or check every recorded hit and score the frozen comparisons."""
import csv
from collections import Counter
import math
import sys
import numpy as np
from sympy import isprime
from inputs import HERE, verified, forms, rates, radii

if not __debug__:
    raise RuntimeError("Enable assertions.")


def archive(raw):
    # Each file records 1,024 consecutive rows or the remainder.
    with open(raw) as f:
        for j,r,rows in verified():
            for i in range(0,len(rows),1024):
                with open(f"points{j}_{i//1024}.txt","w") as out:
                    for h,c,d in rows[i:i+1024]:
                        band,x,k,cap,n,*xy=map(int,next(f).split())
                        assert (band,x,k,cap,2*n)==(j,h,10,2*r,len(xy))
                        print(h,*xy,file=out)
        assert not f.read().strip()


def points(j,r,rows):
    for i in range(0,len(rows),1024):
        lines=(HERE/f"points{j}_{i//1024}.txt").read_text().splitlines()
        for (h,c,d),line in zip(rows[i:i+1024],lines,strict=True):
            x,*xy=map(int,line.split())
            assert h==x==c*c+3*d*d and h%6==1 and isprime(h)
            pts=set(zip(xy[::2],xy[1::2],strict=True))
            assert 2*len(pts)==len(xy)
            assert all(0<a<=2*r and abs(b)<=2*r for a,b in pts)
            yield pts


def verify(j,r,rows,boxes,direct):
    unique=Counter()
    adjacent=0
    for index,((h,c,d),pts) in enumerate(zip(rows,boxes,strict=True)):
        if index<16:
            band,k,cap,n,*xy=direct.pop(h)
            assert (j,10,2*r,len(pts),2*n)==(band,k,cap,n,len(xy))
            assert pts==set(zip(xy[::2],xy[1::2]))
        for a,b in pts:
            adjacent+=int((5*a,5*b) in pts)
            ns=[(m*a-3*t*d)**2+3*(m*b+t*c)**2 for m,t in forms(2)]
            assert ns==[m*m*(a*a+3*b*b)+3*t*t*h+6*m*t*(b*c-a*d) for m,t in forms(2)]
            assert len(set(ns))==10 and h not in ns and 7<min(ns)<=max(ns)<2**64
            assert all(isprime(n) for n in ns)
            unique.update(ns)
    print("Band",j,"scales",len(rows),"readings",sum(unique.values()),"distinct",
          len(unique),"fivefold pairs",adjacent,file=sys.stderr)


def z(x,mean,v):
    assert v>0
    return (x-mean)/math.sqrt(v)


def comparisons(output,band,X,L):
    for name in X:
        n=X[name]
        lam=L[name]
        p=-np.expm1(-lam)
        occupied=n>0
        m=lam[occupied]/p[occupied]
        v=m*(1-m*np.exp(-lam[occupied]))
        stats=[
          ("starts",n.sum(),lam.sum(),lam.sum()),
          ("covered",occupied.sum(),p.sum(),(p*(1-p)).sum()),
          ("pairs",(n*(n-1)//2).sum(),(lam**2/2).sum(),(lam**3+lam**2/2).sum()),
          ("extras_given_coverage",n.sum()-occupied.sum(),(m-1).sum(),v.sum())]
        if name=="leading":
            # Descriptive check added after seeing the secondary leading result.
            prop=lam/L["full"]
            assert np.all((prop>0)&(prop<1))
            prob=-np.expm1(X["full"]*np.log1p(-prop))
            stats.append(("covered_given_full_counts",occupied.sum(),prob.sum(),(prob*(1-prob)).sum()))
            stats.append(("starts_given_full_counts",n.sum(),X["full"]@prop,X["full"]@(prop*(1-prop))))
        if name=="full":
            stats.append(("starts_97pct",n.sum(),.97*lam.sum(),.97*lam.sum()))
        for label,obs,expected,var in stats:
            output.writerow([band,name,label,len(n),int(obs),
                            *[f"{x:.6f}" for x in (expected,var,z(obs,expected,var))]])
    o=X["origin"]>0
    a=X["adjacent"]>0
    discord=o^a
    po,pa=[-np.expm1(-L[region][discord]) for region in ("origin","adjacent")]
    q=po*(1-pa)/(po*(1-pa)+pa*(1-po))
    v=(q*(1-q)).sum()
    wins=(o&discord).sum()
    output.writerow([band,"paired","origin_wins",discord.sum(),wins,
                     *[f"{x:.6f}" for x in (q.sum(),v,z(wins,q.sum(),v))]])
    print("Band",band,"origin only",wins,"adjacent only",(a&discord).sum(),
          "both",(a&o).sum(),"neither",(~(a|o)).sum(),file=sys.stderr)


def main():
    with (HERE/"forecast.csv").open() as f:
        expected={(int(row["j"]),row["region"]):row for row in csv.DictReader(f)}
    direct={}
    for row in (HERE/"direct.txt").read_text().splitlines():
        j,h,*rest=map(int,row.split())
        assert h not in direct
        direct[h]=[j,*rest]
    assert len(direct)==32
    groups=[]
    out=csv.writer(sys.stdout,lineterminator="\n")
    out.writerow("band region statistic sample observed expected variance z".split())
    for j,r,rows in verified():
        boxes=list(points(j,r,rows))
        verify(j,r,rows,boxes,direct)
        X,L={},{}
        for name,(radius,shift) in radii(rows,r).items():
            lam=rates(rows,radius,shift)
            for k,v in (("starts64",lam.sum()),("hits64",-np.expm1(-lam).sum())):
                assert abs(float(expected[j,name][k])-v)<1e-6
            L[name]=lam
            X[name]=np.array([sum(shift<a<=shift+rad and abs(b)<=rad for a,b in pts)
                               for pts,rad in zip(boxes,np.broadcast_to(radius,(len(rows),)),strict=True)])
        assert np.all(X["full"]>=X["origin"]+X["adjacent"])
        assert np.all(X["origin"]>=X["leading"])
        comparisons(out,j,X,L)
        groups.append((X,L))
    assert not direct
    comparisons(out,"all",*[{k:np.concatenate([g[i][k] for g in groups]) for k in X}
                            for i in (0,1)])
    print("Direct enumeration matched all 32 specified boxes.",file=sys.stderr)


if __name__=="__main__":
    if len(sys.argv)==2:
        archive(sys.argv[1])
    else:
        main()
