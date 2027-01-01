"""No prime search. Test local admissibility of repeated 7-fold expansions."""
from math import isqrt

# A form (m,i) gives 4 times the norm at mX+iW.
base = [(1,0),(1,1)] + [(7,j) for j in range(1,7)]
subs = {i:[(49,7*i+j) for j in range(1,7)] for i in range(1,6)}


def survives(forms, p, d, t):
    return all((m*m*t*t + 3*(m*(d-2)+4*j)**2)%p for m,j in forms)


def allowed(forms, p, d):
    return [t for t in range(p) if survives(forms,p,d,t)]


def local_check(edges, expected):
    forms = base + [item for edge in edges for item in subs[edge]]
    # Every prime above twice the form count rules out at most two
    # residues per form, since these leading coefficients are units.
    bound = 2*len(forms)
    primes = [n for n in range(5,bound+1) if all(n%k for k in range(2,isqrt(n)+1))]
    # At 2 and 3 choose t odd for d odd, t=d (mod 4) otherwise, 3∤t.
    for d in range(3,expected+1):
        small = [t for t in range(12) if t%3 and (t%2==1 if d%2 else (t-d)%4==0)]
        assert small
        assert all((m*m*t*t + 3*(m*(d-2)+4*j)**2)%24==4
                   for t in small for m,j in forms)
        choices = {p:allowed(forms,p,d) for p in primes}
        if all(choices.values()):
            assert d == expected
            print(edges, 'first d',d,'one t per prime', {p:L[0] for p,L in choices.items()})
            break
    else:
        raise AssertionError('No admissible d')


def main():
    if not __debug__:
        raise RuntimeError('Use Python without -O')
    # Scaled parent endpoints and first-generation interiors.
    roots13 = set(range(13)) - {7*i%13 for i in range(8)}
    assert roots13 == {4,5,6,11,12}
    for i,positions in subs.items():
        assert {j%13 for m,j in positions} & roots13 == ({11,12} if i%2 else {4,5,6})
    covered = {7*i%19 for i in range(8)} | {j%19 for i in (1,3,5) for m,j in subs[i]}
    assert set(range(19))-covered == {15}
    local_check([1,3,5],57)
    local_check([2,4],5)


if __name__=='__main__':
    main()
