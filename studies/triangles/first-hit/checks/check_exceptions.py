"""Verify the exceptional prime patterns with integer arithmetic only."""
from collections import Counter
from math import prod
from pathlib import Path
import csv

if not __debug__:
    raise RuntimeError('Leave assertions enabled.')
HERE = Path(__file__).resolve().parent


def read_certificate():
    # Each row after the implicit base case 2 gives n, witness, and the full
    # list of prime factors of n-1 with multiplicity, proved on earlier rows.
    known = {2}
    records = {}
    for line in (HERE/'prime_certificate.txt').read_text('ascii').splitlines():
        n,w,*factors = map(int,line.split())
        assert n>2 and n not in known and 1<w<n
        assert set(factors)<=known and prod(factors)==n-1
        assert pow(w,n-1,n)==1
        assert all(pow(w,(n-1)//p,n)!=1 for p in set(factors))
        known.add(n)
        records[n]=factors
    return known,records


def positions(q):
    return [(1,1),(1,-1)] + [(5**i,r) for i in range(1,q+1) for r in (1,-1,3,-3)]


def values(c,d,a,b,q):
    h=c*c+3*d*d
    out={}
    for m,r in positions(q):
        n=(m*a-3*r*d)**2+3*(m*b+r*c)**2
        assert n==m*m*(a*a+3*b*b)+3*r*r*h+6*m*r*(b*c-a*d)
        out[m,r]=n
    return out


def cases():
    with (HERE/'exception_cases.csv').open() as f:
        for row in csv.DictReader(f):
            yield tuple(int(row[key]) for key in
                        ('h','c','d','a','repeated','earlier_a','earlier_b'))


def main():
    # Clear the denominators of the fourteen forms in the upper sieve.
    slopes=[189]+[3*abs(m-63*r)//abs(r) for m,r in positions(3) if (m,r)!=(125,1)]
    assert sorted(slopes)==[64,114,164,174,184,186,189,192,194,204,214,264,314,564]
    assert len(set(slopes))==14 and min(slopes)>0 and 2*max(slopes)<1200
    known,records=read_certificate()
    needed=set()
    scales=set()
    for h,c,d,a,repeated,u,v in cases():
        assert h not in scales and h==c*c+3*d*d and h%6==1 and c>0 and d==21*a>0
        scales.add(h)
        left=values(c,d,a,0,2)
        right=values(c,d,5*a,0,2)
        both=values(c,d,a,0,3)
        early=values(c,d,u,v,2)
        x,y=set(left.values()),set(right.values())
        assert len(x)==len(y)==len(set(early.values()))==10
        assert len(x&y)==7 and len(x|y)==13 and x|y==set(both.values())
        assert len(both)==14 and both[1,1]==both[125,1]==repeated
        assert repeated==(62*a)**2+3*c*c
        assert Counter(both.values())[repeated]==2
        assert set(left)|{(5*m,r) for m,r in right}==set(both)
        assert len(set(left)&{(5*m,r) for m,r in right})==6
        labels=x|y|set(early.values())
        assert 0<u and max(u,abs(v))<a and h not in labels and min(labels)>7
        assert {h}|labels<=known
        needed.update({h}|labels)
        print(f'h={h}  c={c}  d={d}  starts ({a},0), ({5*a},0)')
        print(f'10 + 10 primes with 7 in common, 13 distinct. Extra repeat {repeated}.')
        print(f'Earlier hit ({u},{v}) at radius {max(u,abs(v))}. No minimality claim.')
    assert len(scales)==2 and len(needed)==48
    # The certificate should contain only nodes used by a verified example.
    closure=set(needed)
    for n in reversed(records):
        if n in closure:
            closure.update(records[n])
    assert closure==known
    print(f'Certified {len(needed)} distinct primes in the examples. '
          f'{len(known)} total certificate nodes including 2.')


if __name__=='__main__':
    main()
