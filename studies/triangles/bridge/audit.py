"""Direct tests of the local criteria and scale 7. Python 3.10+, no packages."""
from itertools import combinations, product
from math import gcd, isqrt
from pathlib import Path


def prime(n):
    return n > 1 and all(n % j for j in range(2, isqrt(n)+1))


def norm(a, b):
    return a*a + 3*b*b


def value(z, step, m, r):
    a, b = z
    c, d = step
    return norm(m*a-3*r*d, m*b+r*c)


def centered(base, depth):
    return ((1, -1), (1, 1)) + tuple(
        (base**j, r) for j in range(1, depth+1) for r in range(2-base, base, 2)
    )


def omitted(pattern, p):
    return p - len({(r * pow(m, -1, p)) % p for m, r in pattern if m % p})


def admissible(pattern):
    if any(gcd(m, r) > 1 or m % 3 == 0 for m, r in pattern):
        return False
    if not any(all((m*e + r) % 2 for m, r in pattern) for e in [0, 1]):
        return False
    return all(omitted(pattern, p) for p in range(7, len(pattern)+1, 6) if prime(p))


def predicted(pattern, p, singular=False):
    """Number of good midpoint residues, for a unit or a norm-p step."""
    if any(m % p == r % p == 0 for m, r in pattern):
        return 0
    if p == 2:
        return 2 * sum(all((m*e+r) % 2 for m, r in pattern) for e in [0, 1])
    if p == 3:
        return 6 if all(m % p for m, _ in pattern) else 0
    left = omitted(pattern, p)
    if singular:
        assert p % 6 == 1
        return (p-1)*left if all(m % p for m, _ in pattern) else 0
    return left**2 if p % 6 == 1 else p*p - (p-left)


def audit():
    if not __debug__:
        raise RuntimeError('Run with assertions enabled.')
    pairs = list(product(range(1, 5), range(-3, 4)))
    patterns = [t for t in combinations(pairs, 2) if t[0][0]*t[1][1] != t[1][0]*t[0][1]]
    patterns += [centered(b, n) for b in (5, 7) for n in (1, 2, 4)]
    # Include zero offsets, repeated residues, exact covers and a large common factor.
    patterns += [((1, 0), (1, 2)), ((1, 1), (1, 15)), ((1, 1), (41, 41))]
    patterns += [tuple((1, 2*j+1) for j in range(p)) for p in (7, 13, 19)]
    patterns += [((1, -1), (1, 1), (p, 1)) for p in (7, 13, 19, 31, 37, 43)]
    assert not admissible(((1, -1), (1, 0)))
    assert not admissible(tuple((1, 2*j+1) for j in range(7)))
    assert admissible(centered(5, 4)) and admissible(centered(7, 1))
    assert max(max(len(t), *(m for m, r in t)) for t in patterns if not
               all(gcd(m, r) == 1 for m, r in t)) <= 43
    living = set(patterns)
    n, blocked, split, sieve = 0, 0, 0, 0
    for p in filter(prime, range(2, 44)):
        grid = list(product(range(p), repeat=2))
        steps = [(1, 0), (0, 1)] if p != 3 else [(1, 0), (1, 1)]
        if p % 6 == 1:
            reps = [(c, d) for c, d in grid if norm(c, d) == p]
            assert len(reps) == 1
            c, d = reps[0]
            steps += list(product([c, -c], [d, -d]))
        for step in steps:
            singular = norm(*step) == p
            # Cache bit sets of good residues, computed from the original norm.
            masks = {}
            for t in patterns:
                good = (1 << (p*p)) - 1
                for pair in t:
                    if pair not in masks:
                        masks[pair] = sum(1 << j for j, z in enumerate(grid)
                                          if value(z, step, *pair) % p)
                    good &= masks[pair]
                got = good.bit_count()
                assert got == predicted(t, p, singular), (p, step, t, got)
                if singular:
                    split += 1
                    if admissible(t):
                        assert bool(got) == all(m % p for m, r in t)
                        blocked += not got
                elif not got:
                    living.discard(t)
                n += 1
        # Reverse direction of the sieve. Fix a midpoint, vary H.
        if p % 6 == 1:
            for t in [centered(5, j) for j in (0, 1, 2, 4)]:
                for z in [(1, 0), (4, -3), (7, 0), (8, 9)]:
                    if norm(*z) % p == 0 or any((m*r) % p == 0 for m, r in t):
                        continue
                    if omitted(t, p) != p - len(t):
                        continue
                    hits = sum(bool(norm(*u) % p) and all(value(z, u, *pair) % p for pair in t)
                               for u in grid)
                    assert hits == (p - 1 - len(t))**2
                    sieve += 1
    assert living == {t for t in patterns if admissible(t)}
    print(f'{len(patterns)} lists, {len(living)} admissible. {n} local counts match.')
    print(f'{split} counts at p=h, including {blocked} obstructions on admissible lists.')
    print(f'{sieve} reverse sieve counts match.')
    assert predicted(centered(5, 2), 7) == 1
    assert predicted(centered(5, 2), 7, True) == 6
    assert predicted(centered(7, 1), 7, True) == 0
    vals = [value((1340, 100), (2, 1), *pair) for pair in centered(5, 2)]
    assert len(set(vals)) == 10 and all(x > 7 and prime(x) for x in vals)
    # Second reconstruction using only the two parent values and h.
    fresh = vals[:2]
    for _ in range(2):
        u, v = fresh[-2:] if len(fresh) == 2 else fresh[-3:-1]
        fresh.extend(5*(5-j)*u + 5*j*v - 84*j*(5-j) for j in range(1, 5))
    assert vals == fresh
    print('At h=7 ten distinct primes verified by trial division:', *vals)
    lines = Path(__file__).with_name('minima.txt').read_text().splitlines()
    eligible = [p for p in range(1, 10001, 6) if prime(p)]
    assert eligible == [7] + [int(line.split()[0]) for line in lines]
    print(f'{len(eligible)} eligible scales through 10,000. Run verify.cpp for the original 610.')


if __name__ == '__main__':
    audit()
