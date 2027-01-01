"""Run with python -m unittest -v from this directory."""
import unittest
from control import np, TOP, flat, select, poles, pencil
from experiment import GRIDS

class TestControl(unittest.TestCase):
    def test_strict_gate(self):
        z = np.array([-.8+5j,-.6+6j,-.61+7j,-1.49+8j,-1.5+9j])
        np.testing.assert_array_equal(select(z), z[2:4])

    def test_weak_form(self):
        c = [.58,.61,1.1,1.3,.96,.77]
        k,m = pencil(c,5,9)
        np.testing.assert_allclose(k,k.T,atol=1e-9)
        np.testing.assert_allclose(m,m.T,atol=1e-11)
        self.assertAlmostEqual(m[0,0],.5*(TOP-np.mean(c)),places=10)
        self.assertLess(max(abs(k[0])),1e-10)
        self.assertGreater(np.min(np.linalg.eigvalsh(m)),0)

    def test_exact_flat(self):
        for c in (.55,1.,1.4):
            z = select(flat(c))[:14]
            r = np.sqrt(z*(z+1))
            self.assertLess(max(abs(r*np.tanh((TOP-c)*r)+z)),2e-11)
            v = poles([c]*6,*GRIDS[1])
            self.assertLess(max(v.real),1.e-8)
            self.assertLess(max(abs(z-select(v)[:14])),5e-6)

    def test_flat_rectangles_and_bound(self):
        # Sample the derived pole rectangles and check the numerical constants.
        from experiment import TRAIN
        R = 17*np.pi/(4.6*5)
        self.assertGreater((TRAIN[-1]-R*TRAIN[0])/np.sqrt(8*(1+R*R)),734.56)
        for c in np.linspace(.55,1.4,25):
            n = np.arange(10,18)
            z = flat(c)[n-1]
            r = np.sqrt(z*(z+1))
            r = np.where(r.imag<0,-r,r)
            self.assertTrue(np.all((.15<-r.real)&(-r.real<.6)))
            self.assertTrue(np.all(((n-.5)*np.pi<r.imag*(TOP-c))&
                                   (r.imag*(TOP-c)<n*np.pi)))
            self.assertEqual(len(select(z)),8)
            accepted = select(flat(c))
            self.assertLess(accepted[7].imag/accepted[0].imag,R)

    def test_reflection(self):
        c = [.65,.88,1.2,1.35,.97,.71]
        z = select(poles(c,*GRIDS[0]))[:8]
        rev = select(poles(c[::-1],*GRIDS[0]))[:8]
        np.testing.assert_allclose(z,rev,atol=2.e-7,rtol=0)

    def test_reduced_vs_full(self):
        c = [.80,.98,.95,.91,.9,.85]
        reduced = select(poles(c,4,9,15,7))[:8]
        full = select(poles(c,4,9,15,0))[:8]
        np.testing.assert_allclose(reduced,full,atol=2.e-6,rtol=0)

if __name__=='__main__':
    unittest.main()
