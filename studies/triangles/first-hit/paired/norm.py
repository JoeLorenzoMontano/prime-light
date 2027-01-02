"""Risk of cancellation at equal start norm. Descriptive check, given archived hits."""
from collections import defaultdict
from pathlib import Path
from math import isqrt,log
import subprocess
import sys

from inputs import HERE, verified, forms
from score import points
sys.path.insert(0,str(HERE.parent/"density"))
import followup

if not __debug__:
    raise RuntimeError("Enable assertions.")


def rows(path):
    for line in path.read_text().splitlines():
        yield list(map(int,line.split()))


def archived():
    d=HERE.parent/"density"
    v=HERE.parent/"validation"
    steps={h:(c,e) for f in (d/"scales.txt",v/"bands.txt") for j,h,c,e in rows(f)}
    for f in (v/"counts.txt",*sorted(d.glob("hits*.txt"))):
        for j,h,k,cap,n,*raw in rows(f):
            if k==10:
                assert 2*n==len(raw)
                yield j,h,*steps[h],cap,zip(raw[::2],raw[1::2])
    for j,batch in followup.model.draw():
        for (h,c,e),(h2,*raw) in zip(batch,rows(d/f"repeat{j}.txt"),strict=True):
            assert h==h2
            yield j,h,c,e,followup.cutoffs[j],zip(raw[::2],raw[1::2])


def current():
    for j,r,batch in verified():
        for (h,c,e),pts in zip(batch,points(j,r,batch),strict=True):
            yield j,h,c,e,2*r,sorted(pts)


def slowcheck(job):
    # Independent loop over a rather than b. Test divisibility by all
    # integers through the cutoff. The first proper divisor must be prime.
    j,h,c,d,cap,a,b=job
    L=2*j*log(2)
    cut=[7,int(L),int(L*L),997,int(L**3)]
    q=a*a+3*b*b
    def rivals():
        for x in range(7,min(cap,isqrt(q))+1,7):
            y=isqrt((q-x*x)//3)
            if x*x+3*y*y!=q or y>cap or y%7:continue
            for v in {y,-y}:
                if (x,v)==(a,b):continue
                vals=[m*m*q+3*r*r*h+6*m*r*(c*v-d*x) for m,r in forms(2)]
                if min(vals)<=7 or h in vals or len(set(vals))<10:continue
                yield next((p for p in range(2,cut[-1]+1)
                            if any(n!=p and n%p==0 for n in vals)),cut[-1]+1)
    factors=list(rivals())
    return [sum(p>k for p in factors) for k in cut]


def run(label,stream):
    jobs=[]
    scales=set()
    for j,h,c,d,cap,pts in stream:
        assert h not in scales
        scales.add(h)
        jobs.extend((j,h,c,d,cap,a,b) for a,b in pts)
    data="".join(" ".join(map(str,row))+"\n" for row in jobs)
    reply=subprocess.run([sys.argv[1]],input=data,capture_output=True,check=True,text=True)
    risk=defaultdict(list)
    checked=set()
    for job,line in zip(jobs,reply.stdout.splitlines(),strict=True):
        j,h,a,b,*counts=map(int,line.split())
        assert (j,h,a,b)==(*job[:2],*job[-2:]) and len(counts)==5
        if j not in checked:
            assert slowcheck(job)==counts
            checked.add(j)
        risk[h].append(counts)
    print(label,"scales",len(scales),"covered",len(risk),"hits",len(jobs),"crosschecks",len(checked))
    print("screen ordered_pairs hits_at_risk scales_at_risk scales_with_an_isolated_hit")
    for k,y in enumerate(("7","floor(L)","floor(L^2)","997","floor(L^3)")):
        print(y,sum(t[k] for batch in risk.values() for t in batch),
              sum(t[k]>0 for batch in risk.values() for t in batch),
              sum(any(t[k]>0 for t in batch) for batch in risk.values()),
              sum(any(t[k]==0 for t in batch) for batch in risk.values()))


if __name__=="__main__":
    run("Earlier",archived())
    if "--earlier" not in sys.argv:
        run("Paired",current())
