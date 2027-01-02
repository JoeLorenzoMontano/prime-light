"""Finite checks of the residual line, exceptional cofactor and scalar polynomial."""
from functools import cache
from pathlib import Path
from math import prod, gcd
import sys
from sympy import isprime

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'tones'))
from spacing import signed as coefficient

signed = cache(coefficient)

def eps(x):
    assert x%3
    return 1 if x%3==1 else -1

def lines(moduli):
    cases = 0
    exceptional = dict.fromkeys(moduli,0)
    for X in range(-20,21):
        if X%3 != 1:
            continue
        for Y in range(1,13):
            p=X*X+3*Y*Y
            if not isprime(p):
                continue
            for U in range(-8,9):
                for v in range(-8,9):
                    m=U*U+3*v*v
                    if m<=1 or m%6!=1 or gcd(p,m)>1:
                        continue
                    A=signed(m)-eps(U)*U
                    B=3*eps(U)*v
                    x=X*U-3*Y*v
                    D=signed(p*m)-2*eps(x)*x
                    assert D==2*(A*X+B*Y)
                    for ell in moduli:
                        if v%ell:
                            assert (D%ell==0)==(Y%ell==(-A*X*pow(B,-1,ell))%ell)
                        else:
                            exceptional[ell]+=1
                    cases+=1
    print('coprime product identities',cases)
    print('exceptional cofactor counts',exceptional)

def test_group(data,ell):
    coeffs=[tuple(v%ell for v in row) for row in data]
    assert all(c for c in coeffs)
    ident=any(not any(c) for c in coeffs)
    direct=sum(prod(sum(v*x**i for i,v in enumerate(c))%ell for c in coeffs)%ell==0
               for x in range(ell))
    assert (direct==ell) if ident else (direct<=(len(data[0])-1)*len(data) if data else direct==0)
    return int(ident), direct

def rows(c,d,R):
    h=c*c+3*d*d
    assert isprime(h)
    for a in range(7,R+1,7):
        for b in range(-R,R+1,7):
            ns=[]
            Ds=[]
            for m in (1,5,25):
                for r in ((-1,1) if m==1 else (-3,-1,1,3)):
                    x=m*a-3*r*d
                    z=m*b+r*c
                    n=x*x+3*z*z
                    if n>7 and n%6==1 and n!=h and n not in ns:
                        ns.append(n)
                        Ds.append(signed(n)-2*eps(x)*x)
                        if isprime(n):
                            assert Ds[-1]==0
            if len(ns)==10:
                yield Ds

if __name__=='__main__':
    assert __debug__
    moduli=(5,7,19,101)
    lines(moduli)
    for ell in moduli:
        assert test_group([],ell)==(0,0)
        assert test_group([[0]*10],ell)==(1,ell)
        assert test_group([[ell]*10],ell)==(1,ell)
    groups=[list(rows(c,d,21)) for c in range(1,9) for d in range(1,9) if isprime(c*c+3*d*d)]
    print('scales',len(groups),'rows',sum(map(len,groups)))
    print('modulus scales_with_zero_polynomial total_roots total_tests')
    for ell in moduli:
        ident,roots=zip(*(test_group(g,ell) for g in groups))
        print(ell,sum(ident),sum(roots),ell*len(groups))
