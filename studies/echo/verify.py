"""Read-only consistency checks. --full repeats two physical scans in memory.

Finite windings and the stored line reference cannot certify completeness. In
particular the opposed control includes unresolved candidates near collisions.
"""
import sys
sys.dont_write_bytecode = True
import argparse
import hashlib
from wave import ROOT, PI, csv, np
from scipy.spatial import cKDTree


def rows(name):
    with (ROOT / (name + '.csv')).open() as src:
        return list(csv.DictReader(src))


def positions(name):
    x, t = np.loadtxt(ROOT / (name + '.csv'), delimiter=',', skiprows=1).T
    assert np.isfinite(x).all() and np.all(np.diff(t) >= 0) and 10 < t[0] < t[-1] < 1420, name
    return x + 1j*t


def distances(x, y):
    xy = lambda z: np.column_stack((z.real, z.imag))
    return cKDTree(xy(y)).query(xy(x))[0]


def scans(ref):
    data = {r['case']: r for r in rows('scans')}
    assert set(data) == {'antipode', 'third', 'wrong_delay', 'wrong_angle'}
    for name, k, q, tol in [('antipode', 2, 2, 1e-8), ('third', 3, 3, 1e-5),
                            ('longer', 3, 3, 1e-8), ('wrong_delay', 1.91, 2, 1e-8),
                            ('wrong_angle', 2, None, 1e-8)]:
        z = positions(name)
        for x, scale in enumerate((k, q)):
            if scale is None:
                continue
            t = np.arange(1, 300) * (2*PI/np.log(scale))
            expected = x + 1j*t[(t > 10) & (t < 1420)]
            np.testing.assert_allclose(z[abs(z.real-x) < 1e-5], expected, rtol=0, atol=tol)
        if q is None:
            assert min(distances(ref, z)) > 1e-5
        else:
            inside = (abs(z.real) > 1e-5) & (abs(z.real-1) > 1e-5)
            np.testing.assert_allclose(z[inside], ref, rtol=0, atol=tol)
        if name == 'longer':
            continue
        row = data[name]
        assert int(row['total']) == len(z) and int(row['negative_windings']) == 0
        if name.startswith('wrong'):
            assert float(row['overlap']) < .8 and abs(float(row['weight'])-.5) > .03
        else:
            speed = 1.37 if q == 3 else 1.
            center = .5*np.log(PI/speed) - np.log(q)
            np.testing.assert_allclose([float(row[j]) for j in ('weight','center','overlap')],
                                       [.5, center, 1.], rtol=0, atol=1e-8)


def banks(ref):
    for grid in 'AB':
        bank = rows('bank_'+grid)
        assert {r['case'] for r in bank} == {'three','five','asymmetric','opposed'}
        for row in bank:
            case = row['case']
            z = positions(case+'_'+grid)
            inner = (z.real > 1e-7) & (z.real < 1-1e-7)
            edge = (abs(z.real) < 1e-7) | (abs(z.real-1) < 1e-7)
            off = abs(z.real-.5) > 1e-5
            assert row['grid'] == grid
            for k, v in dict(total=len(z), interior=sum(inner), edges=sum(edge),
                             others_inside=sum(inner & off)).items():
                assert int(row[k]) == v, (case, grid, k)
            if case != 'asymmetric':
                assert max(abs(float(row['weight'])-.5), abs(float(row['overlap'])-1)) < 1e-8
            f = lambda k: k+1-k**z-k**(1-z)
            factor = {'three': f(2), 'five': f(2)+f(3), 'asymmetric': 2*2**z-1-3**z,
                      'opposed': f(2)-.11*f(3)}[case]
            if case == 'opposed':
                # Both stored runs have a negative winding. Only count well-separated
                # off-axis candidates that also satisfy the independent factor.
                confirmed = inner & (abs(z.real-.5) > .01) & (abs(factor) < 1e-8)
                assert sum(confirmed) == 64 and sum(distances(ref, z) < 1e-5) >= 995
                assert int(row['negative_windings']) >= 0
                continue
            assert int(row['negative_windings']) == 0 and sum(edge) == (310 if case=='three' else 0)
            np.testing.assert_allclose(z[inner], ref, rtol=0, atol=1e-8)
            assert max(abs(factor[~inner])) < 1e-8
            if case == 'three':
                assert max(distances(positions('antipode'), z)) < 1e-8


