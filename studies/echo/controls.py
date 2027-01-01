"""Geometry controls and a numerical check with a longer early-time record."""
from scan import *

def test():
    h0=.00032
    lag=round(np.log(3)/h0);h=np.log(3)/lag
    u=h*np.arange(-int(np.ceil(6.1/h)),int(np.ceil(5.25/h))+lag+1)
    f=measure(u,2*PI/3,speed=1.37)
    x,d=difference((u,f,lag))
    v,bad,_=locate(x,d)
    np.savetxt(ROOT/'longer.csv',np.c_[v.real,v.imag],delimiter=',',header='real,height',comments='',fmt='%.13f')
    ref=np.loadtxt(ROOT.parent/'lattice'/'spectra'/'zeros.csv',skiprows=1,delimiter=',')[:,1]
    print('longer',len(v),max(abs(v[(v.real>.05)&(v.real<.95)]-(.5+1j*ref))),flush=True)
    rows=[]
    for cells in (512,2048,8192,32768,131072):
        for order in (2,4):
            x,d=difference(record(cells=cells,order=order))
            s,c,r=mirror(x,d)
            v,bad,_=locate(x,d)
            err=np.array([min(abs(v-(.5+1j*t))) for t in ref])
            row=dict(cells=cells,order=order,weight=s,overlap=r,matched_001=sum(err<.01),matched_1e5=sum(err<1e-5),
                     median=np.median(err),worst=max(err),negative_windings=bad)
            print(row,flush=True)
            rows.append(row)
    save('cells',rows)
if __name__=='__main__':test()
