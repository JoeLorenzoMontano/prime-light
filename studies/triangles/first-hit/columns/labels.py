"""Check the factor labels for all retained positions independently."""
from multiprocessing import Pool
from os import getenv
import sys
from sympy import isprime
from extract import values
from plan import sample


def chunks(stream):
    buf=[]
    for line in stream:
        if len(line.split())==2:
            continue
        buf.append(line)
        if len(buf)==2048:
            yield buf
            buf=[]
    if buf:
        yield buf


def init(steps):
    global geometry
    geometry={h:(c,d) for h,c,d in steps}


def check(lines):
    primes=split=other=0
    for line in lines:
        h,a,b,*ps=map(int,line.split())
        assert len(ps)==10
        for n,p in zip(values(h,*geometry[h],a,b),ps):
            if p:
                q,r=divmod(n,p)
                assert r==0 and 997<p<=q and p**3>n and isprime(p) and isprime(q)
                if p==q and p%6==1:
                    split+=1
                else:
                    other+=1
            else:
                assert isprime(n)
                primes+=1
    return len(lines),primes,split,other


if __name__=='__main__':
    assert __debug__
    with Pool(int(getenv("JOBS","4")),init,(sample(),)) as pool,open(sys.argv[1]) as f:
        rows,primes,split,other=map(sum,zip(*pool.imap(check,chunks(f))))
    assert 10*rows==primes+split+other
    print("rows positions primes extra_parity_squares other_composites")
    print(rows,10*rows,primes,split,other)
