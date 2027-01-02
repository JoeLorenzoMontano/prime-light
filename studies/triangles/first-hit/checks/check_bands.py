"""Small integer checks for the annular rearrangement. No prime distribution claims."""
from itertools import product, combinations
from fractions import Fraction

positions = [(1,-1),(1,1)] + [(m,r) for m in (5,25) for r in (-3,-1,1,3)]


def test_map():
    w, bands, vector = 3, 4, (34,-29)
    def band(z):
        return (max(z[0],abs(z[1]))-1)//w
    def shift(z,i):
        return z[0]+i*vector[0],z[1]+i*vector[1]
    swaps={}
    points=[]
    for a in range(1,(bands+1)*w+1):
        for b in range(-(bands+1)*w,(bands+1)*w+1):
            z=(a,b)
            v=shift(z,band(z))
            assert z not in swaps and v not in swaps
            swaps[z],swaps[v]=v,z
            points.append(z)
    assert all(swaps[v]==z for z,v in swaps.items())
    pairs=0
    for z,v in combinations(points,2):
        if band(v)!=band(z):
            continue
        assert tuple(x-y for x,y in zip(v,z))==tuple(x-y for x,y in zip(swaps[v],swaps[z]))
        pairs+=1
    print('Display points, swap domain and within-band displacements',len(points),len(swaps),pairs)


def test_ranks():
    # Divide each reading row by its step coefficient and rescale P by a fixed nonzero field element.
    count=0
    for a,b in product(range(1,11),repeat=2):
        coeff=[Fraction(m*i,r) for i in (a,b) for m,r in positions]
        if len(set(coeff))!=len(coeff):
            continue
        for A,B in [
            ([(1,0,0),(0,1,0)],[(1,0,t) for t in coeff]+[(0,1,t) for t in coeff]),
            ([(1,0,0)],[(1,t,0) for t in coeff]+[(1,0,t) for t in coeff])]:
            for x,y in combinations(A+B,2):
                assert any(x[i]*y[j]!=x[j]*y[i] for i,j in combinations(range(3),2))
                count+=1
    print('Pairwise full ranks in doubled examples',count)


def test_local():
    total=0
    for p in (2,3,5,7,13):
        points=list(product(range(p),repeat=2))
        def norm(z):
            return (z[0]**2+3*z[1]**2)%p
        def passes(H,z):
            c,d=H
            a,b=z
            return all(norm((m*a-3*r*d,m*b+r*c)) for m,r in positions)
        expected=sum(passes((1,0),z) for z in points)
        for H in points:
            if not norm(H):
                continue
            good={z for z in points if passes(H,z)}
            assert len(good)==expected
            for P in ((0,0),(1,2)):
                for i in (1,3,p):
                    assert sum(((x+i*P[0])%p,(y+i*P[1])%p) in good for x,y in points)==expected
                    total+=1
    print('Local translation tests',total)


test_map()
test_ranks()
test_local()