def diagnostics():
    from guard import parameter, cert
    guard = rows('guard')
    assert {(r['design'], int(r['top'])) for r in guard} == {
        (s, t) for s in ('natural','golden','tuned','locked') for t in (1420,1500,10000)}
    for row in guard:
        name, top = row['design'], int(row['top'])
        ratio = parameter(name)
        expected = dict(scale=float(2**ratio), **cert(ratio, top))
        for key, v in expected.items():
            assert np.isclose(float(row[key]), v, rtol=1e-9, atol=1e-35), (name, top, key)
        if name == 'natural' and top == 1420:
            delta, t = expected['outside_by'], expected['near_height']
            for tag in 'AB':
                pair = np.array([-delta, 1+delta]) + 1j*t
                assert max(distances(pair, positions('five_'+tag))) < 1e-8
    cells = rows('cells')
    for order, expected in [(2, [4,22,100,374,989]), (4, [38,183,797,1000,1000])]:
        group = [r for r in cells if int(r['order']) == order]
        assert [int(r['cells']) for r in group] == [512*4**j for j in range(5)]
        assert [int(r['matched_001']) for r in group] == expected
        assert all(0 <= int(r['matched_1e5']) <= int(r['matched_001']) for r in group)
        assert np.all(np.diff([float(r['worst']) for r in group]) < 0)
    noise = rows('noise')
    for level in (.0001, .001, .01):
        group = [r for r in noise if float(r['noise']) == level]
        assert [int(r['seed']) for r in group] == list(range(114,126))
        assert all(abs(float(r['weight'])-.5) < level and .99 < float(r['overlap']) <= 1 for r in group)


def pair_checks():
    from guard import mixture_gap
    from view import build
    assert abs(mixture_gap(1420)-.0017845442277125124)<1e-13
    assert abs(mixture_gap(10000)-.0000373051395336844)<1e-13
    table = rows('pair')
    keys = [(r['grid'], r['candidate'], float(r['rms'])) for r in table]
    assert len(keys) == 48 and set(keys) == {
        (grid, name, level) for grid in 'AB' for name in ('left','right','above','below')
        for level in (0.,1e-8,1e-7,1e-6,1e-5,1e-4)}
    for r in table:
        assert int(r['trials']) == int(r['resolved']) == 512
        outside = r['candidate'] in ('left','right')
        expected = 0 if outside else 512
        assert int(r['both_inside_close']) == int(r['close']) == expected
        assert (float(r['median_gap']) > .001) == outside
        if not outside:
            assert int(r['first_within_001']) == int(r['second_within_001']) == 512
    assert build()['pair'] == [[n,0,2048] for n in (0,0,0,0,66,858)]


def repeat():
    from scan import record, measure, difference, locate, mirror
    lag = round(np.log(3)/.00032)
    h = np.log(3)/lag
    u = h*np.arange(-int(np.ceil(6.1/h)), int(np.ceil(5.25/h))+lag+1)
    for name, rec in [('antipode', record()), ('longer', (u, measure(u, 2*PI/3, speed=1.37), lag))]:
        x, f = difference(rec)
        z, bad, _ = locate(x, f)
        stored = positions(name)
        assert not bad and len(z) == len(stored)
        assert max(distances(z, stored)) < 1e-8 and max(distances(stored, z)) < 1e-8
        assert abs(mirror(x, f)[0]-.5) < 1e-8
    print('Recomputed antipode and longer third-angle scans in memory.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--full', action='store_true')
    args = parser.parse_args()
    assert hashlib.sha256((ROOT/'design.txt').read_text().encode()).hexdigest() == (ROOT/'design.sha256').read_text().split()[0]
    ref = .5+1j*np.loadtxt(ROOT.parent/'lattice'/'spectra'/'zeros.csv', delimiter=',', skiprows=1)[:,1]
    assert len(ref) == 1000
    from view import source
    assert source() == (ROOT/'data.js').read_text()
    scans(ref)
    banks(ref)
    diagnostics()
    pair_checks()
    print('Echo scans, controls, filter factors, guard, cell, calibration and noise summaries verified.')
    if args.full:
        repeat()
