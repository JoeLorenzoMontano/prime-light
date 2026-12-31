"""Infer a curved boundary from selected resonances. Run from the unzipped kit."""
from network import Model,parts,matrix,poles,np
from scipy.interpolate import RectBivariateSpline
from scipy.optimize import least_squares
from pathlib import Path
import json,sys,csv
R=np.linspace(.98,1.02,13)
K=np.linspace(.94,1.06,13)
def spectrum(r,k,fine=False):
    # Use a finer approximation and a different top for the synthetic observations.
    m=Model(r,8,15,62,k) if fine else Model(r,5,9,39,k)
    p=parts(m,32,6) if fine else parts(m,25,6)
    z=poles(matrix(*p))
    z=z[(z.imag>5)&(z.imag<20)&(-z.real>.6)&(-z.real<1.5)]
    assert len(z)==6,(r,k,z)
    return z.imag
def generate():
    grid=np.array([[spectrum(r,k) for k in K] for r in R])
    data={'grid':grid.round(10).tolist(),'cases':[]}
    for r,k,scale in [(1.0134,1.,1000.),(1.0134,.953,1037.)]:
        y=spectrum(r,k,True)*scale
        data['cases'].append(dict(r=r,k=k,scale=scale,f=np.round(y).tolist(),unrounded=y.tolist()))
    import mpmath as mp
    data['cases'].append(dict(r=1.,k=1.,scale=1000.,f=[500*float(mp.im(mp.zetazero(i))) for i in range(1,7)]))
    Path('inverse.js').write_text('const atlas='+json.dumps(data,separators=(',',':'))+';\n')
def run():
    d=json.loads(Path('inverse.js').read_text().split('=',1)[1].strip().rstrip(';'))
    g=[RectBivariateSpline(R,K,a) for a in np.moveaxis(np.array(d['grid']),2,0)]
    def pred(x):
        r,k,scale=x if len(x)>1 else (x[0],1,1000)
        return np.array([a.ev(r,k) for a in g])*scale
    def fit(y,n,free):
        x=([.994,1.014,1000.] if free else [.994])
        b=([.98,.94,900],[1.02,1.06,1100]) if free else ([.98],[1.02])
        return least_squares(lambda p:pred(p)[:n]-y[:n],x,bounds=b,x_scale='jac',ftol=1e-11,xtol=1e-11).x
    for j,c in enumerate(d['cases']):
        y=np.array(c['f'])
        n=4 if j else 3
        p=fit(y,n,j!=0)
        print('Case',j,'observations',y,'estimate',p,'prediction',pred(p),'error Hz',pred(p)-y)
    rng=np.random.default_rng(1717)
    rows=[]
    for i in range(100):
        r=rng.uniform(.981,1.019); k=rng.uniform(.943,1.057);scale=rng.uniform(960,1040)
        model=scale*spectrum(r,k,True)
        for sigma in [0.,1.,5.,15.]:
            obs=np.round(model+rng.normal(0,sigma,6))
            p=fit(obs,4,True)
            e=pred(p)[4:]-model[4:]
            rows.append([i,sigma,r,k,scale,*p,*e])
    a=np.array(rows)
    for sigma in [0,1,5,15]:
        sub=a[a[:,1]==sigma]
        err=abs(sub[:,2:5]-sub[:,5:8])
        print('std',sigma,'parameter ABS error quantiles',np.quantile(err,[.5,.9],axis=0),'held out max Hz quantiles',np.quantile(abs(sub[:,8:]).max(1),[.5,.9]))
    with open('inverse-tests.csv','w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['case','noise_sd_hz','R','k','scale_hz','fit_R','fit_k','fit_scale_hz','error5_hz','error6_hz'])
        w.writerows(rows)
if __name__=='__main__':
    if '--regenerate' in sys.argv: generate()
    run()
