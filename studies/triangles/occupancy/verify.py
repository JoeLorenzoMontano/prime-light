"""Local checks for the prime-occupancy study. No network or project writes."""
import argparse
import csv
import json
import math
import os
from pathlib import Path
import subprocess
import tempfile
import numpy as np
from sympy import isprime
from model import WINDOWS,GAPS,primes,linear,roots,forecast
from report import BASE,norm,MOD42,validate


def check_models():
    # Brute force over residue classes, independent of the character formula.
    for l in primes(127)[2:].tolist():
        for g in GAPS:
            possible=set(range(l))
            for k in range(1,8):
                possible={s for s in possible if (s*s+3*(g-2+4*(k-1))**2)%l}
                assert len(possible)==l-roots(g,k,l)
                if l==7 and k==6:
                    assert possible==({0} if g%7==6 else set())
                if k<=3:
                    offsets=[0,6*g,12*(g+2)][:k]
                    count=sum(any((p+i)%l==0 for i in offsets) for p in range(l))
                    assert count==linear(g,k,l)
    for r,fn in [(3,roots),(5/4,linear)]:
        for l in primes(300)[2:].tolist():
            cond=lambda g:(l-fn(g,3,l))/(l-fn(g,2,l))
            assert math.isclose(cond(3)/cond(6),r if l==7 else 1.)
    summary=json.loads((BASE/'summary.json').read_text())
    for z,rec in zip(forecast(),summary,strict=True):
        assert all(z[name]==rec[name] for name in z)
    print('Residue counts, contrast and frozen model verified.')


def inspect(g,s):
    p=norm(s,g,0)
    values=[norm(s,g,j) for j in range(6)]
    assert all(v%6==1 for v in values)
    assert isprime(p) and isprime(values[1])
    k=next((i for i,n in enumerate(values) if not isprime(n)),6)
    t=1
    while t<k and not any(isprime(n) for n in range(values[t-1]+6,values[t],6)):
        t+=1
    return k,t


def check_examples():
    rows=list(csv.DictReader((BASE/'sixes.csv').read_text().splitlines()))
    assert len(rows)==74
    for row in rows:
        g,s=int(row['g']),int(row['s'])
        values=[int(row['p'+str(i)]) for i in range(6)]
        assert values==[norm(s,g,i) for i in range(6)] and [x%42 for x in values]==MOD42
        assert inspect(g,s)==(6,int(row['adjacent']))
        assert g%7==6 and s%7==0
    print('All 74 six-prime lines checked independently with SymPy.')


def cross_check(table):
    a=np.fromfile(table,dtype=np.int64,sep=' ').reshape(-1,4)
    g,s,k,t=a.T
    rng=np.random.default_rng(20270101)
    # Check selected positive records, including every five-point consecutive run.
    check=np.union1d(rng.choice(len(a),2400,replace=False),np.flatnonzero(t>=5))
    for i in check:
        assert inspect(int(g[i]),int(s[i]))==(k[i],t[i])
    # Also search for omitted records. Use fresh s values rather than starts
    # supplied by the enumerator, and check the full inclusion decision.
    for d in GAPS:
        idx=s[np.searchsorted(g,d):np.searchsorted(g,d,side='right')]
        assert np.all(idx[:-1]<idx[1:])
        for lo,hi in zip(WINDOWS,WINDOWS[1:]):
            for u in rng.integers(math.isqrt(4*lo)+1,math.isqrt(4*hi),size=80).tolist():
                u+=((1-u)%2 if d%2 else (d-u)%4)
                if u%3==0:
                    continue
                i=np.searchsorted(idx,u)
                hit=i<len(idx) and idx[i]==u
                assert hit==(isprime(norm(u,d,0)) and isprime(norm(u,d,1)))
    print('Independent sampled inclusion, primality and adjacency checks passed.')


def main():
    if not __debug__:
        raise RuntimeError('Run without -O')
    parser=argparse.ArgumentParser()
    parser.add_argument('--full',action='store_true')
    parser.add_argument('--table',type=Path,help='Reuse a full raw enumeration')
    args=parser.parse_args()
    check_models()
    check_examples()
    with tempfile.TemporaryDirectory() as tmp:
        path=Path(tmp)/'rows'
        if args.table:
            path=args.table
        else:
            exe=Path(tmp)/'enumerate'
            subprocess.run(['g++','-std=c++17','-O3','-fopenmp',str(BASE/'enumerate.cpp'),'-o',str(exe)],check=True)
            with path.open('wb') as out:
                subprocess.run([str(exe)]+([] if args.full else ['--quick']),stdout=out,check=True,
                               env={**os.environ,'OMP_NUM_THREADS':os.getenv('OMP_NUM_THREADS','6')})
        quick=not(args.full or args.table)
        validate(path,quick=quick)
        if not quick:
            cross_check(path)


if __name__=='__main__':
    main()
