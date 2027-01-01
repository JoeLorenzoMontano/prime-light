"""Check the stored results with direct cosine sums, quadrature and trial division."""
import csv
import math
import windows as w
import numpy as np


def rows(name):
    with (w.BASE / name).open() as f:
        return list(csv.DictReader(f))


def prime(n):
    return n >= 2 and all(n % i for i in range(2, math.isqrt(n) + 1))


def verify():
    # Split the quadrature at the Bartlett corner.
    x, a = np.polynomial.legendre.leggauss(64)
    u = np.concatenate([(1+x)/4, (3+x)/4])
    for r in (0, np.pi, 2*np.pi, 6.75917, 47):
        numeric = w.weights(u) @ (np.cos(r*u) * np.tile(a/4, 2))
        analytic = [w.kernel(k, r) for k in w.KIND]
        np.testing.assert_allclose(analytic, numeric, atol=1e-13, rtol=0)

    chamber = np.loadtxt(w.BASE/'chamber.txt')
    fourier = np.loadtxt(w.BASE/'fourier.txt')
    np.testing.assert_allclose(chamber, fourier[:1000], atol=1e-8, rtol=0)
    n = np.arange(2, 5001)
    p = np.array([prime(i) for i in range(5003)])
    trials, focus = rows('prefixes.csv'), rows('pair419.csv')
    assert len(trials) == len(focus) == 300
    for kind, twins, exact in [('Hann', 100, 94), ('Bartlett', 100, 61), ('uniform', 31, 0)]:
        sample = [d for d in trials if d['window'] == kind]
        assert [int(d['N']) for d in sample] == list(range(100, 10001, 100))
        assert sum(d['first_type'] == 'twin' for d in sample) == twins
        assert sum(d['two_line_first'] == d['first_error'] for d in sample) == exact
    for t, f in zip(trials, focus):
        m, kind = int(t['N']), t['window']
        assert (m, kind) == (int(f['N']), f['window'])
        h = (chamber if m <= 1000 else fourier)[:m]
        assert float(t['T']) == h[-1] == float(f['T'])
        i = int(t['first_error'])
        twin = p[i] and (p[i-2] or p[i+2])
        assert (t['first_type'] == 'twin') == twin
        assert (float(t['score']) > .75) != p[i]
        assert int(t['two_line_agrees']) == int(t['two_line_first'] == t['first_error'])
        if m in (1000, 10000):
            # Independent unbatched sums up to and including the first error.
            v = h / h[-1]
            weights = {'Hann': 2*np.sin(np.pi*v)**2,
                       'Bartlett': 4*np.minimum(v, 1-v),
                       'uniform': np.ones(m)}[kind]
            q = n[:max(421, i)-1]
            y = -2*np.pi*np.sqrt(q)/(h[-1]*np.log(q))
            for j in range(0, len(q), 100):
                b = slice(j, j + 100)
                y[b] *= np.sum(np.cos(np.outer(np.log(q[b]), h))*weights, axis=1)
            np.testing.assert_allclose(y[417:420], [float(f['score'+str(k)]) for k in range(419,422)], atol=1e-10, rtol=0)
            assert q[np.flatnonzero((y > .75) != p[q])[0]] == i
    print('Verified kernels, 300 summary rows and independent 1,000 and 10,000 tone sums.')


if __name__ == '__main__':
    verify()
