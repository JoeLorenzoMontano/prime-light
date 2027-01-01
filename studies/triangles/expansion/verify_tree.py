"""Exhaustive local checks for a tree of repeated sevenfold expansions.

Each node q produces six interiors 7q+j, j=1,...,6.
Only edges between these points are eligible for further expansion.
Earlier positions are carried to the same scale by multiplying indices by 7.
This script enumerates residue patterns, without testing actual prime pairs.
"""
from math import isqrt


def admissible(indices, primes):
    return all(len({i % p for i in indices}) < p for p in primes if p <= len(indices))


def extensions(nodes, indices, primes):
    """Enumerate all nonempty subsets of eligible edges, pruning obstructions."""
    edges = [7*q + j for q in nodes for j in range(1,6)]

    def search(start, picked, occupied):
        for pos in range(start,len(edges)):
            q = edges[pos]
            new = occupied | {7*q+j for j in range(1,7)}
            if admissible(new,primes):
                subset = picked+(q,)
                yield subset,new
                yield from search(pos+1,subset,new)

    yield from search(0,(),{7*i for i in indices})


def central_chain(depth):
    """Sanity check of the centered-index identity for a finite sample.

    The proof for arbitrary finite depth L uses the exact formula. At
    level r the central parent segment starts at (7**(r-1)-1)/2. Its
    six interiors j=1..6 at scale 7**L have twice their displacement
    from the center equal to (2*j-7)*7**(L-r). The original endpoints
    have twice-displacements ±7**L. Thus no split prime above 7 can
    meet the midpoint residue among ANY of these indices.
    """
    size = 7**depth
    positions = {0,size}
    for r in range(1,depth+1):
        left = (7**(r-1)-1)//2
        for j in range(1,7):
            i = (7*left+j)*7**(depth-r)
            assert 2*i-size == (2*j-7)*7**(depth-r)
            positions.add(i)
    assert len(positions)==2+6*depth
    for n in positions:
        delta = abs(2*n-size)
        while delta%7==0:
            delta //= 7
        assert delta in (1,3,5)


def main():
    if not __debug__:
        raise RuntimeError('Use Python without -O')
    central_chain(128)
    # Upper bound using only split primes 13 and 19. All tested values
    # must exceed 19 for the obstruction to rule out actual prime values.
    small = [13,19]
    generation = [((0,),set(range(8)),())]
    for level,maximum in ((2,3),(3,5)):
        generation = [(children,places,trace+(children,))
                      for nodes,loci,trace in generation
                      for children,places in extensions(nodes,loci,small)]
        count = max(len(nodes) for nodes,_,_ in generation)
        assert count == maximum
        print('Level',level,'maximum expansions',count)
    # Local sharpness: test all necessary split primes. A prime greater
    # than the number of indices cannot be covered by those indices.
    size = max(len(places) for _,places,_ in generation)
    primes = [p for p in range(13,size+1,6)
              if all(p%k for k in range(2,isqrt(p)+1))]
    sharp = [(trace,places) for nodes,places,trace in generation
             if len(nodes)==5 and admissible(places,primes)]
    assert len(sharp)==1
    trace,places = sharp[0]
    assert trace == ((1,3,5),(11,22,24,26,37)) and len(places)==56
    print('Unique locally admissible maximal tree',trace,'with',len(places),'conditions')
    for p in primes:
        print('Sample missing index modulo',p, min(set(range(p)) - {i%p for i in places}))


if __name__ == '__main__':
    main()
