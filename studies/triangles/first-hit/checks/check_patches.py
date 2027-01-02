"""Finite label, congruence and geometry checks for notes/patches.md."""
from collections import Counter
from itertools import product
from sympy import isprime


def forms(q):
    return [(1,-1),(1,1)]+[(5**i,r) for i in range(1,q+1) for r in (-3,-1,1,3)]


def allowed(a,b):
    return (a+b)%2==0 and a%3!=0


def center(a,b,m,r):
    return (3*m*a//r,3*m*b//r)


def origin(w,q):
    all_labels,unique = set(),set()
    n = 0
    for a,b in product(range(-w,w+1),repeat=2):
        if not allowed(a,b):
            continue
        for m,r in forms(q):
            key = center(a,b,m,r)
            all_labels.add(key)
            n += 1
            if r>0 and (m==(1 if r==1 else 5) or 5*max(abs(a),abs(b))>w):
                assert key not in unique
                unique.add(key)
    assert all_labels==unique
    return n,len(unique)


def outer(R,w,q):
    ell = 2*w+1
    points,centers = set(),set()
    t = 0
    for x in range(1+w,R-w+1,ell):
        n = (R-w)//ell
        for y in range(-n*ell,n*ell+1,ell):
            pts = [(x+i,y+j) for i,j in product(range(-w,w+1),repeat=2)]
            if any(5*max(a,abs(b))<=R for a,b in pts):
                continue
            t += 1
            for a,b in pts:
                assert 1<=a<=R and abs(b)<=R and (a,b) not in points
                points.add((a,b))
                if allowed(a,b):
                    for m,r in forms(q):
                        key = center(a,b,m,r)
                        assert key not in centers
                        centers.add(key)
    assert t and len(points)==t*ell**2
    return t,len(centers)


def five():
    n = 0
    for c,d in product(range(5),repeat=2):
        if not (c or d):
            continue
        for m,r in forms(3):
            count = sum(bool(((m*a-3*r*d)**2+3*(m*b+r*c)**2)%5)
                        for a,b in product(range(5),repeat=2))
            assert count==(25 if m%5==0 else 24)
            n += 1
    return n


# First covered scale in band 18. The neighborhood is chosen around the hit.
H,C,D = 111575588911,265594,116955
A,B = 76783,-143157
X,Y = 3*((A-1)//3)+2,3*((B+1)//3)


def readings(a,b):
    return [(m*a-3*r*D)**2+3*(m*b+r*C)**2 for m,r in forms(2)]


def closeup():
    assert H==C*C+3*D*D and isprime(H)
    tiles = {}
    for i,j in product(range(-10,11),range(-7,8)):
        vals = []
        for dy,dx in product((1,0,-1),(-1,0,1)):
            a,b = X+3*i+dx,Y+3*j+dy
            assert 0<a and 215519<5*max(a,abs(b))<=5*215519
            ns = readings(a,b)
            k = sum(map(isprime,ns))
            assert min(ns)>7 and H not in ns
            assert allowed(a,b) or k==0
            if k==10:
                assert len(set(ns))==10 and (a,b)==(A,B)
            vals.append(k)
        tiles[i,j] = vals
    assert max(tiles[0,0])==10
    return tiles


if __name__=='__main__':
    assert __debug__
    print('Origin signed / unique labels at radius 25, by depth')
    for q in range(4):
        print(q,*origin(25,q))
    print('Outer tiles / distinct centers at radius 90 for ten readings, by tile radius')
    for w in (1,2,3,5,8):
        print(w,*outer(90,w,2))
    print('Local tests at 5:',five())
    tiles = closeup()
    print('Illustrative window around the first covered band-18 scale')
    print('h, a, b:',H,A,B)
    print('a range',X-31,X+31,'b range',Y-22,Y+22)
    print('Readings at the hit:',*readings(A,B))
    print('Patches:',len(tiles),'blank:',sum(not any(v) for v in tiles.values()))
    print('Starts by number of prime readings, 0 through 10:')
    hist = Counter(k for v in tiles.values() for k in v)
    print(*(hist[k] for k in range(11)))
