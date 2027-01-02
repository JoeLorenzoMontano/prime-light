"""Check the nine late false starts and the impact on every recorded first radius."""
from pathlib import Path
from collections import defaultdict
from sympy import factorint
from score import R, sample, values


def table(file):
    return {int(s[0]):list(map(int,s[1:])) for s in
            (line.split() for line in Path(file).read_text().splitlines()[1:])}


counts=table('counts.txt')
radii=table('radii.txt')
steps={h:(c,d) for h,c,d in sample()}
false=defaultdict(set)
for line in Path('late.txt').read_text().splitlines():
    h,a,b=map(int,line.split())
    assert 0<a<=R and abs(b)<=R and (a,b) not in false[h]
    ns=values(a,b,*steps[h])
    assert len(set(ns))==10 and h not in ns and min(ns)>7
    composite=[]
    for n in ns:
        factors=factorint(n)
        if factors=={n:1}:
            continue
        p=min(factors)
        assert p>997 and p**10000>n**4999 and p*p<=n
        composite.append((n,p,n//p))
    assert composite
    false[h].add((a,b))
    print(h,a,b,composite)

assert set(steps)==set(counts)==set(radii)
for line in Path('starts.txt').read_text().splitlines():
    h,k,*s=map(int,line.split())
    genuine=set(zip(s[9::2],s[10::2]))
    assert k==len(genuine)==counts[h][-1] and not false[h].intersection(genuine)
    for i,pts in [(-2,genuine|false[h]),(-1,genuine)]:
        assert len(pts)==counts[h][i]
        assert min((max(a,abs(b)) for a,b in pts),default=R+1)==radii[h][i]
print('Checked both final radii and counts on all',len(steps),'scales.')
