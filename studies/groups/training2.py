from spectral import *
from forecast import truth
def trial():
    ok=truth(30000)
    for cap,styles in [(1.7,[('six',.21),('point',.21)]),(1.4,[('forty',.15),('six',.15),('twentytwo',.15)])]:
        ns=np.arange(15000,29500)
        ns=ns[np.gcd(ns,Q)==1]
        T=850
        s,_=signal(ns,T,styles,cap=cap)
        p,a=corrections(ns,T,styles,cap=cap)
        for j,(name,h) in enumerate(styles):
            c=WEIGHTS[name]
            y=sum(c[abs(i)]*ok[ns+i*Q].astype(float) for i in range(1-len(c),len(c)))
            e=s[:,j]-p[:,j]-a[:,j]-y
            print(name,h,len(ns),'max err',max(abs(e)),'#bad',sum(abs(e)>=.5),'mean',np.mean(abs(e)), 'pct',np.percentile(abs(e),[90,95,99,99.9]),flush=True)
            print('worst',[(int(ns[i]),round(e[i],3)) for i in np.argsort(-abs(e))[:3]])
if __name__=='__main__':trial()
