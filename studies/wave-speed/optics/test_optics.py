"""Pointwise TMz implementation, parameter limits and archived-score tests."""
import unittest
import csv,json
from tm import np,matrices,scan,weight
from experiment import ROOT,CASES,GRIDS

class TestGuide(unittest.TestCase):
    def test_index(self):
        y=np.linspace(.866,6.,501)
        np.testing.assert_allclose(weight(y,6.,y[0],6./y[0]),1/y**2)
        for cap in [1.,3.,6.9]:
            n=6*np.sqrt(weight(y,6.,y[0],cap))
            self.assertAlmostEqual(n.max(),cap)
            self.assertAlmostEqual(n[-1],1.)
            self.assertTrue(np.all(np.diff(n)<=0))
        with self.assertRaises(ValueError):weight(y,6.,y[0],.8)

    def test_integrals(self):
        # Flat base and known material integrals. Constant field has no gradient.
        K,C,M=matrices([1.,1.],nx=2,ny=5,p=5)
        ones=np.ones(M.shape[0])
        self.assertLess(np.linalg.norm(K@ones),1.e-10)
        self.assertAlmostEqual(ones@M@ones,.5*(1-1/6))
        self.assertAlmostEqual(ones@(C-M)@ones,.5/6)

    def test_power(self):
        K,C,M=matrices([1.,1.],nx=2,ny=5,p=6,power=.75)
        ones=np.ones(M.shape[0])
        self.assertAlmostEqual(ones@M@ones,1.-6**(-.5))
        self.assertAlmostEqual(ones@(C-M)@ones,.5/6**.75)
        with (ROOT/'power_metrics.csv').open() as f: high=list(csv.DictReader(f))[-1]
        self.assertEqual(high['case'],'power_2019')
        self.assertEqual(int(high['accepted']),14)
        self.assertLess(float(high['test_rmse_hz']),.1)
        self.assertLess(float(high['max_change_14_hz']),.1)

    def test_rectangle(self):
        # Uniform closed strip with exact Neumann modes in a band below the
        # first mode varying across x. Real part is exactly -loss/2.
        poles=scan([1.,1.],nx=2,ny=10,p=6,H=6.,lo=5.,hi=13.,contrast=1.,load=0.,loss=.8,count=6)
        z=np.array([a for a,r in poles])
        exact=np.sqrt((np.arange(2,4)*6*np.pi/5)**2-.4**2)
        np.testing.assert_allclose(z.imag,exact,atol=1.e-5)
        np.testing.assert_allclose(z.real,-.4,atol=1.e-8)

    def test_saved(self):
        with (ROOT/'metrics.csv').open() as f: summaries=list(csv.DictReader(f))
        with (ROOT/'resonances.csv').open() as f: records=list(csv.DictReader(f))
        self.assertEqual(set((s['case'],s['grid']) for s in summaries),{(k,g) for k in CASES for g in GRIDS})
        target=json.loads((ROOT/'frozen.json').read_text())['targets']
        for s in summaries:
            modes=[r for r in records if s['case']==r['case'] and s['grid']==r['grid']]
            self.assertEqual(int(s['total']),len(modes))
            frequencies=np.array([float(r['frequency_hz']) for r in modes])
            self.assertTrue(np.all(np.diff(frequencies)>=0))
            chosen=[r for r in modes if .6<float(r['decay'])<1.5]
            self.assertEqual(int(s['accepted']),len(chosen))
            for i,r in enumerate(chosen[:14]):
                self.assertEqual(int(r['accepted_rank']),i+1)
                self.assertAlmostEqual(float(r['target_hz']),target[i])
                self.assertAlmostEqual(float(r['error_hz']),float(r['frequency_hz'])-target[i])
            self.assertTrue(all(float(r['residual'])<1.e-7 for r in modes))
            if len(chosen)>=14:
                errors=np.array([float(r['error_hz']) for r in chosen[8:14]])
                self.assertAlmostEqual(np.mean(errors**2)**.5,float(s['test_rmse_hz']))
            else:self.assertEqual(s['test_rmse_hz'],'')
            if s['case']=='closed':self.assertFalse(chosen)
            if s['case']=='ideal' and s['grid']=='fine':
                self.assertEqual(len(chosen),14)
                self.assertLess(float(s['test_rmse_hz']),1.)

    def test_refinement(self):
        with (ROOT/'refined_metrics.csv').open() as f: stats=list(csv.DictReader(f))
        with (ROOT/'refined_resonances.csv').open() as f: rows=list(csv.DictReader(f))
        arc=json.loads((ROOT/'frozen.json').read_text())
        targets=np.array(arc['targets'])
        self.assertEqual([r['case'] for r in stats],['ideal','contrast_6.9','short_5'])
        for r in stats:
            freqs=np.array([float(a['frequency_hz']) for a in rows if a['case']==r['case'] and a['target_hz']])
            self.assertEqual(len(freqs),14)
            ratio=np.linalg.lstsq(freqs[:8,None],targets[:8],rcond=None)[0][0]
            self.assertAlmostEqual(ratio*arc['scale'],float(r['recalibrated_scale_hz']))
            self.assertAlmostEqual(np.mean((ratio*freqs[8:]-targets[8:])**2)**.5,
                                   float(r['recalibrated_test_rmse_hz']))
            self.assertLess(float(r['max_change_14_hz']),.5)

if __name__=='__main__':unittest.main()
