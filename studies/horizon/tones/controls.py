"""Post hoc controls. Only exact_rs uses explicit integer frequencies in the final sum."""
from crossings import *
import sys
sys.path.insert(0,str(BASE.parent/'chamber'))
from readout import scan,read,save
def one(tag,lines):
    out=roots(lines,.01)
    print(tag,len(out),max(abs(out[:,1])),flush=True)
    np.savetxt(BASE/(tag+'_roots.csv'),out,delimiter=',',header='height,residual',comments='')
if __name__=='__main__':
    n=np.arange(1,np.sqrt(HI/TAU)+1)
    one('exact_rs',np.array([np.log(n),1/np.sqrt(n)]))
    P=array('../chamber/circle_fine_wide.csv')
    one('without11',products(P[abs(P['exp_frequency']-11)>.1]))
    t,s=read('circle_fine')
    rng=np.random.default_rng(105149)
    noise=rng.standard_normal(len(t))+1j*rng.standard_normal(len(t))
    for tag,level in [('noise_1e7',1e-7),('noise_1e5',1e-5)]:
        rows,_,_=scan(t,s+level*noise,limit=4.62,threshold=.0017)
        print(tag,len(rows),flush=True)
        save(tag,rows)
        one(tag,products(rows))
