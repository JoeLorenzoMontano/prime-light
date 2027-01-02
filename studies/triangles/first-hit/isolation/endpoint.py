"""Score the exploratory endpoint trace, verify all factorizations independently."""
from fractions import Fraction
from multiprocessing import Pool
from pathlib import Path
import sys

from sympy import isprime
from score import values
from plan import sample, R

exponents = [Fraction(s) for s in
             ('1/3', '0.4', '0.45', '0.475', '0.49', '0.495', '0.499', '0.4999', '0.5')]


def check(job):
    h,c,d,rows,witnesses,expected,verify = job
    passed = [0]*len(exponents)
    first = [R+1]*len(exponents)
    true = set()
    checked = 0
    seen = set()
    for a,b,*factors in rows:
        assert 0<a<=R and abs(b)<=R and (a,b) not in seen
        seen.add((a,b))
        ns = values(a,b,c,d)
        assert len(factors)==len(ns)==len(set(ns))==10 and min(ns)>7 and h not in ns
        pairs = []
        for n,p in zip(ns,factors):
            if p:
                assert p>997 and n%p==0 and p*p<=n and p**3>n
                if verify:
                    assert isprime(p) and isprime(n//p)
                pairs.append((p,n))
            elif verify:
                assert isprime(n)
        checked += len(pairs)
        if not pairs:
            true.add((a,b))
        for j,e in enumerate(exponents):
            if any(pow(p,e.denominator)<=pow(n,e.numerator) for p,n in pairs):
                break
            passed[j] += 1
            first[j] = min(first[j], max(a,abs(b)))
    assert true==witnesses and passed[-1]==len(true)
    assert len(rows)<=expected
    return (h,checked,*passed), (h,*first)


def main(trace,verify):
    design=sample()
    records = {h:[] for h,_,_ in design}
    expected = {}
    with open(trace) as f:
        for line in f:
            h,*fields=map(int,line.split())
            if len(fields)==1:
                assert h not in expected
                expected[h]=fields[0]
            else:
                assert len(fields)==12
                records[h].append(fields)
    starts={}
    for line in Path('starts.txt').read_text().splitlines():
        h,k,*s=map(int,line.split())
        assert expected[h]==s[6] and len(s)==9+2*k
        starts[h]=set(zip(s[9::2],s[10::2]))
    assert len(expected)==len(starts)==len(design)
    jobs=[(h,c,d,records[h],starts[h],expected[h],verify) for h,c,d in design]
    with Pool(7) as pool:
        result, radii = zip(*pool.map(check,jobs,chunksize=4))
    print("Input through 997",sum(expected.values()))
    print("Semiprime readings",sum(x[1] for x in result))
    print("All factors and prime labels rechecked with SymPy",verify)
    print('beta starts covered extra_starts extra_scales wrong_first wrong_among_true_covered')
    for j,e in enumerate(exponents):
        n=sum(x[j+2] for x in result)
        covered=sum(bool(x[j+2]) for x in result)
        print(str(e),n,covered,n-sum(x[-1] for x in result),
              covered-sum(bool(x[-1]) for x in result),
              sum(r[j+1]!=r[-1] for r in radii),
              sum(r[j+1]!=r[-1] and r[-1]<=R for r in radii))
    for r in radii:
        if r[-2]!=r[-1]:
            print('Disagreement at 0.4999',r[0],r[-2],r[-1])
    with open('radii.txt','w') as f:
        print('h',*map(str,exponents),file=f)
        for row in radii:
            print(*row,file=f)
    with open('counts.txt','w') as f:
        print('h semiprime_readings',*map(str,exponents),file=f)
        for row in result:
            print(*row,file=f)


if __name__=='__main__':
    main(sys.argv[1],'--quick' not in sys.argv[2:])
