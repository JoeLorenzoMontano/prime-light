"""Range-wide phase certificates. Python 3.9+, NumPy, phase_bracket.py."""

from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction
from math import isqrt
import os

for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[key] = "1"

import numpy as np
from phase_bracket import CASES, certify_variance, check


def prime(p):
    return p >= 2 and all(p % d for d in range(2, isqrt(p)+1))


def verify_square(params):
    p, theta2 = params
    n, A = (p*p-1)//2, p*p+p+1
    assert prime(p) and p <= 997 and 32*A*A < 2**63
    k = np.arange(p, dtype=np.int64)
    T = k*(k+1)//2
    ij = T[:, None]+T
    pairs = np.bincount(ij.ravel())
    W = pairs[np.maximum(n-ij, 0)]
    W[ij > n] = 0
    d = W.sum(axis=1)
    assert int(d.sum()) == A
    H = 4*A*np.diag(d) + 12*A*W - 16*np.outer(d, d)
    limit = 2000*p/(A*theta2)
    # A relatively crude search suffices away from the transition.
    steps = 600 if limit < 9800 else 160
    num, den = certify_variance(H, A, limit, scale=20, steps=steps)
    assert Fraction(num, den)*A*theta2 < 2*p
    return p, Fraction(num, den)*A*theta2/(2*p)


def verify_range(case, executor):
    P, b = case[:2]
    assert prime(P)
    theta2 = Fraction(2000*P, (P*P+P+1)*b)
    # All other composites have at least 2 sqrt(m) surplus.
    assert 8*theta2 < Fraction(2*P, (P+1)**2)
    if P == 997:
        assert not any(prime(q) for q in range(998,1001))
        assert 8*theta2 < Fraction(2000,1001**2)
    # For smaller prime squares the sector argument suffices.
    qs = [q for q in range(3, P, 2) if prime(q)]
    needed = [q for q in qs if 8*theta2 >= Fraction(q, q*q+q+1)]
    print(f'X={P*P}, checking {len(needed)} additional prime squares, '
          f'{len(qs)-len(needed)} cleared by sector bound.', flush=True)
    results = list(executor.map(verify_square, [(q, theta2) for q in reversed(needed)]))
    assert [r[0] for r in results] == needed[::-1]
    worst = max(results, key=lambda r: r[1])
    print(f'Additional checks passed. Largest bound as fraction of budget '
          f'{float(worst[1]):.8f} at p={worst[0]}.', flush=True)
    check(*case)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without -O so all checks execute.')
    with ProcessPoolExecutor(max_workers=3) as pool:
        for example in CASES:
            verify_range(example, pool)
