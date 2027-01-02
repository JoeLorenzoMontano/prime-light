"""Verify three full rounds by two formulas. Examine (without requiring) round four."""
from collections import Counter
from pathlib import Path
from sympy import isprime
from check_data import read_rows

HERE=Path(__file__).resolve().parent
def check(row,depth):
    h,a,b,c,d=row
    if min(a,c,d)<1 or not(7<h<=50000 and h%6==1 and isprime(h) and c*c+3*d*d==h):
        raise ValueError(row)
    if not 3360<max(a,abs(b))<=(215040 if depth==2 else 663936):
        raise ValueError('radius')
    def val(m,k):
        return (m*a-3*k*d)**2+3*(m*b+k*c)**2
    values=[val(1,-1),val(1,1)]
    p,q=values
    for i in range(1,depth+1):
        direct=[val(5**i,k) for k in (-3,-1,1,3)]
        via=[5*(5-j)*p+5*j*q-12*h*j*(5-j) for j in (1,2,3,4)]
        if direct!=via: raise ValueError('Recurrence')
        p,q=via[1:3]
        values+=direct
    if len(set([h]+values))!=3+4*depth or not all(7<n<2**64 and isprime(n) for n in values):
        raise ValueError(('bad readings',row,values))
    return values

def main():
    rows=read_rows(HERE/'third.txt')
    if rows!=sorted(set(rows)): raise ValueError('duplicate or unordered')
    last=Counter()
    for row in rows:
        h,a,b,c,d=row
        values=check(row,3)
        extra=[(625*a-3*k*d)**2+3*(625*b+k*c)**2 for k in (-3,-1,1,3)]
        if max(extra)>=2**64: raise ValueError('outside definitive range')
        num=len({n for n in extra if isprime(n) and n>7}-set([h]+values))
        last[num]+=1
        print(f'h={h} R={max(a,abs(b))} additional distinct primes at round four={num}')
    for lo,hi in [(7,10000),(10000,50000)]:
        for cap in (331968,663936):
            scales=[h for h,a,b,c,d in rows if lo<h<=hi and max(a,abs(b))<=cap]
            print(lo,hi,cap,len(scales),'hits',len(set(scales)),'scales')
    print('Fourth row extra primes, frequency:',sorted(last.items()))
    print('PASS: all',len(rows),'rows checked by the norm and recurrence, with 14 primes per row.')
if __name__=='__main__': main()
