"""Exact arithmetic checks for the four-wave phase calculation. Python 3.9+."""

from math import acos, asin, atan, degrees, isqrt, sqrt


def sigma(m):
    return sum(d + (m // d if d * d != m else 0)
               for d in range(1, isqrt(m) + 1) if m % d == 0)


def counts(m):
    """Count ordered tuples by the number of T_k congruent to 1 mod 3."""
    n = (m - 1) // 2
    ts = [k * (k + 1) // 2 for k in range((isqrt(8 * n + 1) + 1) // 2)]
    pairs = [[0] * (n + 1) for _ in range(3)]
    for a in ts:
        for b in ts:
            if a + b > n:
                break
            pairs[a % 3 + b % 3][a + b] += 1
    # When n = 0 mod 3, only buckets 0 and 3 can contribute.
    out = [0] * 5
    for i in range(3):
        for j in range(3):
            if (i + j - n) % 3 == 0:
                out[i + j] += sum(x * y for x, y in zip(pairs[i], reversed(pairs[j])))
    return out


def weighted_ellipse(m):
    """Coefficient of E(x)^4 at r = (m-1)/6, by Euler and Jacobi."""
    a = 0
    for k in range(isqrt(4 * m // 3) // 2 + 1):
        y = 2 * k + 1
        rem = 4 * m - 3 * y * y
        if rem <= 0:
            continue
        b = isqrt(rem)
        if b * b != rem:
            continue
        for z in (b, -b):
            if z % 6 == 1:
                j = (z - 1) // 6
                a += (-y if (j + k) % 2 else y)
    return a


def check(m):
    N0, N1, N2, N3, N4 = counts(m)
    assert m % 6 == 1 and N1 == N2 == N4 == 0
    assert N0 + N3 == sigma(m)
    assert N0 - 2 * N3 == weighted_ellipse(m)
    return N0, N3


def witness(p, t):
    m = p * p
    A, B = m + p + 1, m + 1
    N0, N3 = check(m)
    assert N0 + N3 == A
    if p % 6 == 5:
        assert 3 * N3 == (p + 1)**2

    def signed_margin(u):
        # Exactly (|C|^2 - B^2) times a positive factor, tan(eps) = 1/u.
        return (A*A - B*B)*(u*u + 1)**3 - 4*N0*N3*(3*u*u - 1)**2

    diff = signed_margin(t)
    assert diff < 0 < signed_margin(t + 1)
    mag = sqrt(B*B + diff / (t*t + 1)**3)
    safe = degrees(acos(B / A) / 4)
    crossing = degrees(asin(sqrt((A*A - B*B) / (4*N0*N3))) / 3)
    print(f'p={p}, m={m}, N0={N0}, N3={N3}, safe below {safe:.6f} deg, '
          f'crossing {crossing:.6f} deg, t={t}, angle={degrees(atan(1/t)):.6f} deg, '
          f'|C|={mag:.6f}, cutoff={B}, signed margin numerator={diff}')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without -O so all checks execute.')
    for r in range(501):
        check(6*r + 1)
    print('Checked the dissection for 501 indices from m=1 to m=3001.')
    for p, t in [(5, 4), (11, 6), (17, 8), (47, 13), (101, 20),
                 (257, 32), (509, 45), (997, 63)]:
        witness(p, t)
