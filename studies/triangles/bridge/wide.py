"""Package the ten-prime starts and compare the two first-success radii."""
import json
from pathlib import Path
import sys
from statistics import median
from scipy.stats import rankdata
import numpy as np
from scales import HERE, OUT, values

source = HERE / "minima.txt"
target = HERE.parents[2] / "wider.js"


def summary(write):
    data = json.loads(OUT.read_text().strip().split('=',1)[1][:-1])
    small = {h:(a,b) for h,a,b in data['second']}
    results = [list(map(int,s.split())) for s in source.read_text().splitlines()]
    first,second,wide = [],[],[]
    assert len(results)==len(data['rows'])==610
    for (h,a,b,c,d),(p,e,f,counts,pair) in zip(results,data['rows']):
        assert (h,c,d)==(p,e,f) and a>0 and c*c+3*d*d==h
        r=max(a,abs(b))
        assert (r<=3360)==(h in small) and (h not in small or small[h]==(a,b))
        assert 0<max(map(abs,pair))<=r<=390866
        first.append(max(map(abs,pair)))
        second.append(r)
        wide.append([a,b])
        v = values(a,b,c,d)
        v.extend((25*a-3*k*d)**2+3*(25*b+k*c)**2 for k in (-3,-1,1,3))
        assert len(set([h]+v))==11 and min(v)>7 and max(v)<2**53
        assert v[6:]==[25*v[3]+5*j*(v[4]-v[3]-12*h)+12*h*j*j for j in range(1,5)]
    print('Median, maximum and last h')
    for arr in (first,second):
        print(median(arr),max(arr),results[arr.index(max(arr))][0])
    rho = float(np.corrcoef(rankdata(first),rankdata(second))[0,1])
    print('Spearman correlation with average ranks',rho)
    # Put the final two hits on separate slider stops.
    limits=[6720,13440,26880,53760,107520,215040,*sorted(second)[-2:]]
    assert all(a<b for a,b in zip(limits,limits[1:]))
    print([sum(v<=s for v in second) for s in limits])
    extras=[]
    for line in (HERE / 'deeper.txt').read_text().splitlines():
        h,a,b,c,d=map(int,line.split())
        assert h==c*c+3*d*d
        divisors={4051:[1447,73,103,19],7129:[79,None,None,163]}[h]
        rows=[[(m*a-3*k*d)**2+3*(m*b+k*c)**2 for k in ([-1,1] if m==1 else [-3,-1,1,3])]
              for m in (1,5,25,125,625)]
        assert len(set([h]+sum(rows,[])))==19
        assert all(not f or (1<f<n and n%f==0) for f,n in zip(divisors,rows[-1]))
        extras.append(dict(h=h,seed=[a,b,c,d],scalePrime=True,divisors=divisors,
                           rows=[list(map(str,row)) for row in rows]))
    assert [e['h'] for e in extras]==[4051,7129]
    js='const wideData='+json.dumps(dict(limits=limits,starts=wide,extras=extras),separators=(',',':'))+';\n'
    if write:
        target.write_text(js)
    assert target.read_text()==js
    print('All 610 wider examples match the web data and recurrence. Run verify.cpp for trial division.')


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions.')
    summary('--write' in sys.argv)
