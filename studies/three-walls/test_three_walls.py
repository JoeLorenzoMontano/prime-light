"""Check the saved run and recompute a small part of the driven experiment."""
import csv
from pathlib import Path
import unittest

import three_walls as study
import mpmath as mp
import numpy as np


def rows(name):
    with Path(__file__).with_name(name).open(newline='') as f:
        return [{key: float(value) for key, value in row.items()} for row in csv.DictReader(f)]


class WallTests(unittest.TestCase):
    def test_finest_modes(self):
        data = rows("three_walls.csv")
        shared = [500 * float(mp.im(mp.zetazero(i))) for i in range(1, 7)]
        for q, n_extra in [(1, 0), (2, 2), (3, 3)]:
            with self.subTest(q=q):
                modes = [r for r in data if r["nx"] == 24 and r["q"] == q]
                observed = sorted((r["frequency_hz"], r["decay"]) for r in modes)
                extra = [1000 * (2*j+1) * np.pi / np.log(q) for j in range(n_extra)]
                expected = sorted([(f, .75) for f in shared] + [(f, 1.) for f in extra])
                self.assertEqual(len(observed), len(expected))
                for (f, decay), (f_ref, decay_ref) in zip(observed, expected):
                    self.assertAlmostEqual(f, f_ref, delta=.001)
                    self.assertAlmostEqual(decay, decay_ref, delta=1e-5)

    def test_nominal_probes(self):
        for q, count in [(1, 11), (2, 14), (3, 15), (2.5, 17)]:
            with self.subTest(q=q):
                p = study.parts(study.Model(q**(-.5), 3.6, 17, 38), 11.5, 4, 1e-8)
                self.assertEqual(len(p[0]), count)
                a = abs(study.reflected(study.impedance(p, 1.)))
                self.assertEqual(study.diagnose(a[None, :])[0], 0 if q == 2.5 else q)

    def test_reported_counts(self):
        data = rows("two_probes.csv")
        self.assertEqual(len(data), 30)
        for row in data:
            self.assertEqual(sum(row[k] for k in ("reject", "label1", "label2", "label3")), 2000)
        for tol, correct, nearby in [(0.01, 6000, 11948), (0.05, 4026, 7936)]:
            nominal = [r for r in data if r["tolerance"] == tol and r["q"] != 2.5]
            for same_radius, expected in [(True, correct), (False, nearby)]:
                group = [r for r in nominal if (r["radius_factor"] == 1) == same_radius]
                self.assertEqual(sum(r[f"label{int(r['q'])}"] for r in group), expected)
        self.assertEqual(sum(r["reject"] for r in data if r["q"] == 2.5 and r["tolerance"] == .01), 2000)


if __name__ == "__main__":
    unittest.main()
