"""Recover exact screened list sizes and first-hit ranks from the two full traces."""
from pathlib import Path
from runpy import run_path
import sys

root = Path(__file__).resolve().parents[1]
forms = [(1,-1),(1,1)] + [(m,r) for m in (5,25) for r in (-3,-1,1,3)]
cutoffs = [(1,3),(2,5),(9,20)]


def key(a,b):
    return max(a,abs(b)),a,b


def extract(j, path):
    folder, script, witness = (('probe','design.py','witnesses.txt') if j == 18 else
                               ('isolation','plan.py','starts.txt'))
    design = run_path(str(root/folder/script))
    steps = {h: (c,d) for h,c,d in design['sample']()}
    R = design['R']
    hits = {}
    for line in (root/folder/witness).read_text().splitlines():
        h,x,*data = map(int,line.split())
        if j == 19:
            data = data[9:]
        hits[h] = {key(a,b) for a,b in zip(data[::2],data[1::2])}
        assert len(data) == 2*x and len(hits[h]) == x
    assert set(steps) == set(hits) and len(steps) == 1024
    first = {h:min(w, default=(R+1,0,0)) for h,w in hits.items()}
    totals = {h:[[0,0] for _ in cutoffs] for h in steps}
    seen = {h:set() for h in steps}
    headers = set()
    with open(path) as trace:
        for line in trace:
            h,a,*more = map(int,line.split())
            c,d = steps[h]
            if not more:
                assert h not in headers
                headers.add(h)
                continue
            b,*factors = more
            z = key(a,b)
            assert 0 < a and z[0] <= R and len(factors) == 10 and z not in seen[h]
            seen[h].add(z)
            assert (z in hits[h]) == (not any(factors))
            last = 2
            for p,(m,r) in zip(factors,forms):
                if not p:
                    continue
                n = (m*a-3*r*d)**2 + 3*(m*b+r*c)**2
                assert p > 997 and p*p <= n < p**3 and n%p == 0
                if p**5 <= n**2:
                    last = 0
                elif last == 2 and p**20 <= n**9:
                    last = 1
            for counts in totals[h][:last+1]:
                counts[0] += 1
                counts[1] += z <= first[h]
    assert headers == set(steps)
    for h in sorted(steps):
        assert hits[h] <= seen[h]
        print(j,h,len(hits[h]),*(v for n,k in totals[h] for v in (n,k if hits[h] else 0)))


if __name__ == '__main__':
    if len(sys.argv) != 3 or not __debug__:
        raise SystemExit('Run python3 extract.py TRACE_18 TRACE_19 with assertions enabled')
    print('band h hits A13 K13 A25 K25 A920 K920')
    extract(18,sys.argv[1])
    extract(19,sys.argv[2])
