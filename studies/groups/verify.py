"""Read-only audit of the held-out groups. --full also repeats selected spectral sums."""
import argparse
import csv
import hashlib
import math
import subprocess
import sys
from pathlib import Path

sys.dont_write_bytecode = True
import numpy as np

ROOT = Path(__file__).resolve().parent
ARCHIVE = ROOT/'archive'
CASES = {'forty': (60000, [40,37,29,19,10,4,1], 8000, 2812),
         'six': (50000, [6,5,3,1], 5334, 1888)}


def manifest(file, expected):
    entries = [line.split() for line in file.read_text().splitlines()]
    assert sorted(name for _,name in entries) == sorted(expected)
    for digest,name in entries:
        assert hashlib.sha256((file.parent/name).read_text().encode()).hexdigest() == digest


def read(name):
    return np.genfromtxt(ARCHIVE/(name+'.csv'), names=True, delimiter=',', dtype=None, encoding='utf8')


def eligible(start,stop):
    return np.array([n for n in range(start,stop+1) if math.gcd(n,60)==1])


def reverse_check(v,bits,w):
    """Independently exhaust all final words, forcing earlier bits backwards."""
    d = len(w)-1
    words = np.arange(1<<d)
    table = ((words[:,None] >> np.arange(d)) & 1) @ w[1:]
    live = words.copy()
    for target in np.rint(v[::-1]).astype(int):
        left = target-table[live]
        valid = (left==0)|(left==1)
        live = (live[valid]*2+left[valid]) % (1<<d)
        if not len(live):
            return 0
    if len(live)==1:
        assert live[0] == np.dot(bits[:d],1<<np.arange(d))
    return len(live)


