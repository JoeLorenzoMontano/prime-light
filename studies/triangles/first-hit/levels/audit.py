"""Precommitted randomized audit and exact finite bounds for tail levels."""
from collections import defaultdict
from math import comb, log, sqrt
from pathlib import Path
from sys import argv
from plan import N, probes

RES=512
FORMS=[(1,-1),(1,1)]+[(m,r) for m in (5,25) for r in (-3,-1,1,3)]


def upper(K,B):
    # Invert the inclusive lower tail at 1/200 with exact integers.
    def accept(u):
        return 200*sum(comb(u,j)*9**(u-j) for j in range(min(u,B)+1)) >= 10**u
    lo,hi=0,K+1
    while hi>lo+1:
        mid=(hi+lo)//2
        if accept(mid):
            lo=mid
        else:
            hi=mid
    assert accept(lo) and (lo==K or not accept(lo+1))
    return lo


def select(rows):
    # Use an event list so that empty bins require no work. Decisions use
    # only the removals revealed up to and including the current threshold.
    remaining={(a,b):(a,b,times) for a,b,times in rows}
    assert len(remaining)==len(rows)
    if len(remaining)<=1:
        return 0,len(remaining),next(iter(remaining.values()),None)
    drops=defaultdict(list)
    for a,b,times in rows:
        drops[min(times)].append((a,b))
    for i in sorted(drops):
        if i>=RES:
            break
        for key in drops[i]:
            del remaining[key]
        if len(remaining)<=1:
            return i,len(remaining),next(iter(remaining.values()),None)
    return RES-1,len(remaining),min(remaining.values(),key=lambda z:(max(z[0],abs(z[1])),z[0],z[1]))


def centre(a,b,m,r):
    # Multiply every centre by 3 exactly.
    return (3*m*a//r,3*m*b//r)


def losses(rows,n):
    # Count entering rows once per centre. A shared centre can remove several.
    width=RES//n
    live=defaultdict(int)
    end=defaultdict(list)
    for a,b,times in rows:
        keys=[centre(a,b,m,r) for m,r in FORMS]
        assert len(set(keys))==10
        for key in keys:
            live[key]+=1
        if min(times)<=RES:
            j=(min(times)-1)//width
            end[j].append((keys,[key for key,t in zip(keys,times) if t<=(j+1)*width]))
    levels=[1,2,3]
    z=len(rows)
    out=[[int(z>=k),0,0,0,0,0,0] for k in levels]
    for j in sorted(end):
        gone=end[j]
        D=len(gone)
        flags=[key for keys,marked in gone for key in marked]
        distinct=set(flags)
        assert D<=len(flags)<=10*D and sum(live[key] for key in distinct)==len(flags)
        for rec,k in zip(out,levels):
            if z<k or z>k+9 and z-D>=k:
                continue
            charge=sum(z-live[key]<k<=z for key in distinct)
            crossing=int(z-D<k<=z)
            assert abs(charge-crossing)<=comb(len(distinct),2)
            rec[1]+=len(flags)*(z==k)
            rec[2]+=charge
            rec[3]+=crossing
            rec[4]+=max(0,crossing-charge)
            rec[5]+=max(0,charge-crossing)
            rec[6]+=int(charge!=len(flags)*(z==k))
        for keys,_ in gone:
            for key in keys:
                live[key]-=1
        z-=D
    for k,(start,raw,J,cross,miss,extra,diff) in zip(levels,out):
        assert start-cross==int(z>=k) and cross==J+miss-extra
    return out


def load(path):
    stages=[list(map(int,line.split())) for line in Path('stages.txt').read_text().splitlines()]
    by={s[0]:[] for s in stages}
    assert len(stages)==len(by)==N
    with open(path) as stream:
        for line in stream:
            h,a,b,*times=map(int,line.split())
            assert len(times)==10 and all(1<=t<=RES+1 for t in times)
            by[h].append((a,b,times))
    for h,*sizes in stages:
        rows=by[h]
        assert len(set((a,b) for a,b,_ in rows))==len(rows)
        assert sizes==[sum(min(times)>i for _,_,times in rows) for i in range(0,RES+1,64)]
    return by


def main():
    assert __debug__
    by=load(argv[1])
    K=B=falses=singles=0
    counts=[]
    with open(argv[2],'w') as f:
        print('h stop remaining a b probe0 flag',file=f)
        for (h,rows),probe in zip(by.items(),probes(),strict=True):
            stop,left,row=select(rows)
            if row is not None:
                a,b,times=row
                flag=int(times[probe]<=RES)
                K+=1
                singles+=left==1
                B+=flag
                falses+=min(times)<=RES
            else:
                a=b=flag=0
            print(h,stop,left,a,b,probe,flag,file=f)
            counts.append(sum(min(z[2])>RES for z in rows))
    U=upper(K,B)
    print('N selected singleton multiple unclaimed flags upper_false',N,K,singles,K-singles,N-K,B,U)
    print('sample_lower',K-U,'of',N,'joint_shell_lower',f'{(K-U)/N-sqrt(log(200)/(2*N)):.9f}')
    print('actual_false_selected',falses,'actual_true_selected',K-falses)
    print('hits ordered_pairs covered',sum(counts),sum(x*(x-1) for x in counts),sum(x>0 for x in counts))
    print('bins k initial raw_charge centre_charge crossings missed excess shared_corrections terminal')
    for n in (8,32,128,512):
        table=[losses(rows,n) for rows in by.values()]
        for k in (1,2,3):
            totals=list(map(sum,zip(*(r[k-1] for r in table))))
            assert totals[0]-totals[3]==sum(x>=k for x in counts)
            print(n,k,*totals,totals[0]-totals[3])


if __name__=='__main__':
    main()
