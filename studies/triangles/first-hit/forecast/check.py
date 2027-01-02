"""Independent arithmetic of the stage counts, thresholds, witnesses and flags."""
from math import log,ceil
from pathlib import Path
from collections import defaultdict
import sys


def check(trace,jobs):
    positions = [(1,-1),(1,1),(5,-3),(5,-1),(5,1),(5,3),
                 (25,-3),(25,-1),(25,1),(25,3)]
    info = {h:(c,d) for _,h,c,d,_,_,_ in
            (map(int,line.split()) for line in Path(jobs).read_text().splitlines())}
    data = {h:[0]*9 for h in info}
    hits = defaultdict(set)
    flags = [[i]+[0]*10 for i in range(1,9)]
    small = 0
    with open(trace) as f:
        for line in f:
            s = list(map(int,line.split()))
            if len(s)==2:
                continue
            h,a,b,*ps = s
            c,d = info[h]
            u,w = a*a+3*b*b,b*c-a*d
            marks = []
            tiny = False
            for p,(m,r) in zip(ps,positions,strict=True):
                v = m*m*u+3*r*r*h+6*m*r*w
                tiny |= v<997**3
                if not p:
                    marks.append(9)
                    continue
                q = max(1,min(8,ceil(48*log(p)/log(v))-16))
                assert v**(15+q)<p**48<=v**(16+q)
                marks.append(q)
            small += tiny
            first = min(marks)
            for j in range(first):
                data[h][j] += 1
            if first==9:
                hits[h].add((a,b))
            else:
                for j,k in enumerate(marks,1):
                    flags[first-1][j] += first==k
    for h,line,wit in zip(info,open('stages.txt'),open('witnesses.txt'),strict=True):
        assert [h]+data[h]==list(map(int,line.split()))
        c,d,*coords = map(int,wit.split())
        assert info[h]==(c,d)
        assert hits[h]==set(zip(coords[::2],coords[1::2],strict=True))
    assert flags==[list(map(int,row.split())) for row in open('flags.txt')]
    assert small==int(Path('small.txt').read_text().split()[1])
    print('Independent expansion matched the nine counts per scale, all flags and complete rows.')


if __name__=='__main__':
    assert __debug__
    check(*sys.argv[1:])
