"""Evaluation only. Compare fixed predictions to independent reference heights and controls."""
from predict import *
import csv
def write(name,rows):
    with open(BASE/name,'w',newline='') as f:
        wr=csv.DictWriter(f,fieldnames=list(rows[0]))
        wr.writeheader();wr.writerows(rows)
def echo(z,u):
    T=z[-1]-z[0]
    w=2*np.pi/T*(1-np.cos(2*np.pi*(z-z[0])/T))
    return -np.exp(1j*np.outer(u,z))@w
def summarize():
    P=array('predictions.csv')
    R=array('reference.csv')
    assert np.all(P['rank']==R['rank'])
    y=R['primary']; t=P['smooth']
    M={k:P[k] for k in P.dtype.names[1:]}
    p=np.array([2.,3.,5.,7.])
    M['four_first'],M['four_repeat']=steps(t,lambda z:-np.angle(1-np.exp(1j*np.outer(z,np.log(p)))/np.sqrt(p)).sum(axis=1))
    # An analytic control with precisely the same terms as the measured set.
    exact=[(q**m,m) for q in [2,3,5,7,11,13,17,19,23,29,31] for m in range(1,5) if q**m<=31]
    n,m=np.array(sorted(exact)).T
    M['formula_first'],M['formula_repeat']=steps(t,lambda z:np.sin(np.outer(z,np.log(n)))@(1/(m*np.sqrt(n))))
    lines=array('../chamber/circle_fine_peaks.csv')
    assert np.array_equal(n,lines['exp_frequency'].round())
    M['omit11_first'],M['omit11_repeat']=measured(t,lines[abs(lines['exp_frequency']-11)>.1])
    rows=[];probes=[]
    for i,j in [(0,10000)]+[(i,i+1000) for i in range(0,10000,1000)]:
        a=slice(i,j)
        def gap(z):return np.diff(z[a])/np.diff(t[a])-1
        for name,z in M.items():
            e=z[a]-y[a]
            rows.append(dict(start=int(P['rank'][i]),end=int(P['rank'][j-1]),method=name,rms=np.mean(e**2)**.5,
                        mae=np.mean(abs(e)),worst=max(abs(e)),gap_corr=np.corrcoef(gap(y),gap(z))[0,1] if name!='smooth' else '',
                        reversals=int(sum(np.diff(z[a])<=0)),closer_than_four=int(sum(abs(e)<abs(M['four_repeat'][a]-y[a]))),
                        closer_than_smooth=int(sum(abs(e)<abs(t[a]-y[a])))))
            if i==0 and j==10000:print(name,*[round(x,6) if x!='' else '-' for x in list(rows[-1].values())[3:]])
    for name,z in dict(reference=y,**M).items():
        args=np.arange(2,33)
        r=echo(z,np.log(args))
        for h,c in zip(args,r):probes.append(dict(method=name,argument=h,real=c.real,imag=c.imag,magnitude=abs(c)))
    write('scores.csv',rows);write('echoes.csv',probes)
    np.savetxt(BASE/'compare.csv',np.column_stack([P['rank'],y,t,M['four_repeat'],M['circle_fine_repeat'],M['circle_fine_first']]),header='rank,reference,smooth,four_repeat,measured_repeat,measured_first',comments='',delimiter=',',fmt=['%d']+['%.14f']*5)
if __name__=='__main__':summarize()
