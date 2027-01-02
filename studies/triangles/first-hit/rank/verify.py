"""Verify all recorded ten-reading rows and produce the fixed follow-up table."""
from multiprocessing import Pool
import sys
from sympy import isprime
from plan import R, sample

forms = [(1,-1),(1,1)] + [(m,r) for m in (5,25) for r in (-3,-1,1,3)]


def verify(job):
    h,c,d,total,rows = job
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
        flags[key] = not any(factors)
    hits = [(i,a,b) for i,(r,a,b) in enumerate(sorted(flags),1) if flags[(r,a,b)]]
    return h,len(flags),len(hits),hits[0][0] if hits else 0,semis,*(v for _,a,b in hits for v in (a,b))


def jobs(trace):
    steps = sample()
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
        yield h,c,d,totals[h],data.pop(h)


if __name__=='__main__':
    if len(sys.argv)!=2 or not __debug__:
        raise SystemExit('Run python3 verify.py TRACE with assertions enabled')
    print('h retained hits first_rank_or_zero semiprime_readings genuine_coordinate_pairs_in_order')
    with Pool(6) as pool:
        for row in pool.imap(verify,jobs(sys.argv[1]),chunksize=8):
            print(*row)
