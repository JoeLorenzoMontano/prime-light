"""Audit the four-round scan. Run with --full for the entire 100M square.

The two C++ programs use separate formulas, closed-form grid positions and
central recurrence. The Python checks below cover the small end, local
screens, summaries, and independent direct scans of narrow strips.
"""
import argparse
from collections import Counter
import hashlib
import json
from math import isqrt, prod, gcd
import os
from pathlib import Path
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
MAX = 100_000_000
TERMS = [(1,-1),(1,1)] + [(5**r,k) for r in range(1,5)
                          for k in (-3,-1,1,3)]


def values(d,t):
    return [((m*t)**2 + 3*(m*d+2*k)**2)//4 for m,k in TERMS]


def primes(L):
    return [p for p in range(2,L+1) if all(p%a for a in range(2,isqrt(p)+1))]


def tiny():
    # The sieve rejects a multiple of a prime, even when they coincide.
    # Check every possible candidate with smallest number <= 997 by
    # trial division, counting a failure only if the divisor is proper.
    small = primes(997)
    tested = 0
    for d in range(3,3+isqrt(4*997//3)):
        for t in range(1,1+isqrt(4*997)):
            u=t*t+3*(d-2)**2
            if u%24!=4 or u>4*997:
                continue
            assert any(n>p and n%p==0 for n in values(d,t) for p in small)
            tested+=1
    return tested


def count_residue(low,high,r,p):
    return (high-r)//p-(low-1-r)//p


def first_cuts(limit):
    # Necessity of d=t=0 mod 7 among all cases avoiding this prime.
    good = lambda p,d,t:all(((m*t)**2+3*(m*d+2*k)**2)%p for m,k in TERMS)
    assert [(d,t) for d in range(7) for t in range(7) if good(7,d,t)] == [(0,0)]
    # First three totals among the admissible progressions, including
    # small exceptions (which are checked separately above).
    simple = sum(count_residue(3,limit,d,4)*count_residue(1,limit,t,12)
                 for d in range(4) for t in range(12) if (t*t+3*(d-2)**2)%24==4)
    div7 = sum(count_residue(1,limit//7,d,4)*count_residue(1,limit//7,t,12)
                for d in range(4) for t in range(12) if (t*t+3*(d-2)**2)%24==4)
    # Wheel combines 2,3,7,13,19. Count the surviving parameter
    # pairs by grouping d mod 4*7*13*19, t mod 4*3*7*13*19.
    wheel=0
    ok={p:[[good(p,d,t) for t in range(p)] for d in range(p)] for p in [13,19]}
    for d in range(0,4*7*19*13,7):
        choices13,choices19 = ok[13][d%13],ok[19][d%19]
        n = count_residue(3,limit,d,4*7*13*19)
        wheel += n*sum(count_residue(1,limit,t,4*3*7*13*19)
                       for t in range(0,4*3*7*13*19,7)
                       if (t*t+3*(d-2)**2)%24==4 and
                       choices13[t%13] and choices19[t%19])
    return simple,div7,wheel


def summarize(path, log, limit):
    rows = sorted(tuple(map(int,s.split())) for s in Path(path).read_text().splitlines())
    assert len({r[:2] for r in rows}) == len(rows)
    assert all(3<=d<=limit and 1<=t<=limit and d%7==t%7==0 and
               (t*t+3*(d-2)**2)%24==4 for d,t,_ in rows)
    canonical = ''.join('%d %d %d\n'%r for r in rows).encode()
    prefix=lambda mask: (mask^(mask+1)).bit_length()-1
    def report(subset):
        counts = Counter(r[2].bit_count() for r in subset)
        trues = Counter(prefix(r[2]) for r in subset)
        def best(key):
            record=max(subset,key=lambda row:key(row[2]))
            return {'d':record[0],'t':record[1],'mask':record[2],'achieved':key(record[2])}
        return {'total':len(subset),'primes':[counts[i] for i in range(19)],
                'prefix':[trues[i] for i in range(19)],
                'best_count':best(int.bit_count),'best_prefix':best(prefix)}
    counts = next(row for row in Path(log).read_text().splitlines() if row.startswith('d=['))
    marks = {k:int(v) for k,v in (pair.split('=') for pair in counts.split()[2:5])}
    assert marks['survivors']==len(rows)
    simple,div7,wheel = first_cuts(limit)
    return dict(limit=limit,tiny_checked=tiny(),admissible=simple,
                necessary_mod7=div7,wheel=wheel,early_split=marks['candidates'],
                sha256=hashlib.sha256(canonical).hexdigest(),
                through997=report(rows),
                prime_parents=report([r for r in rows if r[2]&3==3]))


def direct(path,low,high,tmax):
    # Independent small-box test using the primorial and primality.
    from sympy import isprime
    all_primes = prod(primes(997))
    generated=[]
    for d in range(low,high+1,7):
        # For the short strip, enumerate every pair of multiples of 7.
        # At full width, first reject periodic divisors by direct gcd.
        span = 4*3*7*13*19 if tmax > 100_000 else tmax + 1
        for r in range(7,min(tmax+1,span),7):
            if (r*r+3*(d-2)**2)%24!=4:
                continue
            if span <= tmax and gcd(prod(values(d,r)),span)!=1:
                continue
            for t in range(r,tmax+1,span):
                v=values(d,t)
                if all(gcd(n,all_primes)==1 for n in v):
                    generated.append((d,t,sum(1<<j for j,n in enumerate(v) if isprime(n))))
    generated.sort()
    assert generated and generated == sorted(tuple(map(int,s.split())) for s in path.read_text().splitlines())
    print('Independent direct check passed',len(generated))


def main():
    if not __debug__:
        raise RuntimeError('Use Python without optimization')
    parser=argparse.ArgumentParser()
    parser.add_argument('--full',action='store_true')
    args=parser.parse_args()
    obj=json.loads((HERE/'hunt.json').read_text())
    assert obj['tiny_checked']==tiny()
    assert first_cuts(MAX)==(obj['admissible'],obj['necessary_mod7'],obj['wheel'])
    from sympy.ntheory.primetest import mr
    for group in ('through997','prime_parents'):
        for key in ('best_count','best_prefix'):
            record=obj[group][key]
            nums=values(record['d'],record['t'])
            assert len(nums)==len(set(nums))==18
            assert record['mask']==sum(1<<j for j,n in enumerate(nums)
                                       if mr(n, primes(37)))
    with tempfile.TemporaryDirectory() as tmp:
        tmp=Path(tmp)
        for name in ('search','check'):
            subprocess.run(['g++','-std=c++17','-O3','-march=native','-fopenmp',
                            str(HERE/(name+'.cpp')),'-lgmp','-o',str(tmp/name)],check=True)
        # The second strip covers all mask words and a survivor with 5 | t.
        tests=[(114_842,114_968,25_000), (100_884,100_884,MAX)]
        if args.full:
            tests.append((7,MAX,MAX))
        for low,high,tmax in tests:
            raw,log,masks = tmp/'raw',tmp/'log',tmp/'masks'
            with raw.open('wb') as out, log.open('wb') as err:
                subprocess.run([str(tmp/'search'),str(high),str(tmax),str(low)],
                               stdout=out,stderr=err,check=True,
                               env={**os.environ,'OMP_NUM_THREADS':os.getenv('OMP_NUM_THREADS','4')})
            with masks.open('wb') as out, raw.open('rb') as inp:
                subprocess.run([str(tmp/'check')],stdin=inp,stdout=out,check=True)
            if high==MAX:
                assert summarize(masks,log,MAX)==obj
                print('Full four-round search matched')
            else:
                direct(masks,low,high,tmax)


if __name__=='__main__':
    main()
