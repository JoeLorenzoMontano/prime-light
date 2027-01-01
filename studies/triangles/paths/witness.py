"""Exact small verifier for positive examples. Export the site data with --write."""
import argparse
import csv
import json
from pathlib import Path
from math import gcd,isqrt
import sys
from total import total

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'branches/four/extension'))
import certificate

# (a, b, c, d) gives midpoint a+bδ, half-step δ(c+dδ), δ²=-3.
SEEDS=[(343,679,7111,5640),(133,21,40832,4639),(77,301,4031,46058)]
SHORT=(27256565,54057185,1,0)
FACTORS=[121908931,275449,2017,9811]


def prime(n):
    return n>=2 and all(n%p for p in range(2,isqrt(n)+1))


def check(seed):
    a,b,c,d=seed
    h=c*c+3*d*d
    assert gcd(3*d,c)==1 and (c-d)%2
    x,y=a+3*d,b-c
    u,v=-6*d,2*c
    rows=[]
    for r in range(5):
        current=[(x+i*u)**2+3*(y+i*v)**2 for i in range(2 if r==0 else 4)]
        direct=[(5**r*a-3*k*d)**2+3*(5**r*b+k*c)**2
                for k in ([-1,1] if not r else [-3,-1,1,3])]
        assert direct==current
        if r:
            p,q=rows[-1][(0 if r==1 else 1):][:2]
            assert current==[25*p+5*i*(q-p-12*h)+12*h*i*i for i in range(1,5)]
        rows.append(current)
        if r:
            x+=u
            y+=v
        x,y=5*x+u,5*y+v
    flat=sum(rows,[])
    assert len(set(flat))==18 and all(n>7 and n%6==1 for n in flat)
    if seed==SHORT:
        assert rows[0]==[9509457761628793,9509458410315013]
        for n in flat[:14]:
            certificate.verify(n)
        assert all(1<f<n and n%f==0 for f,n in zip(FACTORS,flat[14:]))
    else:
        assert all(prime(n) for n in flat)
    if seed==SEEDS[0]:
        assert h==145995121 and prime(h) and h not in flat
    return dict(seed=seed,h=h,scalePrime=prime(h),rows=[[str(n) for n in row] for row in rows],
                divisors=FACTORS if seed==SHORT else [])


def export(write):
    out=HERE.parents[2]/'path-data.js'
    # Compare the independent C++ enumeration with the separate window counts and formula.
    counts=[1,5,25,81,179,333,543,827,1129,1499,1825,2025,2117,2025,1835,1593,1323,1083,923,
            811,707,647,609,563,531,479,379,325,259,205,165,125,105,83,67,47,45,43,35,35,35]
    with (HERE/'counts.csv').open() as f:
        direct=[tuple(map(int,row)) for row in list(csv.reader(f))[1:]]
    assert [n for n,_,_ in direct]==list(range(1,307))
    assert counts==[v for _,v,_ in direct[:41]]
    assert all(total(n)==a and v==(27,25,23)[(n-1)%3] for n,v,a in direct[118:])
    seeds=[check(s) for s in SEEDS+[SHORT]]
    js='const pathData='+json.dumps(dict(examples=seeds,counts=[r[1:] for r in direct]),separators=(',',':'))+';\n'
    if write:
        out.write_text(js)
    assert out.read_text()==js
    print('Three primitive 18-prime witnesses, the short-edge near miss and the route counts verified.')


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    cli=argparse.ArgumentParser()
    cli.add_argument('--write',action='store_true')
    export(cli.parse_args().write)
