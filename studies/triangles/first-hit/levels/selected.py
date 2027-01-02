"""Post-search bounds from the first three factorial sums of a selected row."""
from audit import load, select, RES, N
from math import comb
from sys import argv


def main():
    assert __debug__
    for d in range(11):
        upper=d-comb(d,2)+comb(d,3)
        assert upper==int(d>0)+(comb(d-1,3) if d else 0)
    data=load(argv[1])
    candidates=[select(rows)[2] for rows in data.values()]
    sizes=[sum(t<=RES for t in row[2]) for row in candidates if row is not None]
    a,b,c=(sum(comb(d,k) for d in sizes) for k in (1,2,3))
    missing=N-len(sizes)
    true_count=sizes.count(0)
    full=sum(any(min(row[2])>RES for row in rows) for rows in data.values())
    print('missing singles pairs triples',missing,a,b,c)
    print('selected actual true, covered',true_count,full)
    for name,loss in [('linear',a),('quadratic',a-b/5),('cubic',a-b+c)]:
        floor=N-missing-loss
        assert floor<=true_count<=full
        print(name,'coverage floor',floor,'of',N, f'{floor/N:.8f}')
    assert 5*a-b>=5*(len(sizes)-true_count)
    print('cubic excess',a-b+c-(len(sizes)-true_count))


if __name__=='__main__':
    main()
