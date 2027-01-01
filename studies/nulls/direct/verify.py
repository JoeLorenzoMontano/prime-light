"""Read-only checks on the recorded chamber trials."""
from score import *
def check():
    ref=table('zeros')['gamma']
    cal=table('calibration')
    assert len(cal)==29 and max(cal['real_t'])<100
    a=np.mean(cal['shift'])
    assert abs(a-.25)<1e-10
    x=table('extended_28')
    assert len(x)==len(ref)==1000
    assert np.all(np.diff(x['t'])>0) and max(abs(x['t']-ref))<4e-7
    assert max(x['amplitude'])<CUT and min(x['slope'])>1.e-3
    assert sum(table('extended_18')['deep'])==988
    assert np.allclose(table('heights')['location'],x['t'],atol=1e-12,rtol=0)
    for row in table('scores'):
        key=row['sweep']; src=key.split('_')[0]
        t,r=data(src)
        assert np.isfinite(r).all() and np.allclose(np.diff(t),t[1])
        mask=(t>10)&(t<t[-1]-2)
        if key=='plain':
            assert max(abs(abs(r[mask])-1))<1e-8
            continue
        v=table(key if src!=key else key+'_minima')
        assert np.all(np.diff(v['t'])>0)
        assert np.max(abs(np.hypot(v['imag'],v['real'])-v['amplitude']))<1.e-12
        u=v[v['amplitude']<CUT]['t']
        g=ref[(ref>10)&(ref<t[-1]-2)]
        assert len(u)==row['n_deep']==row['matched'] and len(g)-len(u)==row['missed']
        if len(u):
            d=abs(u[:,None]-g)
            assert len(set(np.argmin(d,axis=1)))==len(u) and max(d.min(axis=1))<1e-5
        if key in ['direct','refined','angle45']:assert len(u)==len(g)
        if key in ['below','above','angle36']:assert len(u)==0
        if src in ['extended','confirm']:
            # Verify the returned amplitude at actual sample frequencies on a sparse subgrid.
            idx=np.flatnonzero(mask)[::47]
            assert max(abs(r[idx]-analytic(t[idx],a)))<1e-7
    dense=table('confirm_18')
    assert len(dense)==1000 and max(abs(dense['t']-ref))<1.e-9
    assert max(dense['amplitude'])<1.e-9 and min(dense['slope'])>1.e-3
    assert np.max(abs(x['t']-dense['t']))<4e-7
    print('Dense run, max position error',max(abs(dense['t']-ref)))
    print('Chamber checks passed. Low-band setting',a,'largest height error',max(abs(x['t']-ref)))
if __name__=='__main__':check()
