"""Validate positives, recount whole norm groups, and score the fixed design."""
import hashlib
import math
from pathlib import Path

import numpy as np
from sympy import isprime, primerange
from plan import J, R, SIZE, sample, rates

cut = (19, 151, 997)
products = [math.prod(primerange(y+1)) for y in cut]
primes = set(primerange(998))
forms = [(1,-1),(1,1)] + [(m,r) for m in (5,25) for r in (-3,-1,1,3)]
axis = np.arange(R//7+1, dtype=np.int64)
triple = 3*axis**2


def values(a,b,c,d):
    # Use q and the cross term, instead of the scanner's two squares.
    q, h, w = a*a + 3*b*b, c*c + 3*d*d, b*c-a*d
    return [m*m*q+3*r*r*h+6*m*r*w for m,r in forms]


def group(a,b,c,d):
    assert 0<a<=R and abs(b)<=R and a%7==b%7==0
    h = c*c + 3*d*d
    nums = values(a,b,c,d)
    assert min(nums)>7 and max(nums)<2**64 and len(set(nums))==10 and h not in nums
    assert all(isprime(n) for n in nums)
    # Every survivor must have both coordinates divisible by 7.
    q = (a*a+3*b*b)//49
    left = q-triple
    x = np.sqrt(left.clip(min=0)).astype(np.int64)
    indices = np.flatnonzero((x*x==left) & (x>0) & (x<=R//7))
    counts = [0]*3
    for j in indices:
        for bb in {7*int(j), -7*int(j)}:
            ns = values(7*int(x[j]),bb,c,d)
            if len(set(ns))<10 or h in ns or min(ns)<=7:
                continue
            product = math.prod(n for n in ns if n not in primes)
            for i,m in enumerate(products):
                counts[i] += math.gcd(product,m)==1
    assert counts[0]>=counts[1]>=counts[2]>=1
    return counts


def main():
    rows = sample()
    jobs = ''.join(f'{J} {h} {c} {d} {int(i<64)} 0 {R}\n' for i,(h,c,d) in enumerate(rows))
    assert hashlib.sha256(jobs.encode()).hexdigest() == '14c615c323fb63c17d7fad11a072a47668969d994e035fdbbf9982023e26a1fb'
    data = {}
    for line in Path('starts.txt').read_text().splitlines():
        h,k,*rest = map(int,line.split())
        assert h not in data and len(rest)==9+2*k
        pts = set(zip(rest[9::2],rest[10::2]))
        assert len(pts)==k
        data[h] = (pts,np.array(rest[:9],dtype=np.int64).reshape(3,3))
    assert len(data)==len(rows)==SIZE
    audit = []
    first_labels = []
    all_readings = []
    stats = []
    for i,(h,c,d) in enumerate(rows):
        pts,arr = data[h]
        k = len(pts)
        for a,b in sorted(pts):
            all_readings.extend(values(a,b,c,d))
        if pts:
            a,b=min(pts)
            first_labels.extend([h,*values(a,b,c,d)])
        other = np.array([group(a,b,c,d) for a,b in sorted(pts)],dtype=np.int64).reshape(-1,3)
        unique = (other==1).sum(axis=0)
        for j,y in enumerate(cut):
            n,s,r = arr[j]
            if j==0 and i>=64:
                assert n==s==r==0
                continue
            assert 0<=r==unique[j]<=s<=n and k-r<=n-s
            if i<4:
                audit.append([h,y,n,s,k,r])
        assert arr[1,0]>=arr[2,0]>=k
        stats.append([k,*arr.flatten(),*unique])
    assert np.array_equal(audit,np.loadtxt('direct.txt',dtype=np.int64,skiprows=1))
    print('Checked job digest, all positive witnesses, all their norm groups and 12 independent rows.')
    total = np.array(stats,dtype=np.int64)
    print('scales cutoff survivors single hits single_hits single_pct single_per_million shared_per_million')
    for m in (64,SIZE):
        sums=total[:m].sum(axis=0)
        k=sums[0]
        for j,y in enumerate(cut):
            if m>64 and j==0:
                continue
            n,s,r=sums[1+3*j:4+3*j]
            print(m,y,n,s,k,r,f'{100*s/n:.6f}',f'{1e6*r/s:.6f}',f'{1e6*(k-r)/(n-s):.6f}')
    print('Retrospective single hits on all scales at 19, 151, 997:',*total[:,10:].sum(axis=0))
    print('scales metric observed expected model_sd difference_in_sd')
    lam=rates(rows,R,0,64)
    p=-np.expm1(-lam)
    for name,o,e,sd in [('starts',total[:,0].sum(),lam.sum(),np.sqrt(lam.sum())),
                        ('covered',(total[:,0]>0).sum(),p.sum(),np.sqrt((p*(1-p)).sum()))]:
        print(SIZE,name,o,f'{e:.6f}',f'{sd:.6f}',f'{(o-e)/sd:.6f}')
    print('Distinct reading primes among all hits:',len(set(all_readings)),'of',len(all_readings))
    print('Distinct labels, one witness per covered scale:',len(set(first_labels)),'of',len(first_labels))
    print('hits per scale, starting at zero:',*np.bincount(total[:,0]))


if __name__=='__main__':
    main()
