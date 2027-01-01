"""Recover eight sign vectors from simulated measurements, with routing controls."""
from pathlib import Path
import argparse
import csv
import math

import numpy as np


HERE = Path(__file__).resolve().parent
M = 24
U = np.array([j for j in range(M) if math.gcd(j, M) == 1])
PRODUCT = np.multiply.outer(U, U) % M
SUM = np.add.outer(U, U) % M
INDEX = np.searchsorted(U, PRODUCT)
TRIALS = 500
SEED = 2401


def probes(t, modes=64):
    """Heat above the mean and scaled negative gradient on the radius-one circle."""
    k = np.arange(1, modes + 1)[:, None]
    theta = (2*np.pi/M)*k*np.arange(M)
    weight = 2*np.exp(-t*k*k)
    heat = (weight*np.cos(theta)).sum(axis=0)
    slope = (np.sqrt(2*t)*k*weight*np.sin(theta)).sum(axis=0)
    return heat, slope


def matrix(t, route=PRODUCT):
    heat, slope = probes(t)
    return (heat + slope)[route]


def basis(x):
    w, v = np.linalg.eigh(x)
    v = v.T
    v *= np.where(v[:, :1] < 0, -1, 1)
    signs = np.where(v < 0, -1, 1)
    return w, v, signs


def admissible(s):
    return (s[0] == 1 and np.array_equal(s[INDEX], np.outer(s, s)))


def period(s):
    for d in range(1, M+1):
        if M % d == 0 and len(set(zip(U % d, s))) == len(set(U % d)):
            return d
    raise ValueError("Cannot infer the conductor")


def valid_count(signs):
    return len({tuple(s) for s in signs if admissible(s)})


def leakage(x, v):
    y = v @ x @ v.T
    return np.linalg.norm(y - np.diag(np.diag(y))) / np.linalg.norm(y)


def gap(t):
    w = np.linalg.eigvalsh(matrix(t))
    return min(np.diff(w)) / np.linalg.norm(w)


def collect():
    # Select using a conditioning statistic alone. Signs are never supplied.
    times = np.arange(10, 41)/100
    t = max(times, key=gap)
    x = matrix(t)
    eigen, vectors, signs = basis(x)
    assert valid_count(signs) == len(U)
    assert np.max(abs(vectors - signs/np.sqrt(len(U)))) < 1e-11
    assert np.array_equal(signs @ signs.T, len(U)*np.eye(len(U)))
    assert np.max(abs(np.array(probes(t)) - np.array(probes(t, 128)))) < 1e-13

    states = []
    for w, v, s in zip(eigen, vectors, signs, strict=True):
        d = period(s)
        states.append(dict(time=t, eigenvalue=w, period=d, discriminant=d*s[-1],
                           **{f'sign_{u}': a for u, a in zip(U, s)}))
    assert len({r['discriminant'] for r in states}) == len(U)

    controls = []
    rng = np.random.default_rng(SEED)
    even, odd = probes(t)
    for name, A in [('heat', even[PRODUCT]), ('gradient', odd[PRODUCT]),
                    ('both', x), ('additive', matrix(t, SUM)),
                    ('random_product', rng.normal(size=M)[PRODUCT])]:
        w, v, s = basis(A)
        simple = min(np.diff(w)) > 1e-10*np.linalg.norm(w)
        controls.append(dict(test=name, rank=np.linalg.matrix_rank(A, tol=1e-10),
                             distinct_signs=valid_count(s) if simple else '',
                             relative_off_diagonal=leakage(A, vectors)))
    assert [r['rank'] for r in controls[:3]] == [4, 4, 8]
    assert controls[-1]['distinct_signs'] == 8
    assert controls[3]['relative_off_diagonal'] > 0.1
    for t2 in (.11, .18, .32, .7, 1.):
        for label, route in [('product', PRODUCT), ('sum', SUM)]:
            y = matrix(t2, route)
            if label == 'product':
                assert leakage(y, vectors) < 1e-11
            controls.append(dict(test=f'{label}_t{t2:.2f}', rank=np.linalg.matrix_rank(y, tol=1e-10),
                                 distinct_signs=valid_count(basis(y)[2]),
                                 relative_off_diagonal=leakage(y, vectors)))

    rms = np.sqrt(np.mean(x*x))
    stability = []
    for eps in (0., .001, .003, .01, .03, .10, .3):
        for kind in ('shared_probe', 'independent_path'):
            counts = []
            for _ in range(TRIALS):
                if kind == 'shared_probe':
                    noise = rng.normal(size=M)[PRODUCT]
                else:
                    # Unit variance for each independent entry on and above diagonal.
                    a = np.triu(rng.normal(size=x.shape))
                    noise = a + np.triu(a, 1).T
                counts.append(valid_count(basis(x + eps*rms*noise)[2]))
            stability.append(dict(kind=kind, relative_sd=eps, trials=TRIALS,
                                  all_eight=counts.count(len(U)), mean_valid=np.mean(counts)))
    assert all(r['all_eight'] == TRIALS for r in stability if r['kind'] == 'shared_probe')
    return {'signs': states, 'controls': controls, 'noise': stability}


def main(check):
    for name, rows in collect().items():
        path = HERE / f'{name}.csv'
        if check:
            with path.open(newline='') as f:
                old = list(csv.DictReader(f))
            for measured, saved in zip(rows, old, strict=True):
                assert measured.keys() == saved.keys()
                for k, value in measured.items():
                    if isinstance(value, str):
                        assert value == saved[k]
                    else:
                        assert math.isclose(float(saved[k]), value, rel_tol=1e-9, abs_tol=1e-10)
        else:
            with path.open('w', newline='') as f:
                w = csv.DictWriter(f, fieldnames=rows[0], lineterminator='\n')
                w.writeheader()
                w.writerows(rows)
        print(path.name, 'verified' if check else 'written')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--check', action='store_true')
    main(parser.parse_args().check)
