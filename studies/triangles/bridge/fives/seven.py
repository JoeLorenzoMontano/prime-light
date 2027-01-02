"""Exhaust the exceptional scale through the recorded successful radius.
Both signed b coordinates, positive a. Uses necessary filters from SevenFilter.lean.
"""
from math import isqrt
from functools import lru_cache

def prime(n):
    if n<=7 or n%2==0:
        return False
    return all(n%k for k in range(3,isqrt(n)+1,2))

@lru_cache(None)
def valid(n):
    return prime(n)

def main():
    hits=[]
    for a in range(1,1341):
        if a%3==0: continue
        for b in range(-1340+a%2,1341,2):
            if b%7==0 or (a+2*b)%7: continue
            seen={7}
            for m,r in [(1,-1),(1,1)]+[(m,r) for m in (5,25) for r in (-3,-1,1,3)]:
                n=(m*a-3*r)**2+3*(m*b+2*r)**2
                if n in seen or not valid(n): break
                seen.add(n)
            else: hits.append((max(a,abs(b)),a,b))
    assert (1340,1340,100) in hits
    print('Scale 7 through 1340 (radius, a, b):',sorted(hits))

if __name__=='__main__': main()
