"""Read-only checks for the blind comparison. --full reruns one clean scan."""
import sys
sys.dont_write_bytecode = True
import argparse
from collections import Counter
from hashlib import sha256
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

import bounds
import horizon
import detector
import distance
import score
from score import CUTS, ROOT, TOL, rows, np
from summarize import cases, STEPS

PARTS = list(zip(CUTS, CUTS[1:]))
BANDS = [(10,6500), (1420,6500), *PARTS]
COUNTS = ('ref','accepted','matched','missed','unmatched','near_edge')


def plans_and_reference():
    for name in ('plan', 'guard_plan'):
        digest, path = (ROOT/(name+'.sha256')).read_text().split()
        assert path == name+'.md'
        assert sha256((ROOT/path).read_text().encode()).hexdigest() == digest
    t = np.loadtxt(ROOT/'reference.csv', skiprows=1)
    assert len(t)==6147 and min(np.diff(t))>.043
    assert np.searchsorted(t,CUTS).tolist()==[0,1000,2469,3993,5598,6147]
    old = np.loadtxt(ROOT.parents[1]/'lattice/spectra/zeros.csv', delimiter=',', skiprows=1)
    np.testing.assert_allclose(t[:1000],old[:,1],atol=1e-9,rtol=0)
    return t


def key(r):
    return r['case'], r['rule'], int(r['low']), int(r['high'])


def counts(r):
    return tuple(int(r[k]) for k in COUNTS)


def check_row(r, t):
    n, accepted, found, missed, unmatched, edge = counts(r)
    _,_,lo,hi = key(r)
    assert n == int(np.sum((t>=lo)&(t<hi)))
    assert min(counts(r))>=0 and n==found+missed and accepted==found+unmatched
    assert edge<=unmatched
    assert 0<=float(r['median'])<=float(r['p95'])<=float(r['worst'])<np.inf


def check_scans(t):
    raw = rows(ROOT/'results.csv')
    scores = {key(r):r for r in raw}
    runs = rows(ROOT/'runs.csv')
    scans = {(r['tag']+'_'+r['scheme'],int(r['mix'])):r for r in runs}
    names = {name for name,_ in scans}
    assert len(runs)==len(scans)==2*len(names)
    assert len(scores)==len(raw)==2*len(BANDS)*len(names)
    edge = Counter()
    for r in rows(ROOT/'edge.csv'):
        name,x,y,gap = r['case'],float(r['real']),float(r['height']),float(r['gap'])
        assert name in names and (0<x<.1 or .9<x<1) and 10<y<6500 and 0<=gap<np.inf
        assert int(r['passed']) in (0,1) and (not int(r['passed']) or gap<TOL)
        for lo,hi in BANDS:
            if lo<=y<hi:
                edge[name,'single',lo,hi]+=1
                edge[name,'paired',lo,hi]+=int(r['passed'])
    for name in names:
        a,b = (scans[name,i] for i in (1,2))
        for r in (a,b):
            assert int(r['nonunit'])==int(r['unresolved'])==0
        assert all(a[k]==b[k] for k in a if k not in ('found','mix'))
        for lo,hi in BANDS:
            for rule in ('single','paired'):
                idx = name,rule,lo,hi
                r = scores[idx]
                check_row(r,t)
                assert int(r['near_edge'])==edge[idx]
                if hi==6500 and lo in (10,1420):
                    parts = [counts(scores[name,rule,l,h]) for l,h in PARTS if l>=lo]
                    assert tuple(np.sum(parts,axis=0))==counts(r)
            p = scores[name,'paired',lo,hi]
            q = scores[name,'single',lo,hi]
            assert int(p['accepted'])<=int(q['accepted'])<=int(a['found'])
            assert int(p['accepted'])<=int(b['found'])
    for tag,grid,designs in [('clean','A',detector.SCHEMES),('dense','B',('original','golden'))]:
        for design in designs:
            name = tag+'_'+design
            assert scans[name,1]['grid']==grid
            for rule in ('single','paired'):
                r = scores[name,rule,10,6500]
                assert counts(r)==(6147,6147,6147,0,0,0) and float(r['worst'])<1e-9
    print(f'{len(names)} blind cases, {len(scans)} scans and both clean grids checked.')
    return scores, scans


def check_gains(scores,scans):
    for design,raw,paired in [('original',53,25),('spread',50,8),('ratio',53,18),('golden',49,0)]:
        tags = [f'gain{i}_{design}' for i in range(8)]
        for i,name in enumerate(tags):
            meta = scans[name,1]
            assert int(meta['seed'])==9100+i and float(meta['gain'])==1e-4
            assert float(meta['noise'])==0 and meta['grid']=='A'
        for rule,edge in [('single',raw),('paired',paired)]:
            total = np.sum([counts(scores[name,rule,10,6500]) for name in tags],axis=0)
            assert tuple(total)==(49176,49176+edge,49176,0,edge,edge), (design,rule,total)
    table = rows(ROOT/'sweep.csv')
    sweep = {(r['case'],int(r['millionths'])):r for r in table}
    gaps = {r['case']:r for r in rows(ROOT/'gaps.csv')}
    assert len(sweep)==len(table)==len(gaps)*len(STEPS)==len(list(cases()))*len(STEPS)
    for group,name,design in cases():
        previous = np.zeros(3)
        for step in STEPS:
            r = sweep[name,step]
            assert (r['group'],r['scheme'])==(group,design)
            v = np.array([int(r[k]) for k in ('matched','edge','displaced')])
            assert np.all(v>=previous)
            if step==1000:
                _,_,matched,_,extra,edge = counts(scores[name,'paired',10,6500])
                assert tuple(v)==(matched,edge,extra-edge)
            if gaps[name]['min_edge_gap']:
                assert bool(v[1])==(float(gaps[name]['min_edge_gap'])<step/1e6)
            else:
                assert not v[1]
            correct = int(scores[name,'single',10,6500]['matched'])-int(gaps[name]['unpaired_correct'])
            assert (v[0]==correct)==(float(gaps[name]['max_correct_gap'])<step/1e6)
            previous=v


