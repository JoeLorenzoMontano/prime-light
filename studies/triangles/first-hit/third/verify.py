"""Verify all recorded ten-reading rows and produce the fixed follow-up table."""
from multiprocessing import Pool
import sys
from sympy import isprime
from plan import BANDS, sample

forms = [(1,-1),(1,1)] + [(m,r) for m in (5,25) for r in (-3,-1,1,3)]


def verify(job):
    j,h,c,d,total,rows = job
    R = BANDS[j][1]
    assert h == c*c+3*d*d and isprime(h) and len(rows)<=total
    flags = {}
    semis = 0
    for a,b,*factors in rows:
        key = (max(a,abs(b)),a,b)
        assert key not in flags and a>0 and key[0]<=R and a%7==b%7==0
        norm = a*a+3*b*b
        cross = b*c-a*d
        readings = [m*m*norm+3*r*r*h+6*m*r*cross for m,r in forms]
        assert len(factors)==len(set(readings))==10 and min(readings)>7 and h not in readings
        assert max(readings)<2**64
        for n,p in zip(readings,factors):
            if p:
                assert 997<p and p*p<=n<p**3 and n%p==0
                assert isprime(p) and isprime(n//p)
                semis += 1
            else:
                assert isprime(n)
        flags[key] = sum(p!=0 for p in factors)
    prefix = 17*len(flags)//50
    hist = [[0]*11 for _ in range(2)]
    hits = []
    for i,((r,a,b),count) in enumerate(sorted(flags.items()),1):
        hist[int(i>prefix)][count]+=1
        if not count:
            hits.append((i,a,b))
    assert sum(hist[0])==prefix and sum(hist[1])==len(flags)-prefix
    assert sum(d*(u+v) for d,(u,v) in enumerate(zip(*hist)))==semis
    return (h,len(flags),len(hits),hits[0][0] if hits else 0,*hist[0],*hist[1],
            *(v for hit in hits for v in hit))


def jobs(j,trace):
    steps = sample(j)
    data = {h:[] for h,c,d in steps}
    totals = {}
    with open(trace) as src:
        for line in src:
            h,*values = map(int,line.split())
            assert h not in totals
            if len(values)==1:
                totals[h] = values[0]
            else:
                assert len(values)==12
                data[h].append(values)
    assert set(data)==set(totals)
    for h,c,d in steps:
        yield j,h,c,d,totals[h],data.pop(h)


if __name__=='__main__':
    if len(sys.argv)!=3 or not __debug__:
        raise SystemExit('Run python3 verify.py BAND TRACE with assertions enabled')
    print('h retained hits first_rank_or_zero prefix_counts_0_to_10 later_counts_0_to_10 hit_triples_rank_a_b')
    with Pool(6) as pool:
        for row in pool.imap(verify,jobs(int(sys.argv[1]),sys.argv[2]),chunksize=8):
            print(*row)
