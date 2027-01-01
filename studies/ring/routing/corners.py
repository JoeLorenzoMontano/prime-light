"""Euclidean corner responses. The modular comparison starts after diagonalization."""
from collections import Counter
from itertools import permutations, product

import numpy as np

from probe import U, M, HERE, TRIALS, basis, valid_count, period
import argparse
import csv


def response(points):
    # Normalized free-space three-dimensional heat kernel at diffusivity*time = 1/2.
    delta = points[:, None, :] - points[None, :, :]
    return np.exp(-.5*np.sum(delta*delta, axis=2))


def collect():
    bits = np.array(list(product((0, 1), repeat=3)))
    points = bits * np.array([1., 1.5, 2.])
    matrix = response(points)
    w, v, s = basis(matrix)
    assert np.min(np.diff(w)) > .07
    assert np.max(abs(v-s/np.sqrt(8))) < 1.e-12
    cube = np.linalg.eigvalsh(response(bits))
    assert len(np.unique(cube.round(11))) == 4

    # Compare the geometric results with ordinary ascending units mod 24.
    labels = 1 + bits @ [12, 6, 4]
    assert np.array_equal(labels, U)
    assert np.array_equal(labels, np.prod([13, 7, 5]**bits, axis=1) % M)
    assert valid_count(s) == 8
    found = [dict(eigenvalue=e, discriminant=period(a)*a[-1],
                  **{f'sign_{u}': j for u, j in zip(U, a)}) for e, a in zip(w, s)]
    scores = Counter(valid_count(s[:, (0,)+p]) for p in permutations(range(1,8)))
    assert scores[8] == 168 and sum(scores.values()) == 5040
    assignments = [dict(valid_rows=k, assignments=scores[k]) for k in sorted(scores)]

    # Displace each detector independently on every axis, keeping the label assignment.
    rng = np.random.default_rng(2402)
    stress = []
    for sd in (0., .001, .003, .01, .03, .10):
        counts = []
        for _ in range(TRIALS):
            shifted = points + sd*rng.normal(size=points.shape)
            counts.append(valid_count(basis(response(shifted))[2]))
        stress.append(dict(position_sd=sd, trials=TRIALS,
                           all_eight=counts.count(8), mean_valid=np.mean(counts)))
    return dict(corners=found, assignments=assignments, jitter=stress)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    for name, rows in collect().items():
        path = HERE / f'{name}.csv'
        if args.check:
            saved = np.loadtxt(path, delimiter=',', skiprows=1)
            actual = np.array([list(row.values()) for row in rows])
            np.testing.assert_allclose(saved, actual, atol=1e-10, rtol=1e-10)
            print(path.name, 'verified')
        else:
            with path.open('w', newline='') as f:
                out = csv.DictWriter(f, fieldnames=rows[0], lineterminator='\n')
                out.writeheader()
                out.writerows(rows)
            print(path.name, 'written')