def check_angles(scores):
    expected = dict(m1p1=546,m1p2=6147,m2p1=1370,m2p2=546,m2p3=6147,
                    fold12=6147,fold3=546,fold6=5454,fold5=791,fold4=6,foldgain=6147,
                    foldsine=541,tri6=6147,tri5=6147,tri4=1556,split5=791,skew5=6026)
    for tag,matches in expected.items():
        for rule in ('single','paired'):
            r = scores[tag+'_original',rule,10,6500]
            assert int(r['matched'])==matches and int(r['accepted'])==6147+(tag=='foldsine')
    for tag in ('m1p2','m2p3','fold12'):
        assert float(scores[tag+'_original','paired',10,6500]['worst'])<1e-9
    for tag in ('tri6','tri5'):
        assert float(scores[tag+'_original','paired',10,6500]['worst'])<TOL


def check_guard(t,scores):
    distance.control()
    table = rows(ROOT/'distance.csv')
    data = {key(r):r for r in table}
    assert len(data)==len(table)==64
    for r in table:
        check_row(r,t)
    for kind,expected,raw,paired in [('newshared',24441,30,12),('newtaps',24501,32,11)]:
        tags = [f'{kind}{i}_original' for i in range(4)]
        for rule,edge in [('single',raw),('paired',paired),('guarded_single',0),('guarded_pair',0)]:
            for name in tags:
                for lo in (10,1420):
                    r = data[name,rule,lo,6500]
                    base = scores[name,'single' if rule.endswith('single') else 'paired',lo,6500]
                    if rule.startswith('guarded'):
                        assert int(r['accepted'])<=int(base['accepted'])
                        assert int(r['matched'])==int(base['matched']) and not int(r['near_edge'])
                    else:
                        assert counts(r)==counts(base)
            total = np.sum([counts(data[name,rule,10,6500]) for name in tags],axis=0)
            assert tuple(total)==(24588,24588+edge,expected,24588-expected,24588-expected+edge,edge)


def check_windows():
    for filename,accepted in [('window.csv',7),('tapered_window.csv',8)]:
        data = rows(ROOT/filename)
        point = {}
        for r in data:
            grid,i,seed = r['grid'],int(r['edge']),int(r['seed'])
            a,b = (complex(float(r[k+'_real']),float(r[k+'_height'])) for k in ('first','second'))
            assert max(abs(a.real-i),abs(b.real-i))<.012
            assert max(abs(a.imag-14476.36),abs(b.imag-14476.36))<.125
            assert abs(abs(a-b)-float(r['distance']))<1e-11
            ok = 0<a.real<1 and 0<b.real<1 and abs(a-b)<TOL
            assert int(r['accepted'])==int(ok)
            if not seed:
                assert float(horizon.LOW)<a.imag<float(horizon.HIGH) and abs(a-b)<TOL and not ok
            point[grid,i,seed] = a,b,ok
        assert len(data)==len(point)==36
        for grid in 'AB':
            assert sum(v[2] for k,v in point.items() if k[0]==grid)==accepted
        for i in (0,1):
            for seed in [0,*range(9100,9108)]:
                a,b,ok = point['A',i,seed]
                c,d,other = point['B',i,seed]
                assert ok==other
                if not seed or filename=='tapered_window.csv':
                    assert max(abs(a-c),abs(b-d))<2e-9


def replay(scores,scans):
    with TemporaryDirectory() as folder:
        detector.detect(folder,'clean')
        for r in score.score(Path(folder)):
            old = scores[key(r)]
            assert counts(r)==counts(old)
            assert float(r['worst'])<1e-9
        for r in rows(Path(folder)/'runs.csv'):
            old = scans['clean_original',int(r['mix'])]
            assert r==old
    subprocess.run([sys.executable,'-B','reference.py','--check'],cwd=ROOT,check=True)


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Run without -O to enable numerical assertions.')
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--full',action='store_true')
    args=parser.parse_args()
    t = plans_and_reference()
    scores,scans = check_scans(t)
    check_gains(scores,scans)
    check_angles(scores)
    check_guard(t,scores)
    bounds.certify()
    horizon.certify()
    import view
    assert view.source()==(ROOT/'viewer.js').read_text()
    check_windows()
    if args.full:
        replay(scores,scans)
    print('Gain sweeps, spatial controls, guarded comparisons, separation bounds and windows verified.')
