"""Finite certificate for odd periods q times a power of 3. Python 3.10+."""
from collections import Counter
from fractions import Fraction as R
from math import lcm
import sys


def cells(x):
    r = 4 - x*x
    if x % 9 == 0:
        return 0
    if x % 3 == 0:
        return 1
    if r % 9:
        return 2
    if r % 27 == 18:
        return 3
    if r % 27 == 9:
        return 4
    return 5 if r % 81 == 0 else 6


def pair(m, cell):
    # Pair probability masses with rows grouped by a partition. The root
    # counts are taken in the full residue space, before grouping.
    w = Counter((x*x+y*y) % m for x in range(m) for y in range(m))
    k = 1 + max(map(cell, range(m)))
    h = [[0]*k for _ in range(k)]
    sizes = [0]*k
    for x in range(m):
        i = cell(x)
        sizes[i] += 1
        for y in range(m):
            h[i][cell(y)] += w[(4-x*x-y*y) % m]
    mass = sum(map(sum, h))
    P = [[R(z, mass) for z in row] for row in h]
    return P, list(map(sum, P)), [R(z, m) for z in sizes]


def matrix(q):
    assert q%2 and q%3
    A, da, u = pair(81, cells)
    B, db, _ = pair(q, lambda y:min(y, q-y))
    signs = [1, 1, -1, 1, -1, 1, -1]
    assert u == [R(t,81) for t in (9,18,36,6,6,2,4)]
    assert sum(t*v for t,v in zip(da,signs)) == -R(50,243)
    # Loss terms from lifting 81 to higher powers and collapsing cells.
    e = [1,1,0,0,R(1,3),R(5,4),0]
    c = [0,1,0,0,R(1,3),0,0]
    labels = [(i,j) for i in range(7) for j in range(len(db))]
    n = len(labels)
    b = [da[i]*db[j]*signs[i] for i,j in labels]
    r = [u[i]*db[j]*e[i]+sum(b)*b[k]/10 for k,(i,j) in enumerate(labels)]
    total = sum(r)
    assert total > 0
    J = []
    for k,(i,j) in enumerate(labels):
        row = []
        for h,(s,t) in enumerate(labels):
            val = 12*A[i][s]*B[j][t]*signs[i]*signs[s]-R(159,10)*b[k]*b[h]
            val -= r[k]*r[h]/total
            if k==h:
                val -= u[i]*db[j]*c[i]
            row.append(val)
        J.append(row)
    scale = lcm(*(v.denominator for row in J for v in row))
    return [[int(x*scale) for x in row] for row in J]


def prove(J):
    # Verify (J1)·z - z^T J z >= 0 throughout the real unit box.
    # All quantities below are integers. mid/scale and width/scale are
    # the center and half-width vectors of the current dyadic box.
    n = len(J)
    I = range(n)
    D = list(map(sum,J))
    diag = [J[i][i] for i in I]
    assert all(J[i][j]==J[j][i] for i in I for j in I)
    assert min(D)>0
    absJ = [[abs(t) for t in row] for row in J]
    count = depth = 0

    def visit(m,w,s,level):
        nonlocal count,depth
        count += 1
        depth = max(depth,level)
        while True:
            active = [i for i in I if w[i]]
            support = [i for i in I if m[i]]
            a = [0]*n
            for i in support:
                row = J[i]
                a[i] = sum(row[j]*m[j] for j in support)
            value = sum(m[i]*(s*D[i]-a[i]) for i in support)
            assert value>=0
            bound = value
            chosen = []
            best = -1
            for i in active:
                g = s*D[i]-2*a[i]
                row = absJ[i]
                r = sum(row[j]*w[j] for j in active)-row[i]*w[i]
                bound -= (abs(g)+r+max(0,diag[i])*w[i])*w[i]
                if abs(g)>=2*(r+max(0,-diag[i])*w[i]):
                    chosen.append((i,-1 if g>=0 else 1))
                key = (10*(r+abs(diag[i])*w[i])+abs(g))*w[i]*(2 if diag[i]>0 else 1)
                if key>best:
                    best = key
                    split = i
            if bound>=0:
                return
            if not chosen:
                break
            for i,direction in chosen:
                m[i] += direction*w[i]
                w[i] = 0
        if diag[split]<0:
            if w[split]%2:
                m,w,s = [2*t for t in m],[2*t for t in w],2*s
            w[split] //= 2
            step = w[split]
        else:
            step = w[split]
            w[split] = 0
        m[split] -= step
        visit(m.copy(),w.copy(),s,level+1)
        m[split] += 2*step
        visit(m,w,s,level+1)
    visit([1]*n,[1]*n,2,0)
    return count,depth


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Use Python without -O')
    for q in [int(x) for x in sys.argv[1:]] or [1,5,7,11,13]:
        J = matrix(q)
        count,depth = prove(J)
        print(f'q={q}, {len(J)} variables, {count} boxes, depth {depth}: passed',flush=True)
