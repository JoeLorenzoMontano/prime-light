"""Fast independent checks. --full regenerates the sweeps and noise tests in memory."""
import csv
from itertools import product
from pathlib import Path
import math
import subprocess
import sys
import numpy as np
import run
import design
import phase_check

ROOT = Path(__file__).resolve().parent


def rows(path, fresh):
    with (ROOT/path).open() as f:
        for expected, got in zip(csv.DictReader(f),fresh,strict=True):
            assert expected.keys()==got.keys()
            for key, val in got.items():
                if isinstance(val, (float, np.floating)):
                    assert math.isclose(float(expected[key]),val,rel_tol=1e-5,abs_tol=3e-8), (key,expected,got)
                else:
                    assert str(val)==expected[key], (key,expected,got)


def small():
    design.exact()
    subprocess.run([sys.executable,'-B',str(ROOT/'residue_certificate.py')],check=True)
    for limit in [3,5,7,45,183,201]:
        n = np.arange(3,limit+1,2)
        sigma,prime = run.answers(limit)
        for k,j in enumerate(n):
            divs = [i for i in range(1,j+1) if j%i==0]
            assert sum(divs)==sigma[k] and (len(divs)==2)==prime[k]
        s,t = run.modes(limit)
        assert t[-1] <= limit//2 < t[-1]+len(t)
        for shape in [*run.SHAPES.values(),*design.PAIR.values()]:
            pos = 3.5/(4*math.sqrt(limit))*shape
            actual = run.field(limit,shape,3.5)
            # Direct ordered quartets, without a transform.
            exact = np.zeros(limit//2+1)
            c = np.cos(pos[:,None]*s)
            for a,b,d,e in product(range(len(t)),repeat=4):
                j = t[a]+t[b]+t[d]+t[e]
                if j<len(exact):
                    exact[j] += c[0,a]*c[1,b]*c[2,d]*c[3,e]
            np.testing.assert_allclose(actual,exact[1:],atol=1e-9)
    for k in range(0,80):
        phase_check.check(6*k+1)
    assert run.modes(run.N)[1][-1]==499500
    print('Direct sums agree with the ring simulation. Exact moment and phase checks passed.')


if __name__=='__main__':
    small()
    if '--full' in sys.argv:
        rows('results.csv',run.sweep())
        rows('follow.csv',design.follow())
        for script,args in [('gain/calibration.py',['--check']),('phase_check.py',[]),
                            ('geometry384/check.py',[]), ('phase_range.py',[]), ('periodic.py',['--check'])]:
            subprocess.run([sys.executable,'-B',str(ROOT/script),*args],check=True)
        print('Full triangular wave checks passed.')
