"""Replay the extension. Assert an explicit composite witness on each survivor."""
from collections import Counter
from hashlib import sha256
import argparse
import json
from math import gcd, isqrt, prod
import os
from pathlib import Path
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
OLD = 100_000_000
CAPS = (10**16, 22_500_000_000_000_000)
FORMS = [(1,-1),(1,1)] + [(5**r,k) for r in range(1,5) for k in (-3,-1,1,3)]


def value(d, t, index):
    a,k = FORMS[index]
    return ((a*t)**2+3*(a*d+2*k)**2)//4


def check_one(d,t,p0,p1):
    assert d >= 7 and t > 0 and d%7 == t%7 == 0
    assert (t*t+3*(d-2)**2)%24 == 4
    assert max(d,t)>OLD and p0<value(d,t,0)<=p1
    for i in range(18):
        n=value(d,t,i)
        if pow(2,n-1,n)!=1:
            return i
    raise AssertionError(f'Check all positions exactly at {d=} {t=}')


def summarize(path, log, p0, p1):
    # Use sorted integer tuples for a canonical digest, independent of thread order.
    with path.open() as src:
        rows=sorted(tuple(map(int,line.split())) for line in src)
    old=(-1,-1)
    digest=sha256()
    failures=Counter()
    for d,t,i in rows:
        assert old < (d,t)
        old=(d,t)
        assert i == check_one(d,t,p0,p1)
        failures[i]+=1
        digest.update(f'{d} {t} {i}\n'.encode('ascii'))
    rec=next(line for line in log.read_text().splitlines() if line.startswith('words='))
    counters={k:int(v) for k,v in (kv.split('=') for kv in rec.split()[:3])}
    assert counters['tested']==len(rows)
    return dict(p_exclusive=p0,p_inclusive=p1,d_end=isqrt(4*p1//3)+2,
                early=counters['early'],tested=len(rows),sha256=digest.hexdigest(),
                failed_at=[failures[i] for i in range(18)],
                longest=[list(row) for row in rows if row[2]==max(failures)])


def direct(d,p0,p1):
    # Independent enumeration for one complete row of the search in (d,t).
    # Use gcd rather than the split-prime masks, across all t residue classes
    # allowed by 2,3,7,13,19. All other small primes are tested by a primorial.
    primes=[p for p in range(2,998) if all(p%i for i in range(2,isqrt(p)+1))]
    wheel=4*3*7*13*19
    primorial=prod(primes)
    def admissible(t,modulus):
        return all(gcd(value(d,t,j),modulus)==1 for j in range(18))
    lo=max(OLD if d<=OLD else 0,isqrt(max(0,4*p0-3*(d-2)**2)))
    hi=isqrt(max(0,4*p1-3*(d-2)**2))
    out=[]
    for t in range(7,wheel,7):
        if (t*t+3*(d-2)**2)%24!=4 or not admissible(t,wheel):
            continue
        start=t+((lo-t)//wheel+1)*wheel
        for u in range(start,hi+1,wheel):
            if admissible(u,primorial):
                out.append((d,u,check_one(d,u,p0,p1)))
    return sorted(out)


def build(tmp):
    source=(HERE.parent/'search.cpp').read_text()
    (tmp/'wheel.hpp').write_text(source[:source.index('struct Scores')])
    subprocess.run(['g++','-std=c++17','-O3','-march=native','-fopenmp','-I',str(tmp),
                    str(HERE/'extend.cpp'),'-lgmp','-o',str(tmp/'extend')],check=True)


def execute(tmp,low,high,p0,p1):
    output,log=tmp/'pairs',tmp/'log'
    with output.open('w') as out,log.open('w') as err:
        subprocess.run([str(tmp/'extend'),str(low),str(high),str(p0),str(p1)],
                       stdout=out,stderr=err,check=True,
                       env={**os.environ,'OMP_NUM_THREADS':os.getenv('OMP_NUM_THREADS','4')})
    return output,log


def main():
    if not __debug__:
        raise RuntimeError('Use Python with assertions enabled')
    parser=argparse.ArgumentParser()
    parser.add_argument('--full',action='store_true')
    args=parser.parse_args()
    with tempfile.TemporaryDirectory() as tmp:
        tmp=Path(tmp)
        build(tmp)
        p0=0
        for n,p1 in enumerate(CAPS,1):
            info=json.loads((HERE/f'part{n}.json').read_text())
            high=isqrt(4*p1//3)+2
            assert high==info['d_end']
            assert p0==info['p_exclusive'] and p1==info['p_inclusive']
            assert info['tested']==sum(info['failed_at']) and len(info['failed_at'])==18
            for d,t,i in info['longest']:
                assert check_one(d,t,p0,p1)==i
            for d in ([546_049,100_000_117,108_114_370] if n==1 else [1_786_995,100_000_838,115_471_125]):
                assert d%7==0
                pairs,_=execute(tmp,d,d,p0,p1)
                records=sorted(tuple(map(int,row.split())) for row in pairs.read_text().splitlines())
                assert records and records==direct(d,p0,p1)
                print('Direct strip matched',d,p1,len(records),flush=True)
            if args.full:
                output,log=execute(tmp,7,high,p0,p1)
                assert summarize(output,log,p0,p1)==info
                print('Reproduced shell through',p1,flush=True)
            p0=p1


if __name__=='__main__':
    main()
