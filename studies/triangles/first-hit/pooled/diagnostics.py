"""Secondary finite checks, including an exploratory symmetric tail bound."""
from math import comb
from pathlib import Path
from sys import argv, path


def mesh_check(trace):
    path.insert(0,str(Path('..').resolve()/'survival'))
    from mesh import extract
    data = extract(trace,Path('.'))
    stop = early = 0
    for (h,rows),line in zip(data.items(),open('marks.txt'),strict=True):
        flags = sorted(len(row) for row in rows if not row or row[0]>480)
        assert [h]+flags==list(map(int,line.split()))
        for row in rows:
            if row and row[0]>480:
                early += 1
                if len(row)>1:
                    stop += 1
    print('512-bin check matched all fixed-screen counts and marks')
    print('false rows, multiple flagged positions',early,stop)


def tail():
    # Uniform upper bound for an even sample under coverage <= 1/2.
    # See README for the proof by a hypergeometric mass ratio.
    rows = [list(map(int,s.split()))[1:] for s in open('marks.txt')]
    n = len(rows)
    u = [len(ds)-sum(ds) for ds in rows]
    numerator = sum(v*(7-v) for v in u)
    k = -(-numerator//12)
    assert (n,k)==(512,286)
    total = 2**n
    count = sum(comb(n,i) for i in range(k,n+1))
    assert 100*count<total
    print('exploratory binomial upper tail at',k,'of',n)
    print('numerator',count)
    print('denominator',total)
    print(f'bound {count/total:.12f}')


if __name__=='__main__':
    assert __debug__
    if len(argv)>1:
        mesh_check(argv[1])
    else:
        tail()
