"""Held-out sample for successive divisor tests."""
from hashlib import sha256
from math import isqrt
from pathlib import Path
from random import Random
import sys

from sympy import isprime

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent

S, R, N = 2**19, 150000, 2048
SEED = 20270101232109


def sample():
    def exclude(name, skip, col):
        for line in (ROOT/name).read_text().splitlines()[skip:]:
            used.add(int(line.split()[col]))
    used = set()
    exclude('halves/counts.txt',0,0)
    for name in ('third/lists19.txt','rank/follow.txt','isolation/radii.txt'):
        exclude(name,1,0)
    exclude('rank/ranks.txt',1,1)
    for name in ('probe/positions19.txt','isolation/starts.txt'):
        exclude(name,0,0)
    for line in (ROOT/'endpoint/near.txt').read_text().splitlines()[1:]:
        if len(line.split())==1:
            used.add(int(line))
    rng = Random(SEED)
    rows = []
    while len(rows) < N:
        c,d = rng.randint(1,2*S), rng.randint(1,isqrt(4*S*S//3))
        h = c*c+3*d*d
        if S*S < h <= 4*S*S and h not in used and isprime(h):
            used.add(h)
            rows.append((h,c,d))
    return rows


def jobs(rows):
    return ''.join(f'19 {h} {c} {d} 0 0 {R}\n' for h,c,d in rows)


if __name__ == "__main__":
    data=jobs(sample())
    if sys.argv[1:]==["jobs"]:
        sys.stdout.write(data)
    else:
        print('S R N seed',S,R,N,SEED)
        print('jobs_sha256',sha256(data.encode('ascii')).hexdigest())
