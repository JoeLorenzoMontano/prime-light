"""Verify every fresh fivefold success and optionally reproduce both samples."""
import csv
import os
from pathlib import Path
import subprocess
import sys
import tempfile
from sympy import isprime
from repeat_model import five, LOW, HIGH

HERE = Path(__file__).resolve().parent


def main():
    if not __debug__:
        raise RuntimeError('Use Python without -O')
    fresh=(HERE/'replication.txt').read_text()
    data=[tuple(map(int,line.split())) for line in fresh.splitlines()]
    assert len(data)==557 and data==sorted(set(data))
    assert five()==583.23637
    for d,t in data:
        assert 3<=d<=100 and LOW<t<=HIGH and t%7==d%7==0
        for m,i in [(1,0),(1,1),(5,1),(5,2),(5,3),(5,4)]:
            v=(m*t)**2+3*(m*(d-2)+4*i)**2
            assert v%24==4 and isprime(v//4)
    print('Verified all 557 six-prime configurations.')
    if '--run' in sys.argv:
        with (HERE/'examples.csv').open() as f:
            old=''.join(r['d']+' '+r['t']+'\n' for r in csv.DictReader(f) if r['m']=='5')
        assert len(old.splitlines())==125
        with tempfile.TemporaryDirectory() as tmp:
            exe=Path(tmp)/'replicate'
            subprocess.run(['g++','-std=c++17','-O3','-fopenmp',str(HERE/'replicate.cpp'),
                            '-o',str(exe)],check=True)
            for args,target in [(['20000000',str(LOW)],old),([],fresh)]:
                out=subprocess.check_output([str(exe)]+args,text=True,
                        env={**os.environ,'OMP_NUM_THREADS':os.getenv('OMP_NUM_THREADS','4')})
                assert out==target
        print('Both windows independently regenerated.')


if __name__=='__main__':
    main()