def min_cost(v,w):
    """Backward Bellman costs for the scrambled control, with free endpoints."""
    d = len(w)-1
    states = np.arange(1<<d)
    subtotal = ((states[:,None] >> np.arange(d)) & 1) @ w[:-1]
    cost = np.zeros(len(states))
    for target in v[::-1]:
        c = target-subtotal
        cost = np.minimum(c*c + cost[:len(cost)//2].repeat(2),
                          (c-1)**2 + cost[len(cost)//2:].repeat(2))
    return min(cost)


def verify_group(name,prime,full):
    stop,h,size,expected = CASES[name]
    w = np.array(h[:0:-1]+h)
    r = len(h)-1
    data,bits = read(name),read('bits_'+name)
    n = eligible(30001,stop)
    assert len(n)==size and np.array_equal(n,data['n']) and np.array_equal(n,bits['n'])
    assert sum(prime[n])==sum(prime[30001:stop+1])==expected
    assert np.array_equal(bits['point'],data['point']>.5)
    assert np.array_equal(bits['hann'],data['hann']>.75)
    assert np.max(abs(data['raw']-data['powers']-data['induced']-data['estimate']))<2.1e-11
    assert np.max(abs(data['grid_b']-data['estimate']))<1e-8
    truth = prime[n[:,None]+60*np.arange(-r,r+1)] @ w
    error = abs(data['estimate']-truth)
    assert max(error)<.5 and max(abs(data['grid_b']-truth))<.5

    paths = read('paths')
    paths = paths[paths['group']==name]
    assert len(paths)==48
    for a in eligible(1,59):
        ix = np.flatnonzero(n%60==a)
        assert np.all(np.diff(n[ix])==60)
        for source,label in [('estimate','path'),('grid_b','grid_b'),('scrambled','scrambled')]:
            row, = paths[(paths['residue']==a)&(paths['record']==source)]
            v = data[source][ix[r:-r]]
            b = bits[label][ix]
            assert np.isin(b,[0,1]).all()
            assert (row['slots'],row['equations'])==(len(ix),len(v))
            found = np.correlate(b,w,'valid')
            conflicts = np.count_nonzero(found!=np.rint(v))
            assert conflicts==row['rounded_conflicts']
            cost = sum((v-found)**2)
            assert math.isclose(cost,row['cost'],rel_tol=1e-10)
            assert reverse_check(v,b,w)==row['solutions']==int(label!='scrambled')
            if label=='scrambled':
                assert conflicts>0 and math.isclose(cost,min_cost(v,w),rel_tol=1e-10)
            else:
                # Hitting each nearest integer minimizes every squared residual.
                assert conflicts==0 and np.array_equal(b,prime[n[ix]])

    scores = read('scores')
    scores = scores[scores['group']==name]
    assert sorted(scores['method'])==sorted(['path','grid_b','point','hann','scrambled','none','all'])
    for row in scores:
        key = row['method']
        pred = np.full(size,key=='all') if key in ('all','none') else bits[key].astype(bool)
        fp,fn = int(sum(pred & ~prime[n])), int(sum(~pred & prime[n]))
        assert tuple(row.tolist()[2:])==(size,expected,fp,fn,fp+fn)
    blocks=read('blocks')
    blocks=blocks[blocks['group']==name]
    assert list(blocks['low'])==list(range(30001,stop,1000))
    for row in blocks:
        ix = (n>=row['low']) & (n<=row['high'])
        assert row['high']==row['low']+999 and sum(ix)==row['candidates']
        assert sum(prime[n[ix]])==row['primes'] and abs(max(error[ix])-row['max_error'])<1e-10
        for key in ('path','point','hann','scrambled'):
            assert sum(bits[key][ix]!=prime[n[ix]])==row[key]

    if full:
        from generate import compute
        idx = np.unique([0,1,size//4,size//2,size-1,error.argmax(),
                         abs(data['powers']).argmax(),abs(data['induced']).argmax()])
        a,b,s = [compute((name,tag,control,n[idx])) for tag,control in
                 [('A',False),('B',False),('A',True)]]
        saved = np.column_stack([data[col][idx] for col in data.dtype.names[1:]])
        np.testing.assert_allclose(np.c_[a,b[:,3],s],saved,rtol=0,atol=1e-8)
    print(f'{name}: {size} eligible, {expected} primes, maximum error {max(error):.9f}, both grids unique.')


def verify(full):
    if not __debug__:
        raise RuntimeError('Run without -O so that the checks are enabled')
    manifest(ROOT/'plan.sha256',['plan.md'])
    for name,prefix in [('predictions',''),('bits','bits_')]:
        manifest(ARCHIVE/(name+'.sha256'),[prefix+g+'.csv' for g in CASES])
    a,b=[np.loadtxt(ROOT/f'low_{tag}.csv',delimiter=',',skiprows=1) for tag in 'AB']
    assert a.shape==(50,2) and np.all((a[:,1]>0)&(a[:,1]<=10))
    np.testing.assert_allclose(a,b,rtol=0,atol=1e-9)
    # Only the grader sees these labels.
    prime = np.ones(61001,dtype=bool)
    prime[:2] = False
    for p in range(2,math.isqrt(len(prime))+1):
        prime[2*p::p]=False
    bases=read('bases')
    assert np.array_equal(bases['n'],eligible(7,300))
    assert np.array_equal(bases['hann']>.75,prime[bases['n']])
    for group in CASES:
        verify_group(group,prime,full)
    import view
    assert view.source()==(ROOT/'viewer.js').read_text()
    with (ROOT/'ordinary.csv').open() as f:
        clean=list(csv.DictReader(f))
    assert [(r['group'],r['stop']) for r in clean]==[('forty','4600'),('six','3800')]
    assert all(r['heights']=='6147' and r['solutions']=='1' and float(r['max_error'])<.17
               and r['wrong_labels']==r['wrong_inner_totals']==r['early_errors']=='0' for r in clean)
    with (ROOT/'stress.csv').open() as f:
        stress=list(csv.DictReader(f))
    assert len(stress)==52 and all(row['early_errors']=='0' for row in stress)
    assert len(set((r['case'],r['rule'],r['group']) for r in stress))==52
    for method in ['paired','guarded_single']:
        subset=[r for r in stress if r['case'].startswith('new') and r['rule']==method and r['group']=='forty']
        assert len(subset)==8
        wrong=[int(r['first']) for r in subset if r['errors']!='0']
        assert wrong==([4600]*3 if method=='paired' else [])
        if method=='guarded_single':
            assert all(r['solutions']=='1' for r in subset)
    assert sum(int(r['errors']) for r in stress)==3
    if full:
        subprocess.run([sys.executable,'-B','ordinary.py','--check'],cwd=ROOT,check=True)
    subprocess.run([sys.executable,'-B','unique.py'],cwd=ROOT,check=True)
    subprocess.run([sys.executable,'-B','margin.py','--check'],cwd=ROOT,check=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--full',action='store_true')
    verify(parser.parse_args().full)
