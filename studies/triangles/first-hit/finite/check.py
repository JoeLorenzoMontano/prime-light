"""Replay the two finite existence statements. Python 3 and SymPy."""
import csv
from pathlib import Path
from sympy import isprime, primerange

if not __debug__:
    raise SystemExit("Run without -O to check every assertion.")
root = Path(__file__).resolve().parents[2]
data = root / "data"


def parse(path):
    for line in path.read_text().splitlines():
        yield tuple(map(int, line.split()))


def labels(a,b,c,d):
    yield (a+3*d)**2 + 3*(b-c)**2
    yield (a-3*d)**2 + 3*(b+c)**2
    for m in (5,25):
        for r in (-3,-1,1,3):
            yield (m*a - 3*r*d)**2 + 3*(m*b + r*c)**2


def check():
    base = root / 'bridge' / 'fives' / 'revised'
    old = [(7,1340,100,2,1), *parse(base/'base.txt'), *parse(base/'fresh.txt')]
    new = sorted(row for batch in 'EL' for i in range(6)
                 for row in parse(data / f'{batch}{i}.txt'))
    assert (len(old),len(new)) == (2556,8440)
    rows = old+new
    assert [v[0] for v in rows] == [p for p in primerange(250001) if p%6==1]
    with (data/'full_range.csv').open() as f:
        table = list(csv.DictReader(f))
    assert len(rows)==len(table)
    max_radius = [0,0]
    for (h,a,b,c,d),row in zip(rows,table):
        assert (h,a,b,c,d) == tuple(int(row[k]) for k in 'habcd')
        assert c>0 and d>0 and a>0 and h==c*c+3*d*d
        region = int(h>50000)
        radius = max(a,abs(b))
        assert int(row['first_radius'])==radius and int(row['in_new_range'])==region
        max_radius[region] = max(max_radius[region], radius)
        values = list(labels(a,b,c,d))
        assert len(values)==10 and len(set([h]+values))==11
        assert all(7<n<2**64 and isprime(n) for n in values)
    assert max_radius == [390866,520184]
    print(f"Verified {len(rows):,} scales and {10*len(rows):,} prime readings. "
          f"Maximum witness radii {max_radius}. No minimum check.")


if __name__=='__main__':
    check()
