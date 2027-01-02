"""How much of the formal truncation is visible at these input sizes?"""
from pathlib import Path
import sys
from audit import FORMS
from collections import Counter


def main():
    assert __debug__
    # For p*p<v, log(v/(p*p)) >= 1/v > 2e-20*log(v) on this range.
    ceiling=38000000**2
    assert ceiling<2**51 and 2*51*ceiling<10**20
    steps={}
    for row,w in zip(Path('stages.txt').read_text().splitlines(),
                     Path('witnesses.txt').read_text().splitlines(),strict=True):
        h=int(row.split()[0])
        c,d=map(int,w.split()[:2])
        assert h==c*c+3*d*d
        steps[h]=c,d
    full=Counter()
    stopped=Counter()
    squares=0
    with open(sys.argv[1]) as trace:
        for line in trace:
            h,a,*rest=map(int,line.split())
            if not rest:
                continue
            b,*ps=rest
            c,d=steps[h]
            flags=[]
            for (m,r),p in zip(FORMS,ps,strict=True):
                v=(m*a-3*r*d)**2+3*(m*b+r*c)**2
                assert 7<v<ceiling
                squares+=int(p*p==v)
                flags.append(bool(p and p*p!=v))
            full[h]+=not any(ps)
            stopped[h]+=not any(flags)
    print('square positions on retained rows',squares)
    for name,count in [('b=1/2-10^-20',stopped),('full',full)]:
        print(name,'rows pairs covered',sum(count.values()),
              sum(v*(v-1) for v in count.values()),sum(v>0 for v in count.values()))
    assert all(stopped[h]>=full[h] for h in steps)


if __name__=='__main__':
    main()
