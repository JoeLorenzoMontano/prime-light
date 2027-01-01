"""Regression checks on the stored rectangular-pulse simulations."""
from pathlib import Path
import unittest

from bench import modes, read
from poles import predict
import numpy as np

ROOT = Path(__file__).resolve().parent


def compare(trace, extra_nf):
    t, voltage, rate, _ = read(ROOT / trace)
    fitted = modes(t, voltage, rate).imag * 1000
    z = predict(ROOT / 'branches.csv', extra_nf=extra_nf)
    selected = (z.imag >= 5) & (z.imag <= 16) & (z.real > -1.5) & (z.real < 0)
    predicted = np.sort(z.imag[selected]) * 1000
    return fitted, predicted


class PulseControls(unittest.TestCase):
    def test_nominal_trace_matches_component_frequencies(self):
        fitted, predicted = compare('full.csv', 0)
        self.assertEqual((len(fitted), len(predicted)), (4, 4))
        np.testing.assert_allclose(fitted, predicted, atol=1, rtol=0)

    def test_detuned_trace_exposes_extra_candidate(self):
        # Reproduce the known limitation of this fit window and estimator.
        # Revisit the expected counts when the estimator changes.
        fitted, predicted = compare('detuned.csv', 6.8)
        self.assertEqual((len(fitted), len(predicted)), (6, 5))


if __name__ == '__main__':
    unittest.main()
