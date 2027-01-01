"""Sanity checks for local finite-element assembly and the saved independent solve."""
from nodal import matrices,speed,np
from scipy.integrate import quad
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

    def test_law(self):
        # A flat base lets us integrate the variable mass independently.
        law=(.96,.12,-.07)
        H=6.
        c=np.ones(6)
        K,C,M=matrices(c,3,10,5,H,law=law)
        area=quad(lambda y:.5*np.exp(-2*(.96*np.log(y)+.12*np.log(y)**2-.07*np.log(y)**3)),1.,H)[0]
        self.assertAlmostEqual(float(M.sum()),area,places=11)
        self.assertEqual(K.shape,(16*50+1,16*50+1))
        self.assertEqual((C-M).nnz,1)
        self.assertAlmostEqual(float((C-M)[-1,-1]),.5/speed(H,law),places=12)
        self.assertLess(abs(K@np.ones(K.shape[0])).max(),1e-9)

    def test_reflection(self):
        # Reversing all controls should permute the same discrete matrices.
        a=[1.02,.92,.91,1.,.96,.85]
        q=matrices(a,3,6,4)
        r=matrices(a[::-1],3,6,4)
        rev=np.r_[np.arange(13*24).reshape(13,24)[::-1].ravel(),13*24]
        for left,right in zip(q,r):
            self.assertLess(abs(left-right[rev,:][:,rev]).max(),1e-9)

    def test_report(self):
        with Path(__file__).with_name('verification.csv').open() as f:
            data=list(csv.DictReader(f))
        fine=[r for r in data if r['degree']=='7' and r['seed']=='control' and r['error_hz']]
        self.assertEqual(len(fine),14)
        self.assertLess(max(abs(float(r['error_hz'])) for r in fine[:8]),1.e-5)
        # The finite common outlet visibly shifts the last two modes.
        self.assertAlmostEqual(float(fine[-1]['error_hz']),.18174,places=3)
        self.assertLess(max(float(r['residual']) for r in data),1.e-7)
        self.assertEqual({float(r['H']) for r in data},{6.})

    def test_comparison(self):
        with Path(__file__).with_name('comparison.csv').open() as f:
            rows=list(csv.DictReader(f))
        for key in ('circle','power','flex'):
            case=[r for r in rows if r['family']==key]
            self.assertEqual([int(r['mode']) for r in case],list(range(1,15)))
            self.assertLess(max(abs(float(r['nodal_minus_legendre_hz'])) for r in case),.01)

if __name__=='__main__': unittest.main()
