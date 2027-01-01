"""Check the outlet coupling independently, then verify the saved result."""
import unittest
from inspect_port import HERE,ROOT,wave,residues,dynamics_check,relative,np,json,csv

class PortTest(unittest.TestCase):
    def test_transfer(self):
        p=json.loads((ROOT/'results'/'locked.json').read_text())[0]['stages'][-1]
        settings=(9.,18,68,43,10)
        z,r,L,b=residues(p['heights'],settings)
        diff,errors=dynamics_check(z,r,L,b)
        self.assertLess(diff,1e-8)
        self.assertLess(max(errors[1:]),1e-9)
        band=(z.imag>5)&(z.imag<31)
        selected=z[band][relative(z[band],r[band],10.)>=.001]
        default=wave.select(wave.spectrum(p['heights'],settings))[:14]
        self.assertEqual(len(selected),14)
        np.testing.assert_allclose(selected,default,rtol=0,atol=1e-7)

    def test_saved(self):
        with (HERE/'residues.csv').open() as f:
            rows=list(csv.DictReader(f))
        self.assertEqual(len(set(r['grid'] for r in rows)),3)
        for key in set((r['grid'],r['upper']) for r in rows):
            group=[r for r in rows if (r['grid'],r['upper'])==key]
            expected=14 if float(key[1])==31 else 30
            self.assertEqual(sum(int(r['keep_at_10']) for r in group),expected)
            self.assertTrue(all(r['keep_at_10']==r['prior_decay_selection'] for r in group))
            self.assertTrue(any(r['keep_raw']!=r['prior_decay_selection'] for r in group))

if __name__=='__main__': unittest.main()
