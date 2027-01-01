"""Sanity checks for local finite-element assembly and the saved independent solve."""
from nodal import matrices,base,np
from pathlib import Path
import unittest,csv

class TestNodal(unittest.TestCase):
    def test_constant(self):
        # A constant field has zero strain. The total area in the hyperbolic
        # metric and radiation integral are available analytically for a circle.
        H=6.
        K,C,M=matrices(None,3,8,5,H)
        self.assertLess(abs(K@np.ones(K.shape[0])).max(),1e-9)
        self.assertAlmostEqual(float(M.sum()),np.pi/6-.5/H,places=11)
        self.assertAlmostEqual(float((C-M).sum()),.5/H,places=11)
        for A in K,C,M:
            self.assertLess(abs(A-A.T).max(),1e-10)

    def test_reflection(self):
        # Reversing all controls should permute the same discrete matrices.
        a=[1.02,.92,.91,1.,.96,.85]
        q=matrices(a,3,6,4)
        r=matrices(a[::-1],3,6,4)
        rev=np.arange(13*25).reshape(13,25)[::-1].ravel()
        for left,right in zip(q,r):
            self.assertLess(abs(left-right[rev,:][:,rev]).max(),1e-9)

    def test_report(self):
        with Path(__file__).with_name('verification.csv').open() as f:
            data=list(csv.DictReader(f))
        fine=[r for r in data if r['degree']=='7' and r['seed']=='control' and r['error_hz']]
        self.assertEqual(len(fine),14)
        self.assertLess(max(abs(float(r['error_hz'])) for r in fine),1.e-3)
        self.assertLess(max(float(r['residual']) for r in data),1.e-7)

if __name__=='__main__': unittest.main()
