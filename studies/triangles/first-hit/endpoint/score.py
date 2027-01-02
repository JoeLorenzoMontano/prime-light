"""Recheck the nested screens and score first-order deletion on the entire path."""
from collections import Counter
from fractions import Fraction as F
from math import gcd
from pathlib import Path
from sympy import isprime
from collect import forms,ROOT,BANDS
from plan import sample

levels=(1,2,4,5,8,10,15,20,25)
powers=[((500-i)//gcd(500-i,1000),1000//gcd(500-i,1000)) for i in levels]


def load():
    extra={}
    for line in Path('near.txt').read_text().splitlines()[1:]:
        nums=list(map(int,line.split()))
        if len(nums)==1:
            h,=nums
            assert h not in extra
            extra[h]=[]
        else:
            a,b,*rest=nums
            marks=dict(zip(rest[::2],rest[1::2]))
            assert 2*len(marks)==len(rest)>0 and set(marks)<=set(range(10))
            extra[h].append((a,b,marks))
    for j in (18,19):
        lines=(ROOT/'third'/f'lists{j}.txt').read_text().splitlines()[1:]
        R=BANDS[j][1]
        for line,(h,c,d) in zip(lines,sample(j),strict=True):
            fields=list(map(int,line.split()))
            assert h==fields[0]==c*c+3*d*d
            pts=extra.pop(h)+[(a,b,{}) for a,b in zip(fields[27::3],fields[28::3])]
            assert len(pts)==len({(a,b) for a,b,m in pts})
            checked=[]
            seen={}
            for a,b,mk in pts:
                r=max(a,abs(b))
                assert 0<a<=r<=R and a%7==b%7==0
                nums=set()
                at=0
                centers=set()
                bad=set()
                for l,(m,t) in enumerate(forms):
                    n=m*m*(a*a+3*b*b)+3*t*t*h+6*m*t*(b*c-a*d)
                    assert 7<n<2**64 and n!=h and n not in nums
                    nums.add(n)
                    key=(3*m*a//t,3*m*b//t)
                    assert seen.setdefault(key,n)==n
                    centers.add(key)
                    if l not in mk:
                        assert isprime(n)
                    else:
                        p=mk[l]
                        assert p>997 and p*p<=n and n%p==0 and isprime(p) and isprime(n//p)
                        assert p**40>n**19
                        bad.add(key)
                        while p**powers[at][1]<=n**powers[at][0]:
                            at+=1
                checked.append(((r,a,b),levels[at] if bad else 0,centers,bad))
            yield h,R,sorted(checked)
    assert not extra


def first(rows,remove=None):
    return next((key[0] for key,eps,labels,bad in rows if remove not in labels),None)


def benchmark(data,eps):
    raw,adjusted,truth=Counter(),Counter(),Counter()
    box=Counter()
    once=Counter()
    err=Counter()
    for h,R,pts in data:
        rows=[z for z in pts if z[1]<=eps]
        target=first([z for z in rows if not z[3]])
        f=first(rows)
        bad=set().union(*(v for k,e,l,v in rows))
        b=len(bad)
        box.update(starts=len(rows),bad=b,pairs=b*(b-1)//2,two=int(b>=2))
        # Each deletion is a signed change to the radius measure on this scale.
        measure=Counter({f:1})
        # Check just the first point. After its first failed reading, skip
        # every row sharing that center. Do not check the next point.
        proxy=f
        if rows and rows[0][3]:
            a,b0=rows[0][0][1:]
            faulty=next((3*m*a//t,3*m*b0//t) for m,t in forms
                        if (3*m*a//t,3*m*b0//t) in rows[0][3])
            proxy=first(rows,faulty)
        assert b>=2 or proxy==target
        err.update(proxy=int(proxy!=target))
        if proxy is not None:
            once[F(proxy,R)]+=1
        if rows:
            for label in rows[0][3]:
                measure[f]-=1
                measure[first(rows,label)]+=1
        # Only a bad label on the very first point can change the answer.
        assert sum(measure.values())==1
        cost=sum(abs(measure[r]-int(r==target)) for r in set(measure)|{target})
        assert cost%2==0 and cost//2<=b*(b-1)
        if eps==1 and (cost or proxy!=target):
            print('case',h, 'marks',b,'target',target,'once',proxy,'signed',
                  *sorted((str(r),v) for r,v in measure.items() if v))
        if b<=1:
            assert not cost
        err.update(raw=int(f!=target),adjusted=int(bool(cost)),variation=cost//2)
        if target is not None:
            truth[F(target,R)]+=1
        if f is not None:
            raw[F(f,R)]+=1
        for r,v in measure.items():
            if r is not None:
                adjusted[F(r,R)]+=v
    def peak(a):
        t=mx=0
        for x in sorted(set(a)|set(truth)):
            t+=a[x]-truth[x]
            if abs(t)>abs(mx):
                mx=t
        return mx
    print(eps,*(box[k] for k in ('starts','bad','two','pairs')),err['raw'],err['adjusted'],
          err['variation'],sum(raw.values()),sum(adjusted.values()),sum(truth.values()),
          peak(raw),peak(adjusted),err['proxy'],sum(once.values()),peak(once))


if __name__=='__main__':
    assert __debug__
    data=list(load())
    assert len(data)==3072 and sum(sum(not z[1] for z in pts) for h,R,pts in data)==6821
    print('epsilon_1000 starts bad_labels multi_boxes pairs raw_wrong corrected_wrong total_variation cap_raw cap_corrected cap_true peak_raw peak_corrected once_wrong once_cap peak_once')
    for i in levels:
        benchmark(data,i)
