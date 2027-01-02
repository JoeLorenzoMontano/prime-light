"""Extract the last 0.025 in divisor exponents and cross-check every genuine hit."""
from pathlib import Path
import sys
from multiprocessing import Pool
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'third'))
from verify import forms, jobs, BANDS

def collect(job):
    j,h,c,d,total,rows=job
    assert c*c+3*d*d==h and len(rows)<=total
    for_print=[]
    places=[]
    for a,b,*factors in rows:
        assert len(factors)==10
        marks=[]
        for l,p in enumerate(factors):
            if not p:
                continue
            m,r=forms[l]
            n=(m*a-3*r*d)**2+3*(m*b+r*c)**2
            assert n%p==0 and p*p<=n<p**3 and p>997
            if p**40<=n**19:
                break
            marks.append((l,n,p))
        else:
            for_print.append((max(a,abs(b)),a,b,marks))
        places.append((max(a,abs(b)),a,b))
    assert len(set(places))==len(places)
    rank={s:i+1 for i,s in enumerate(sorted(places))}
    starts=sorted(for_print)
    hits=[(rank[r,a,b],a,b) for r,a,b,mk in starts if not mk]
    return h,len(rows),hits,starts


if __name__=='__main__':
    assert __debug__ and len(sys.argv)==3
    print('h then, up to the next singleton line, a b (slot_zero_based least_prime)* for additional candidates')
    with Pool(5) as pool:
        for j,f in zip((18,19),sys.argv[1:]):
            src=(ROOT/'third'/f'lists{j}.txt').read_text().splitlines()[1:]
            data=pool.imap(collect,jobs(j,f),chunksize=10)
            for line,(h,count,hits,starts) in zip(src,data,strict=True):
                fields=list(map(int,line.split()))
                assert fields[:3]==[h,count,len(hits)]
                assert fields[26:]==[x for t in hits for x in t]
                print(h)
                for r,a,b,mk in starts:
                    if mk:
                        assert r<=BANDS[j][1]
                        print(a,b,*(x for l,n,p in mk for x in (l,p)))
