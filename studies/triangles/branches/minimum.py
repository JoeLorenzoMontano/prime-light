"""Verify bounds, exceptions and candidates for every three-step path.

Without arguments uses only the standard library and the checked-in numbers.
--strips also tests the C++ search against seven direct Python strips.
--full additionally reruns the full rectangle, checking all aggregates.
"""
from math import gcd, isqrt, prod
from pathlib import Path
import argparse
import json
import os
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
DMAX, TMAX = 10_300_000, 17_700_000
TARGET = 78_066_127_929_919
EXAMPLE = (2_733_367, 17_025_001)
WHEEL = 12*7*13*19
PRIMES = [n for n in range(2,998) if all(n%k for k in range(2,isqrt(n)+1))]
DIVISORS = prod(PRIMES)


def parents(d,t):
    u = t*t + 3*(d-2)**2
    assert u%24 == 4
    return u//4, u//4+6*d


def stretch(pair,m):
    p,q = pair
    return [m*m*p+m*i*(q-p-12)+12*i*i for i in range(1,m)]


def values(mode,d,t):
    # Start from endpoint values, independent of C++ projection offsets.
    pair = list(parents(d,t))
    first = stretch(pair, 5 if mode == 0 else 7)
    edge = 2 if mode == 0 else 3 if mode == 6 else mode
    second = stretch(first[edge-1:edge+1], 5 if mode in (0,6) else 7)
    if len(second)==6:
        return pair+first+second
    return pair+first+second+stretch(second[1:3],5)


def composite(n):
    # A failed Fermat test or a proper divisor certifies compositeness.
    return any(1<gcd(n,a)<n or (n%a and pow(a,n-1,n)!=1)
               for a in (2,3,5,7,11,13,17,19,23,29,31,37,41))


def small():
    # d=2 gives a square. At d=1, 555 is blocked by 7. All other
    # prefixes are blocked by 13, apart from small equality exceptions.
    # t=12*j+1 runs through all residues at both primes and is admissible.
    for mode in range(7):
        p = 7 if mode==0 else 13
        assert all(any(n%p==0 for n in values(mode,1,12*j+1)) for j in range(p))
    checked=0
    for d in range(1,3+isqrt(4*997//3)):
        for t in range(1,isqrt(4*997)+1):
            u=t*t+3*(d-2)**2
            if u%24!=4 or not 7<u//4<=997:
                continue
            checked+=1
            for mode in range(7):
                assert any(composite(n) for n in values(mode,d,t)), (mode,d,t)
    print('Small parameters checked for all prefixes',checked)


def verify(records):
    assert 2+isqrt(4*TARGET//3)<=DMAX and isqrt(4*TARGET)<=TMAX
    assert parents(*EXAMPLE)==(TARGET,78_066_144_330_121)
    assert len(records)==7 and records[6]['candidates']==[]
    assert records[0]['candidates']==[list(EXAMPLE)]
    sys.path.insert(0,str(HERE.parent/'center'))
    import verify_paths
    assert set(values(0,*EXAMPLE))<=verify_paths.prove(verify_paths.FIVE)
    assert all(composite(n) for n in stretch(values(0,*EXAMPLE)[-3:-1],5))
    attempts=0
    for mode in range(1,6):
        for d,t in records[mode]['candidates']:
            nums=values(mode,d,t)
            assert len(nums)==14 and all(n>997 and pow(2,n-1,n)==1 for n in nums)
            for j in range(5):
                for m in (5,7):
                    row=stretch(nums[-6+j:][:2],m)
                    assert any(composite(n) for n in row),(mode,d,t,j,m)
                    attempts+=1
    assert attempts==50
    print('Three-five certificate verified. All 50 continuations of the 77 candidates fail.')


def parse(s):
    lines=s.splitlines()
    assert lines[-1].startswith('summary ')
    c,a,b,n=map(int,lines[-1].split()[1:])
    candidates=sorted([list(map(int,row.split()[1:])) for row in lines[:-1]])
    assert n==len(candidates)
    return dict(surviving=c,sum_d=a,sum_t=b,candidates=candidates)


def strip(mode,d):
    # Use direct row values and gcds only. First filter one period of the
    # small divisors, then independently check every t in each surviving class.
    candidates=[]
    c=a=b=0
    for r in range(1,WHEEL):
        if (r*r+3*(d-2)**2)%24!=4 or gcd(prod(values(mode,d,r)),WHEEL)!=1:
            continue
        for t in range(r,TMAX+1,WHEEL):
            nums=values(mode,d,t)
            if nums[0]<=997 or gcd(prod(nums),DIVISORS)!=1:
                continue
            c+=1
            a+=d
            b+=t
            if all(pow(2,n-1,n)==1 for n in nums):
                candidates.append([d,t])
    return dict(surviving=c,sum_d=a,sum_t=b,candidates=sorted(candidates))


def run_checks(records,full):
    with tempfile.TemporaryDirectory() as tmp:
        exe=Path(tmp)/'paths'
        subprocess.run(['g++','-O3','-std=c++17','-march=native','-fopenmp',
                        str(HERE/'paths.cpp'),'-lgmp','-o',str(exe)],check=True)
        def run(mode,lo,hi):
            return parse(subprocess.check_output(
                [str(exe),str(mode),str(hi),str(TMAX),str(lo)],text=True,
                env={**os.environ,'OMP_NUM_THREADS':os.getenv('OMP_NUM_THREADS','4')}))
        for mode,d in enumerate([EXAMPLE[0], 3, 5482602, 2654114, 8, 4438777, 13]):
            expected=strip(mode,d)
            assert expected['surviving'] and run(mode,d,d)==expected
            print('Direct strip',mode,d,expected['surviving'])
        if full:
            for mode in range(7):
                assert run(mode,3,DMAX)==records[mode], mode
            print('All seven complete search summaries matched.')


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Run with assertions enabled')
    parser=argparse.ArgumentParser()
    parser.add_argument('--strips',action='store_true')
    parser.add_argument('--full',action='store_true')
    args=parser.parse_args()
    records=json.loads((HERE/'paths.json').read_text())
    small()
    verify(records)
    if args.strips or args.full:
        run_checks(records,args.full)
