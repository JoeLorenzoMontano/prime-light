"""Fast fresh solves plus archived numerical checks."""
import unittest
from fit import *
from guide import shape,velocity
from scipy.integrate import quad
import csv
def data(file,**filters):
    with (root/file).open() as f:
        return [v for v in csv.DictReader(f) if all(v[k]==str(a) for k,a in filters.items())]
def locked(folder):return json.loads((root/folder/'locked.json').read_text())
def col(rows,key):return np.array([float(v[key]) for v in rows])
def rms(e):return np.mean(e*e)**.5
class Checks(unittest.TestCase):
    def test_targets(self):
        y=col(data('reference_old.csv'),'target_hz')
        np.testing.assert_allclose(y[:8],target,rtol=0,atol=1e-7)
        np.testing.assert_allclose(y[:12],np.loadtxt(root/'train12.txt'),rtol=0,atol=1e-7)
        for g in ['power','flex']:
            v=locked(g)
            self.assertEqual(len(v),12)
            self.assertEqual(v,sorted(v,key=lambda row:row['objective']))
            self.assertEqual(sum(r['calls'] for r in v),sum(len(data(f)) for f in (root/g).glob('seed-*.csv')))
    def test_law(self):
        a=locked('power')[0]
        self.assertLess(abs(a['law'][0]-1),.00004)
        self.assertEqual(sum(abs(r['law'][0]-1.)<1.e-4 for r in locked('power')),4)
        c=a['heights']
        x=np.r_[c,a['law'][0]]
        e,k=evaluate(x,RANK)
        np.testing.assert_allclose([rms(e),k],[a['objective'],a['scale']],rtol=1.e-5,atol=2e-7)
        e2,k2=evaluate(np.r_[c[::-1],x[6]],RANK)
        np.testing.assert_allclose(e,e2,atol=.000003)
        u=np.linspace(0,1,2001)
        self.assertLess(max(abs(shape(u,c[::-1])[0]-shape(u,None)[0])),.000056)
    def test_travel(self):
        t=np.array([1.,1.2,2.,4.])
        np.testing.assert_allclose(velocity(t,[1,0,0]),t)
        np.testing.assert_allclose(velocity(t,[0,0,0]),1.)
        p=locked('power')[0]['law'][0]
        for y in [1,2]:
            self.assertAlmostEqual(quad(lambda v:1/v**p,y,2*y)[0],y**(1-p)*np.expm1((1-p)*np.log(2))/(1-p),places=10)
    def test_profiles(self):
        s=data('features.csv',group='family')
        self.assertEqual(len(s),17)
        self.assertLess(max(col(s,'fit_1_8')),.005)
        self.assertGreater(max(col(s,'rms_9_14')),27.)
        self.assertLess(min(col(s,'rms_9_14')),.067)
        self.assertEqual(s[np.argmin(col(s,'decay_cv'))]['seed'],'q08')
        for g in ['power','flex','more','damping','family']:
            for r in data(g+'/metrics.csv',resolution='fine'):
                t=data(g+'/predictions.csv',seed=r['seed'],resolution='fine')
                self.assertEqual(len(t),14)
                e=col(t,'predicted')-col(t,'reference')
                self.assertAlmostEqual(rms(e[:8]),float(r['fit_1_8']))
                self.assertAlmostEqual(rms(e[8:]),float(r['test_9_14']))
                self.assertTrue(np.all(np.diff(col(t,'predicted'))>0))
    def test_height(self):
        h=data('sweep.csv',case='learned')
        self.assertEqual(len(h),13)
        for v in h:
            a=data('sweep_tones.csv',seed=2019,H=v['H'])
            self.assertEqual(len(a),30)
            count=next((i for i,x in enumerate(a) if abs(float(x['error']))>1),len(a))
            self.assertEqual(count,int(v['consecutive_under_1']))
        self.assertEqual((int(h[4]['consecutive_under_1']),int(h[10]['consecutive_under_1'])),(14,30))
    def test_extension(self):
        a=data('beyond.csv',seed=2019)
        self.assertEqual(len(a),40)
        self.assertAlmostEqual(rms(col(a,'error')[30:]),.196587,places=5)
        self.assertLess(max(abs(col(a,'grid_shift')[30:])),.001)
        # The full span uses the better-conditioned reciprocal audit.
        ctrl=col(data('audit_beyond.csv',seed='circle'),'error')
        self.assertEqual(len(ctrl),40)
        self.assertLess(max(abs(ctrl)),.000002)
        self.assertLess(max(abs(col(data('beyond.csv',seed='circle'),'error')[30:])),.000002)
        check=data('audit_beyond.csv',seed=2019)
        self.assertLess(max(abs(col(check,'difference'))),1.e-5)
        self.assertAlmostEqual(rms(col(check,'error')[30:]),rms(col(a,'error')[30:]),places=6)
    def test_em(self):
        for h,n,check,drift in [(6,14,.075891,.000025),(9,30,.14101,.002)]:
            a,b=[data('../optics/height_check.csv',H=h,degree=j) for j in (7,8)]
            self.assertEqual(len(b),n)
            self.assertLess(max(abs(col(a,'prediction')-col(b,'prediction'))),drift)
            self.assertAlmostEqual(rms(col(b,'error')[8:]),check,places=5)
if __name__=='__main__':unittest.main()
