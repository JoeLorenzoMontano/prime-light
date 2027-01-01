"""Two-sided certificates for two fixed four-wave coefficients. Python 3.9+, NumPy."""

from fractions import Fraction
import math
import os

if __name__ == "__main__":
    for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
        os.environ[key] = "1"

import numpy as np

# (p, upper bound on the normalized variance times 1000, tangent denominator,
#  bit mask of positive phases, expected ordered counts by positive multiplicity)
CASES = [
    (509, 9670, 2479,
     0x12c96492693c924d259249e4f249349e492692c924f259249a4f249349e492792c924d279249e4b2493c9e492693c924f259249e4b249349e492692c924f2592,
     [85807, 64788, 18900, 36384, 53712]),
    (997, 9633, 3463,
     0x159a496693592cd249259a4d64b3492c96693492cd269259a4964b3492496693592cd24b259a4d24b349a496692592cd249259a4d24b3492c96692492cd269259a4964b3492c96693592cd24b259a4d24b349a496693592cd249259a4d24b3492c96692492cd269259a4964b3492496693492cd26b259a4d24b349a496,
     [322719, 254028, 73368, 136956, 207936]),
]


def integer_candidate(H, A, scale, steps=1000):
    # Floating point proposes an integer Gram factor. Its only role is search.
    p = len(H)
    Q = H / (A*A)
    X = np.random.default_rng(0).standard_normal((p, 6))
    X /= np.linalg.norm(X, axis=1, keepdims=True)
    for _ in range(steps):
        Y = Q @ X
        norms = np.linalg.norm(Y, axis=1, keepdims=True)
        X = Y / np.where(norms == 0, 1, norms)
    v = np.sum(X * (Q @ X), axis=1)
    R = np.diag(v) - Q
    R += (1e-12 - np.linalg.eigvalsh(R)[0]) * np.eye(p)
    L = np.rint(np.linalg.cholesky(R) * A * scale)
    assert np.max(np.abs(L)) < 2**31
    return L.astype(np.int64)


def certify_variance(H, A, limit, scale=50, steps=1000):
    L = integer_candidate(H, A, scale, steps)
    # Bound every absolute product sum before doing signed int64 arithmetic.
    M = int(np.abs(L).max())
    top = int(np.abs(H).max())
    assert len(H) * M**2 + scale**2 * top < 2**63
    E = H * scale**2 + L @ L.T
    # Python integers for the total and the rational comparison.
    numerator = sum(abs(int(x)) for x in E.flat)
    denominator = (scale * A)**2
    assert 1000 * numerator < limit * denominator
    return numerator, denominator


def multiply(z, w):
    a, b = z
    c, d = w
    return a*c - b*d, a*d + b*c


def check(p, limit, t, mask, expected):
    assert p in (509, 997)
    m, n, A = p*p, (p*p-1)//2, p*p+p+1
    assert (p-1)*p//2 <= n < p*(p+1)//2
    k = np.arange(p, dtype=np.int64)
    T = k*(k+1)//2
    ij = T[:, None] + T
    pair = np.bincount(ij.ravel())
    W = pair[np.maximum(n-ij, 0)]
    W[ij > n] = 0
    d = W.sum(axis=1)
    assert int(d.sum()) == A
    # W_ij and d_i <= A, so this bound covers intermediate arithmetic.
    assert 32*A*A < 2**63
    H = 4*A*np.diag(d) + 12*A*W - 16*np.outer(d, d)
    num, den = certify_variance(H, A, limit)
    # Exact comparison with the prime cutoff for the explicit sign pattern.
    assert mask.bit_length() <= p
    positive = np.array([(mask >> i) & 1 for i in range(p)])
    counts = positive[:, None] + positive
    w = [np.bincount(ij[counts == j], minlength=n+1)[:n+1] for j in range(3)]
    assert p**4 < 2**63
    N = [sum(int(w[i] @ w[j-i][::-1]) for i in range(3) if 0 <= j-i <= 2)
         for j in range(5)]
    assert N == expected and sum(N) == A
    re = im = 0
    for j, count in enumerate(N):
        z = (count, 0)
        for h in range(4):
            z = multiply(z, (t, 50 if h < j else -50))
        re += z[0]
        im += z[1]
    norm = (t*t + 50**2)**2
    difference = re**2 + im**2 - ((m+1)*norm)**2
    assert difference < 0
    # Alternating series upper bound. Verify relative widths below 0.15% and 0.10%.
    x = Fraction(50, t)
    upper = x - x**3/3 + x**5/5
    ratio = Fraction({509: 10015, 997: 10010}[p], 10000)
    assert upper**2 * A * limit < ratio**2 * 2000 * p
    # Decimal quantities below are for display only.
    lo = math.sqrt(2000*p/(A*limit))
    hi = math.atan(50/t)
    print(f'p={p}, A={A}, variance <= {num}/{den} < {limit}/1000')
    print(f'  N={N}, signed difference numerator={difference}')
    print(f'  safe through {math.degrees(lo):.9f} deg, '
          f'fails at {math.degrees(hi):.9f} deg, '
          f'|C|={math.hypot(re, im)/norm:.9f}, cutoff={m+1}')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without -O so all checks execute.')
    for case in CASES:
        check(*case)
