"""Independent checks for the forward scan. Use --full to regenerate all rows."""
import argparse
import csv
import math
import os
from pathlib import Path
import subprocess
import tempfile
from sympy import isprime, primerange
from model import DS, LO, HI, SCREENS, forms, nu
from report import HERE, read, norms, FIELDS, compare


def reference(d,m,t):
    # Use the squared coordinates, separately from the C++ gap recurrence.
    return [((b*t)**2+3*(b*(d-2)+4*i)**2)//4 for b,i in forms(m,m-1)]


def check_examples(hits):
    for d,m,t in hits:
        assert LO<t<=HI and d in DS and m in (5,7)
        v = norms(d,m,t)
        assert reference(d,m,t)==v
        assert all(n%6==1 and isprime(n) for n in v)
        assert v==sorted(set(v))
        if m==5:
            assert t%7==d%7==0
        else:
            assert d%13 not in (2,6,7,11)
    print('Verified',len(hits),'complete examples with SymPy.')


def quick_check(raw):
    products = [math.prod(primerange(2,b+1)) for b in SCREENS]
    records, hits=read(raw)
    found = []
    for (d,m),r in records.items():
        a = [0]*25
        for t in range(LO+1,LO+2001):
            if (t*t+3*(d-2)**2)%24!=4:
                continue
            v=reference(d,m,t)
            pair=isprime(v[0]) and isprime(v[1])
            k=0
            while k<m-1 and isprime(v[2+k]):
                k+=1
            if pair:
                for j in range(k+1):
                    a[j]+=1
                if k==m-1:
                    found.append((d,m,t))
            product=math.prod(v)
            for j,screen in enumerate(products):
                if math.gcd(product,screen)!=1:
                    break
                a[(7 if pair else 13)+j]+=1
                if not pair and k==m-1:
                    a[19+j]+=1
        assert a==list(r.values()), (d,m,a,r)
    assert found==hits
    print('Direct check passed for 196 rows over first 2,000 parameters.')


def local():
    for m in (5,7):
        for l in primerange(5,50):
            for d in range(l):
                possible=set(range(l))
                for k in range(m):
                    terms=forms(m,k)
                    possible={t for t in possible if all(((b*t)**2+
                              3*(b*(d-2)+4*i)**2)%l for b,i in terms)}
                    assert len(possible)==l-nu(d,terms,l)
    print('Local factors through 47 verified.')


def archived():
    with (HERE/'counts.csv').open() as f:
        records={(int(r['d']),int(r['m'])):{k:int(r[k]) for k in FIELDS}
                 for r in csv.DictReader(f)}
    with (HERE/'examples.csv').open() as f:
        hits=[tuple(int(r[k]) for k in ('d','m','t')) for r in csv.DictReader(f)]
    assert len(records)==196 and hits==sorted(set(hits))
    check_examples(hits)
    compare(records,hits)
    print('Tables and fixed forecasts verified.')


def main():
    if not __debug__:
        raise RuntimeError('Run without -O')
    parser=argparse.ArgumentParser()
    parser.add_argument('--full',action='store_true')
    parser.add_argument('--quick-file',type=Path)
    parser.add_argument('--archive-only',action='store_true')
    args=parser.parse_args()
    local()
    if args.quick_file:
        quick_check(args.quick_file)
        return
    archived()
    if args.archive_only:
        return
    with tempfile.TemporaryDirectory() as tmp:
        exe=Path(tmp)/'scan'
        raw=Path(tmp)/'out'
        subprocess.run(['g++','-std=c++17','-O3','-fopenmp',str(HERE/'scan.cpp'),
                        '-o',str(exe)],check=True)
        for quick in ([True,False] if args.full else [True]):
            with raw.open('wb') as f:
                subprocess.run([str(exe)]+(['--quick'] if quick else []),
                    stdout=f,check=True,stderr=subprocess.DEVNULL if quick else None,
                    env={**os.environ,'OMP_NUM_THREADS':os.getenv('OMP_NUM_THREADS','6')})
            if quick:
                quick_check(raw)
            else:
                compare(*read(raw))
                print('Full regeneration verified.')


if __name__=='__main__':
    main()
