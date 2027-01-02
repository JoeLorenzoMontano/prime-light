"""Reproducible holdout: import original generator with a new seed and exclusions."""
from pathlib import Path
import sys
from hashlib import sha256
from math import isqrt
from random import Random
from sympy import isprime

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'forecast'))
import importlib.util
spec=importlib.util.spec_from_file_location("forecast_plan",HERE.parent/"forecast"/"plan.py")
original=importlib.util.module_from_spec(spec)
spec.loader.exec_module(original)
S,R,N=original.S,original.R,1024
SEED=20270102000117

def sample():
    # Replicate the original exclusions by recording the candidate stream
    # accepted by the original plan, then use its exclusion files as well.
    root=HERE.parent
    used={h for h,_,_ in original.sample()}
    def exclude(name, skip, col):
        for line in (root/name).read_text().splitlines()[skip:]:
            used.add(int(line.split()[col]))
    for name in ('sample/bands.txt','validation/bands.txt'):
        exclude(name,0,1)
    for name in ('third/lists18.txt','third/lists19.txt','rank/follow.txt'):
        exclude(name,1,0)
    exclude('rank/ranks.txt',1,1)
    exclude('probe/positions18.txt',0,0)
    for line in (root/'endpoint/fresh/late.txt').read_text().splitlines()[1:]:
        if len(line.split())==1:
            used.add(int(line))
    for name in ('successive/counts.txt','halves/counts.txt','columns/counts.txt','genuine/initial.txt'):
        exclude(name,0,0)
    rng=Random(SEED)
    rows=[]
    while len(rows)<N:
        c,d=rng.randint(1,2*S),rng.randint(1,isqrt(4*S*S//3))
        h=c*c+3*d*d
        if S*S<h<=4*S*S and h not in used and isprime(h):
            used.add(h)
            rows.append((h,c,d))
    return rows

def jobs():
    return original.jobs(sample())

if __name__=='__main__':
    if sys.argv[1:]==['jobs']:
        sys.stdout.write(jobs())
    else:
        print('S R N seed', S,R,N,SEED)
        print('jobs_sha256',sha256(jobs().encode('ascii')).hexdigest())
