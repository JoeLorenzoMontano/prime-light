"""Convert the fixed enumerator's stdout to reviewable tables, or verify them."""
import argparse
import csv
import io
import json
from pathlib import Path
import numpy as np
from model import DS, SCREENS, LO, HI, forecast, summary

HERE = Path(__file__).resolve().parent
# One S record per d,m. Cumulative prefix counts are padded to length 7.
# Each next group of 6 follows SCREENS, from no screen beyond 3 to 9973.
FIELDS = (['prefix'+str(i) for i in range(7)] +
          [name+str(b) for name in ('pairs','other','other_hits') for b in SCREENS])


def read(path):
    records, hits = {}, []
    for line in Path(path).read_text().splitlines():
        kind,*vals = line.split()
        d,m,*a = map(int, vals)
        assert d in DS and m in (5,7)
        if kind == 'H':
            t, = a
            hits.append((d,m,t))
        else:
            assert kind == 'S' and (d,m) not in records
            records[d,m] = dict(zip(FIELDS,a,strict=True))
    assert len(records)==196
    assert hits == sorted(set(hits))
    return records, hits


def norms(d,m,t):
    p = (t*t+3*(d-2)**2)//4
    return [p,p+6*d]+[m*m*p+6*m*i*(d-2)+12*i*i for i in range(1,m)]


def naive(m):
    # Independent interior primality chances integrated with the same
    # conjectural density of parent pairs as the frozen forecast.
    x,w = np.polynomial.legendre.leggauss(128)
    t = (HI+LO+(HI-LO)*x)/2
    # Reference probabilities vary insignificantly with d, but integrate
    # each actual d separately to preserve the same input design.
    result = 0.
    for d,b,e in forecast():
        if b!=m:
            continue
        p = (t*t+3*(d-2)**2)/4
        weights = w/np.log(p)/np.log(p+6*d)
        value = weights.copy()
        for i in range(1,m):
            value *= 3/np.log(m*m*p+6*m*i*(d-2)+12*i*i)
        result += e[0]*value.sum()/weights.sum()
    return round(float(result),5)


def aggregate(records, hits, m):
    def get(d, name, i):
        return records[d,m][name+str(i)]
    def total(name, i, ds=DS):
        return sum(get(d,name,i) for d in ds)
    def count(d):
        return get(d,'prefix',m-1)
    counts = [total('prefix',i) for i in range(m)]
    assert counts[-1]==len([r for r in hits if r[1]==m])
    by13 = [sum(count(d) for d in DS if d%13==r) for r in range(13)]
    if m==7:
        assert all(by13[r]==0 for r in (2,6,7,11))
    for d in DS:
        r = records[d,m]
        assert count(d)==sum((d,m)==a[:2] for a in hits)
        assert r['prefix0']==r['pairs3'] and count(d)<=r['pairs9973']
        assert all(r['prefix'+str(i)]>=r['prefix'+str(i+1)] for i in range(6))
        assert r['pairs3']+r['other3']==sum((HI-a)//12-(LO-a)//12
            for a in range(12) if a%3 and (a-d)%(2 if d%2 else 4)==0)
        for name in ('pairs','other','other_hits'):
            v = [get(d,name,b) for b in SCREENS]
            assert v == sorted(v,reverse=True) and min(v)>=0
        if m==7 and d%13 in (2,6,7,11) or m==5 and d%7:
            assert r['pairs13']==r['other13']==0
    screens = []
    for b in SCREENS:
        eligible = [d for d in DS if get(d,'pairs',b)]
        # Match on d. Explicitly report any lack of support.
        overlap = [d for d in eligible if get(d,'other',b)]
        expected = sum(get(d,'pairs',b)*get(d,'other_hits',b)/get(d,'other',b)
                       for d in overlap)
        screens.append(dict(limit=b,parents=total('pairs',b),
                            controls=total('other',b),control_hits=total('other_hits',b),
                            matched_parents=total('pairs',b,overlap),
                            matched_hits=sum(count(d) for d in overlap),
                            matched_reference=round(expected,5)))
    return dict(scale=m,prefix=counts,full_by_d_mod13=by13,
                independent=naive(m),screens=screens)


def csv_data(header, rows):
    dest = io.StringIO()
    writer = csv.writer(dest, lineterminator='\n')
    writer.writerow(header)
    writer.writerows(rows)
    return dest.getvalue()


def build(records,hits):
    assert all(records[d,5]['prefix0']==records[d,7]['prefix0'] for d in DS)
    forecast_info = summary()
    assert forecast_info == json.loads((HERE/'forecast.json').read_text())
    stats = [aggregate(records,hits,m) for m in (7,5)]
    common = sorted(set((d,t) for d,m,t in hits if m==5) &
                    set((d,t) for d,m,t in hits if m==7))
    counts = csv_data(['d','m']+FIELDS, ([d,m,*r.values()] for (d,m),r in sorted(records.items())))
    examples = csv_data(['d','m','t','p','q']+['r'+str(i) for i in range(1,7)],
                        ([d,m,t,*norms(d,m,t),*(['']*(7-m))] for d,m,t in hits))
    obj = dict(scales=stats,both=common)
    return {'counts.csv':counts,'examples.csv':examples,
            'summary.json':json.dumps(obj,indent=2)+'\n'}


def compare(records,hits,write=False):
    for name,content in build(records,hits).items():
        file=HERE/name
        if write:
            file.write_text(content)
        else:
            assert file.read_text()==content, name


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Run without -O')
    parser=argparse.ArgumentParser()
    parser.add_argument('raw')
    parser.add_argument('--write',action='store_true')
    args=parser.parse_args()
    compare(*read(args.raw),write=args.write)
