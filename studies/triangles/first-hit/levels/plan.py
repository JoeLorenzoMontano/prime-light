"""Draw from the entire target shell. No conditioning on earlier samples."""
import hashlib
from math import isqrt
from random import Random
import sys
from sympy import isprime

S, R, N, SEED = 2**21, 265000, 2048, 20270102080317


def sample():
    rng = Random(SEED)
    rows, seen = [], set()
    while len(rows) < N:
        c, d = rng.randint(1, 2*S), rng.randint(1, isqrt(4*S*S//3))
        h = c*c + 3*d*d
        if S*S < h <= 4*S*S and h not in seen and isprime(h):
            seen.add(h)
            rows.append((h,c,d))
    return rows


def jobs():
    return ''.join(f'21 {h} {c} {d} 0 0 {R}\n' for h,c,d in sample())


PROBE = 20270102080381

def probes():
    rng = Random(PROBE)
    return [rng.randrange(10) for _ in range(N)]


if __name__ == '__main__':
    if sys.argv[1:] == ['jobs']:
        sys.stdout.write(jobs())
    else:
        print('S R N seed', S, R, N, SEED)
        print('jobs_sha256', hashlib.sha256(jobs().encode('ascii')).hexdigest())
        print("probes_sha256", hashlib.sha256(bytes(probes())).hexdigest())
