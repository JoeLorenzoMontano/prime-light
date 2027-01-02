"""Exploratory one- and two-row calculations from the late part of the trace."""
from collections import defaultdict
from math import comb, exp, log
from pathlib import Path
import sys

from extract import FORMS, read
from forecast import N, ROOT

sys.path.insert(0,str(ROOT/'endpoint'))
from flow import at_most


def extract_marks(rows, trace, x, init):
    steps = {h:(c,d) for h,c,d in rows}
    marks = defaultdict(list)
    finished = set()
    for line in open(trace):
        h,a,*rest = map(int,line.split())
        assert h in steps and h not in finished
        if not rest:
            finished.add(h)
            continue
        b,*ps = rest
        c,d = steps[h]
        times = []
        for p,(m,r) in zip(ps,FORMS,strict=True):
            if p:
                v = (m*a-3*r*d)**2+3*(m*b+r*c)**2
                assert p>1 and v%p == 0 and p*p <= v
                if p**40 <= v**19:
                    break
                lo,hi = 0,250
                while hi-lo>1:
                    mid = (lo+hi)//2
                    if at_most(p,v,4750+mid):
                        hi = mid
                    else:
                        lo = mid
                times.append(hi)
        else:
            if times:
                marks[h].append(tuple(sorted(times)))
    assert finished == set(steps)
    for (h,_,_),count,n in zip(rows,x,init,strict=True):
        assert len(marks[h])+count == n
        print(h,*(','.join(map(str,r)) for r in sorted(marks[h])))


def test(data,x,init,step):
    m = [sum(init),sum(n*(n-1) for n in init)]
    A = m.copy()
    H, err = [0.,0.],[0.,0.]
    target = [sum(x),sum(n*(n-1) for n in x)]
    for start in range(0,250,step):
        end = start+step
        G,F,Q = [0,0],[0,0],[0,0]
        for true_count,rows in zip(x,data,strict=True):
            fails = [sum(v<=end for v in r) for r in rows if r[0]>start]
            n = true_count + len(fails)
            nxt = n-sum(f>0 for f in fails)
            B = sum(fails)
            C = sum(comb(f,2) for f in fails)
            G[0] += nxt
            G[1] += nxt*(nxt-1)
            F[0] += B
            F[1] += 2*(n-1)*B
            Q[0] += C
            Q[1] += 2*(n-1)*C+B*B-sum(f*f for f in fails)
        for j in (0,1):
            assert A[j]-F[j] <= G[j] <= min(A[j],A[j]-F[j]+Q[j])
            hazard = F[j]/A[j]
            H[j] += hazard/(j+1)
            err[j] = err[j]*exp(-hazard)+max(Q[j],A[j]*hazard**2/2)
            assert abs(G[j]-m[j]*exp(-(j+1)*H[j])) <= err[j]+1e-8
        A = G
    assert A == target
    print("steps",250//step)
    for j in (0,1):
        expected = m[j]*exp(-(j+1)*H[j])
        print("order",j+1,"initial",m[j],"actual",A[j],"estimate",f"{expected:.4f}",
              "bound",f"{err[j]:.4f}","hazard",f"{H[j]:.7f}")
    print("H2-H1",f"{H[1]-H[0]:.7f}", "exact_log_ratio_change",
          f"{-0.5*log((A[1]/m[1])/(A[0]/m[0])**2):.7f}")


if __name__ == '__main__':
    assert __debug__
    rows,x,init = read()
    if len(sys.argv) > 1:
        extract_marks(rows,sys.argv[1],x,init)
    else:
        data = []
        for (h,c,d),line,n,y in zip(rows,Path('marks.txt').read_text().splitlines(),init,x,strict=True):
            hh,*words = line.split()
            assert int(hh) == h and len(words) == n-y
            data.append([list(map(int,w.split(','))) for w in words])
            assert all(1<=len(r)<=10 and sorted(r)==r and r[0]>=1 and r[-1]<=250 for r in data[-1])
        assert len(data)==N
        for step in (50,10,5,1):
            test(data,x,init,step)
