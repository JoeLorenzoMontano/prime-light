"""Preselected sample for the column comparison."""
from hashlib import sha256
from math import isqrt
from pathlib import Path
from random import Random
import sys

from sympy import isprime

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent

S, R, N = 2**18, 120000, 4096
SEED = 20270101221343


def sample():
    def exclude(name, skip, col):
        for line in (ROOT/name).read_text().splitlines()[skip:]:
            used.add(int(line.split()[col]))
    used = set()
    for x in ('sample/bands.txt','validation/bands.txt'):
        exclude(x,0,1)
    for x in ('third/lists18.txt','third/lists19.txt','rank/follow.txt'):
        exclude(x,1,0)
    exclude('rank/ranks.txt',1,1)
    exclude('probe/positions18.txt',0,0)
    for line in (ROOT/'endpoint/fresh/late.txt').read_text().splitlines()[1:]:
        if len(line.split()) == 1:
            used.add(int(line))
    exclude("genuine/initial.txt",0,0)
    exclude("tones/pairs.txt",1,0)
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
    return ''.join(f'18 {h} {c} {d} 0 0 {R}\n' for h,c,d in rows)


if __name__ == "__main__":
    data=jobs(sample())
    if sys.argv[1:]==["jobs"]:
        sys.stdout.write(data)
    else:
        print('S R N seed',S,R,N,SEED)
        print('jobs_sha256',sha256(data.encode('ascii')).hexdigest())
