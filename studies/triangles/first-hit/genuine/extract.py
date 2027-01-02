"""Extract the genuine witnesses and count additional rows at exponent 0.475."""
from pathlib import Path
import sys

from sympy import isprime
from forecast import R, S, sample, jobs, sha256, HERE

FORMS = [(1,-1),(1,1)] + [(m,r) for m in (5,25) for r in (-3,-1,1,3)]


def scales():
    rows = sample()
    digest = sha256(jobs(rows).encode('ascii')).hexdigest()
    assert 'jobs_sha256 '+digest in (HERE/'forecast.txt').read_text().splitlines()
    assert len(rows) == len(set(h for h,c,d in rows)) == 2048
    return rows


def check(h,c,d,a,b,ps):
    assert 0 < a <= R and abs(b) <= R and a%7 == b%7 == 0
    assert len(ps) == 10
    ns = {h}
    for p,(m,r) in zip(ps,FORMS):
        # Independent expansion of the two squares.
        v = m*m*(a*a+3*b*b)+3*r*r*h+6*m*r*(b*c-a*d)
        assert 7 < v < 2**64 and v not in ns
        ns.add(v)
        if p:
            assert p > 997 and p*p <= v < p**3 and v%p == 0
            assert p**40 > v**19 and isprime(p) and isprime(v//p)
        else:
            assert isprime(v)
    return True


def extract(trace, output):
    rows = scales()
    points = {h:(c,d) for h,c,d in rows}
    hits = {h:[] for h in points}
    late = {h:0 for h in points}
    seen = {h:set() for h in points}
    finished = set()
    with open(trace) as src:
        for line in src:
            h,a,*rest = map(int,line.split())
            assert h in points and h not in finished
            if not rest:
                assert len(seen[h]) <= a
                finished.add(h)
                continue
            b,*ps = rest
            assert (a,b) not in seen[h]
            seen[h].add((a,b))
            if any(ps):
                assert len(ps) == 10
                c,d = points[h]
                for p,(m,r) in zip(ps,FORMS):
                    if p:
                        v = (m*a-3*r*d)**2+3*(m*b+r*c)**2
                        assert 1 < p < v and v%p == 0
                        if p**40 <= v**19:
                            break
                else:
                    assert check(h,c,d,a,b,ps)
                    late[h] += 1
            else:
                assert check(h,*points[h],a,b,ps)
                hits[h].append((max(a,abs(b)),a,b))
    assert finished == set(points)
    with (output/'witnesses.txt').open('w') as w, (output/'initial.txt').open('w') as f:
        for h,c,d in rows:
            print(c,d,*(z for _,a,b in sorted(hits[h]) for z in (a,b)),file=w)
            print(h,len(hits[h])+late[h],file=f)


def read():
    rows = scales()
    lines = (HERE/'witnesses.txt').read_text().splitlines()
    init = (HERE/'initial.txt').read_text().splitlines()
    counts, initial = [], []
    for (h,c,d),line,first in zip(rows,lines,init,strict=True):
        cc,dd,*zs = map(int,line.split())
        hh,n = map(int,first.split())
        assert (cc,dd,hh) == (c,d,h) and h == c*c+3*d*d
        assert S*S < h <= 4*S*S and h%6 == 1 and isprime(h)
        pts = list(zip(zs[::2],zs[1::2],strict=True))
        assert len(set(pts)) == len(pts) <= n
        for a,b in pts:
            assert check(h,c,d,a,b,[0]*10)
        counts.append(len(pts))
        initial.append(n)
    return rows,counts,initial


if __name__ == '__main__':
    assert __debug__
    if len(sys.argv) == 3:
        extract(sys.argv[1],Path(sys.argv[2]))
    else:
        rows,x,y = read()
        print('Verified scales, hits, ordered pairs, covered, initial',
              len(x),sum(x),sum(n*(n-1) for n in x),sum(n>0 for n in x),sum(y))
