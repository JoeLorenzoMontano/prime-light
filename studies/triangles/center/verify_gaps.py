"""Exact local gap restrictions for the central sevenfold chain, in standard Python.

D is the initial gap divided by 6. Gap minima below refer to local admissibility.
Actual chains satisfy these bounds. Their attainment by primes is open.
"""
from math import isqrt, prod


def primes(high):
    return [p for p in range(5, high+1)
            if all(p % j for j in range(2, isqrt(p)+1))]


def forms(depth):
    return [(1, -1), (1, 1)] + [(7**r, k) for r in range(1, depth+1)
                                for k in (-5, -3, -1, 1, 3, 5)]


def surviving(p, terms):
    # At a split prime p>7 the norm becomes 3(m*z1+k)(m*z2+k), with
    # z1+z2=d and a one-to-one correspondence (d,t) <-> (z1,z2).
    return set(range(p)) - {(-k * pow(m, -1, p)) % p for m, k in terms}


def restrictions(depth):
    terms = forms(depth)
    result = {}
    for p in primes(2*len(terms)):
        if p <= 7 or p % 3 != 1:
            continue
        S = surviving(p, terms)
        if 2*len(S) > p:
            continue  # S and d-S necessarily intersect for every d.
        choices = {(x+y) % p for x in S for y in S}
        if len(choices) < p:
            result[p] = choices
    return result


def least(conditions):
    required = prod(p for p, choices in conditions.items() if choices == {0})
    # d must be a multiple of required. A multiple of every modulus works.
    d = max(1, (3 + required-1)//required) * required
    while not all(d % p in v for p, v in conditions.items()):
        d += required
    return d


def brute_check(depth):
    # Use the fourfold norms directly, independent of the root calculation.
    tests = restrictions(depth)
    terms = forms(depth)
    for p in primes(2*len(terms)):
        allowed = {d for d in range(p)
                   if any(all(((m*t)**2+3*(m*d+2*k)**2) % p for m,k in terms)
                          for t in range(p))}
        assert allowed == tests.get(p, set(range(p))), (p, depth)


def check_small_parents(max_depth):
    # A divisor may equal a prime value. Since p is smallest, only parents
    # p <= 2*(2+6*max_depth) could matter for the computed local bounds.
    # In this finite range, directly show that every excluded d,t forces
    # a proper divisor by the first excluded depth.
    high = 2*(2+6*max_depth)
    ps = primes(high)
    checks = [restrictions(depth) for depth in range(1, max_depth+1)]
    for d in range(3, 3+isqrt(4*high//3)):
        for t in range(1, 1+isqrt(4*high)):
            x = t*t + 3*(d-2)**2
            if x % 24 != 4 or x//4 <= 7 or x//4 > high:
                continue
            for level, rule in enumerate(checks, 1):
                if any(d%l not in allowed for l,allowed in rule.items()):
                    for m,k in forms(level):
                        value = ((m*t)**2+3*(m*d+2*k)**2)//4
                        if any(value > l and value%l == 0 for l in ps):
                            break
                    else:
                        raise AssertionError((d, t, level))
                    break


def main():
    if not __debug__:
        raise RuntimeError('Use Python without -O')
    assert surviving(13, forms(3)[2:]) == {0}
    assert restrictions(3) == {13: {0}}
    assert restrictions(7) == {13:{0}, 31:{0,3,6,25,28},
                               37:{0,2,3,4,5,7,10,27,30,32,33,34,35}}
    assert [least(restrictions(depth)) for depth in range(1,10)] == [
        3, 3, 13, 13, 13, 65, 338, 3224, 14911]
    for depth in range(1,10):
        brute_check(depth)
    check_small_parents(30)
    print('Depth, minimum locally admissible d, minimum locally admissible gap')
    for depth in range(1,31):
        d = least(restrictions(depth))
        print(depth, d, 6*d)
    print('Verified lower bounds through 30 and direct residue checks through 9.')


if __name__=='__main__':
    main()
