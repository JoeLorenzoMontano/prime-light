"""Post hoc sensitivity study. The noise pattern is shared across strengths for interpretable comparisons."""
from controls import *
if __name__=='__main__':
    t,s=read('circle_fine')
    rng=np.random.default_rng(105149)
    noise=rng.standard_normal(len(t))+1j*rng.standard_normal(len(t))
    for tag,level in [('noise_1e4',1e-4),('noise_1e3',1e-3),('noise_1e2',1e-2)]:
        rows,_,_=scan(t,s+level*noise,limit=4.62,threshold=.0017)
        print(tag,len(rows),flush=True)
        save(tag,rows)
        one(tag,products(rows))
    a,_,_=scan(t[1::2],s[1::2],limit=4.62,threshold=.0017)
    b,_,_=scan(t[::2],s[::2],limit=4.62,threshold=.0017)
    save('even',a);save('odd',b)
    # Split the original dense run into two sparse sweeps. Test each one separately.
    one('even',products(a));one('odd',products(b))
