"""Replay the frozen two-candidate experiment on all recorded late rows."""
from math import comb
from pathlib import Path
from decimal import Decimal,localcontext
import sys
from sympy import isprime
from draw import sample,BANDS
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'third'))
from verify import forms
R=BANDS[18][1]
STEPS=sample(18)
assert len(STEPS)==1024
POINTS={h:(c,d) for h,c,d in STEPS}


def extract(trace):
    groups={h:{} for h in POINTS}
    finished=set()
    with open(trace) as src:
        for line in src:
            h,a,*rest=map(int,line.split())
            assert h in groups and h not in finished
            if not rest:
                assert len(groups[h])<=a
                finished.add(h)
                continue
            b,*factors=rest
            c,d=POINTS[h]
            assert len(factors)==10 and 0<a<=R and abs(b)<=R
            key=(max(a,abs(b)),a,b)
            assert key not in groups[h]
            groups[h][key]=None
            # beta=49/100 includes all three test lists.
            save=[]
            for l,p in enumerate(factors):
                if p:
                    m,r=forms[l]
                    n=(m*a-3*r*d)**2+3*(m*b+r*c)**2
                    assert p>997 and p*p<=n<p**3 and n%p==0
                    if p**100<=n**49:
                        break
                    save.extend([l,p])
            else:
                groups[h][key]=save
    assert len(finished)==len(STEPS)
    for h,c,d in STEPS:
        print(h)
        for (r,a,b),row in sorted(groups[h].items()):
            if row is not None:
                print(a,b,*row)


def check():
    rows={}
    for line in Path('late.txt').read_text().splitlines():
        vals=list(map(int,line.split()))
        if len(vals)==1:
            h,=vals
            assert h not in rows
            rows[h]=[]
            c,d=POINTS[h]
            assert isprime(h) and c*c+3*d*d==h
            seen={}
            continue
        a,b,*rest=vals
        assert 0<a<=R and abs(b)<=R and a%7==b%7==0
        key=(max(a,abs(b)),a,b)
        assert not rows[h] or key>rows[h][-1][0]
        slots=dict(zip(rest[::2],rest[1::2]))
        assert len(slots)*2==len(rest) and set(slots)<=set(range(10))
        nums=set()
        labels=set()
        marked=[]
        level=0
        for i,(m,r) in enumerate(forms):
            v=m*m*(a*a+3*b*b)+3*r*r*h+6*m*r*(b*c-a*d)
            assert 7<v<2**64 and v not in nums and v!=h
            nums.add(v)
            center=(3*m*a//r,3*m*b//r)
            labels.add(center)
            assert seen.setdefault(center,v)==v
            if i in slots:
                p=slots[i]
                assert p>997 and v%p==0 and isprime(p) and isprime(v//p) and p*p<=v
                assert p**100>v**49
                marked.append(center)
                j=1 if p**1000>v**499 else (5 if p**200>v**99 else 10)
                level=max(level,j)
            else:
                assert isprime(v)
        rows[h].append((key,level,marked,labels))
    assert list(rows)==list(POINTS)
    return rows


def tail(N,B,prec):
    with localcontext() as ctx:
        ctx.prec=prec
        q=(1-(1+(Decimal(101)/99).ln())**(-10))**2
        mass=[Decimal(comb(N,k))*q**k*(1-q)**(N-k) for k in range(N+1)]
        assert abs(sum(mass)-1)<Decimal(10)**(4-prec)
        return f'{q:.12f}',f'{q*N:.9f}',f'{min(Decimal(1),2*min(sum(mass[:B+1]),sum(mass[B:]))):.12f}'


def score(data,eps):
    n=b=naive=once=retained=hits=covered=shared=0
    for rows in data.values():
        selected=[z for z in rows if z[1]<=eps]
        genuine=[z for z in rows if not z[1]]
        retained+=len(selected)
        hits+=len(genuine)
        covered+=bool(genuine)
        target=genuine[0][0][0] if genuine else None
        if not selected:
            assert not genuine
            continue
        first=selected[0]
        naive+=first[0][0]!=target
        if len(selected)>=2:
            n+=1
            b+=bool(first[1] and selected[1][1])
            shared+=bool(first[3]&selected[1][3])
        proxy=first[0][0]
        if first[2]:
            failed=first[2][0]
            proxy=next((pt[0][0] for pt in selected if failed not in pt[3]),None)
        if proxy!=target:
            assert first[1] and len(selected)>1 and selected[1][1]
            once+=1
    print(eps,retained,hits,covered,n,b,shared,naive,once)
    if eps==5:
        stats=tail(n,b,60)
        assert stats==tail(n,b,100)
        print('Primary probability per pair, expected count, two-sided tail:',*stats)


if __name__=='__main__':
    assert __debug__
    if len(sys.argv)==2:
        extract(sys.argv[1])
    else:
        data=check()
        print('epsilon_1000 retained hits covered N B shared_first_pair raw_wrong once_wrong')
        for i in (5,1,10):
            score(data,i)
