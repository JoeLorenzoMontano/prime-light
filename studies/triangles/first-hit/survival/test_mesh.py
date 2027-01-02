"""Small direct tests for exact bin boundaries and same-scale ordered pairs."""
from itertools import permutations
from math import comb
from mesh import RES, bin_index, stats


def main():
    assert __debug__
    # Include a square and a value near the cube-root cutoff.
    p = 1009
    values = [p*p, p**3-p, 1009*104729, 1009*1000003]
    for v in values:
        j = bin_index(v,p)
        assert v**(2*RES+j-1) < p**(6*RES) <= v**(2*RES+j)
    assert bin_index(p*p,p) == RES
    # Composite bases yield exact ties at any desired threshold and allow
    # a deterministic check of the interval convention.
    for j in (1,8,16):
        a = 2**(32+j)
        v = 2**96
        assert bin_index(v,a) == j*RES//16
        if j<16:
            assert bin_index(v-a,a)>j*RES//16
        assert bin_index(v+a,a)<=j*RES//16
    data = {1: [[], [1,1,32,RES], [1,40], [RES]], 2: [],
            3: [[17,17]], 4: [[],[],[1],[1]]}
    for n in (1,8,32,128,RES):
        for r, table in enumerate(stats(data,n),1):
            for i,entry in enumerate(table):
                lo,hi = i*RES//n,(i+1)*RES//n
                counts = []
                for rows in data.values():
                    for tup in permutations(rows,r):
                        if all(not z or z[0]>lo for z in tup):
                            counts.append(sum(mark<=hi for z in tup for mark in z))
                assert entry == [len(counts), counts.count(0), sum(counts),
                                 sum(comb(b,2) for b in counts)]
    print("Exact bin boundaries and direct ordered-pair checks passed.")


if __name__ == '__main__':
    main()
