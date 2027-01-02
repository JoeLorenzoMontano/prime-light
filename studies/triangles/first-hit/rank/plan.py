"""Generate disjoint band-19 scales. The jobs are the input to the archived scanner."""
from math import isqrt
from pathlib import Path
from random import Random
from sympy import isprime

S, R, SIZE, SEED = 1<<19, 252000, 2048, 202701011947


def sample():
    previous = Path(__file__).resolve().parents[1]/'isolation'/'starts.txt'
    used = {int(line.split()[0]) for line in previous.read_text().splitlines()}
    assert len(used)==1024
    rng = Random(SEED)
    rows = []
    while len(rows) < SIZE:
        c = rng.randint(1,2*S)
        d = rng.randint(1,isqrt(4*S*S//3))
        h = c*c+3*d*d
        if S*S<h<=4*S*S and h not in used and isprime(h):
            used.add(h)
            rows.append((h,c,d))
    return rows


if __name__ == '__main__':
    for h,c,d in sample():
        print(19,h,c,d,0,0,R)
