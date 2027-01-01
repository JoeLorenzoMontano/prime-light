"""Positive circuit synthesized from the closed chamber. No zero or prime lists."""
from pathlib import Path
import os,csv
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np
from scipy.signal import find_peaks
from scipy.optimize import least_squares
H=Path(__file__).resolve().parent
Z0=50.
FC=1000.
K=2*np.pi*FC
def input_data(name=''):
    e,w=np.loadtxt(H/('coefficients'+name+'.csv'),delimiter=',',skiprows=1).T
    assert e[0]==0. and min(e[1:])>.25 and min(w)>0
    return e,w
def output(name,rows):
    with (H/(name+'.csv')).open('w',newline='') as f:
        d=csv.DictWriter(f,fieldnames=list(rows[0]))
        d.writeheader();d.writerows(rows)
def synth(e,w):
    d=e[1:]-.25
    b=w[1:]*e[1:]/d
    h0=.5-.25*np.sum(w/(e-.25))
    assert h0>0 and min(b)>0
    return np.r_[h0,b],np.r_[0,d]
def components(b,d,a):
    # Rs and L in series with (C parallel Rp). Branch 0 has Rs and L only.
    assert a>=0
    return Z0*a/b,Z0/(b*K),b[1:]/(d[1:]*Z0*K),Z0*d[1:]/(b[1:]*a) if a else np.full(len(b)-1,np.inf)
def make_netlist(b,d):
    Rs,L,C,Rp=components(b,d,.25)
    rows=[]
    body=['Prime Light gradient port, 50 ohm reference line','Vdrive input 0 DC 0 AC 1','Rfeed input port 50']
    for i in range(len(b)):
        isLC=i>0
        node=f'y{i}' if isLC else '0'
        body.extend([f'Rs{i} port x{i} {Rs[i]:.17e}',f'L{i} x{i} {node} {L[i]:.17e}'])
        if isLC:body.extend([f'Cp{i} y{i} 0 {C[i-1]:.17e}',f'Rp{i} y{i} 0 {Rp[i-1]:.17e}'])
        rows.append(dict(i=i,b=b[i],d=d[i],R_s_ohm=Rs[i],L_H=L[i],C_F=C[i-1] if isLC else '',R_p_ohm=Rp[i-1] if isLC else ''))
    body+=['.ac lin 9201 5000 51000','.print ac vr(port) vi(port)','.end']
    (H/'gradient.cir').write_text('\n'.join(body)+'\n')
    output('components',rows)
def circuit(parts,t):
    Rs,L,C,Rp=parts
    jk=1j*(K/2)*np.atleast_1d(t)[:,None]
    Z=Rs+jk*L
    Z[:,1:]+=1/(1/Rp+jk*C)
    V=1/(1+Z0*np.sum(1/Z,axis=1))
    return 2*V-1
def scalar(e,w,t,a):
    s=.5+a+.5j*np.atleast_1d(t)
    g=np.sum(w/(e-(s*(1-s))[:,None]),axis=1)
    return (1-s)/s*(-(1-s*g)/(1-(1-s)*g))
def states(b,d,a):
    # A is skew-symmetric. The pole pencil has the opposite sign to the zero pencil.
    n=len(b)
    B=np.r_[np.sqrt(b),np.zeros(n-1)]
    A=-a*np.eye(2*n-1)
    A[1:n,n:]=np.diag(np.sqrt(d[1:]))
    A[n:,1:n]=-A[1:n,n:].T
    W=np.outer(B,B)
    return np.linalg.eigvals(A+W),np.linalg.eigvals(A-W)
def minima(fn):
    x=np.linspace(10,102,18401)
    y=np.concatenate([fn(z) for z in np.array_split(x,40)])
    idx=find_peaks(-abs(y))[0]
    assert np.max(abs(y))<1+1e-12
    def obj(v):
        s=fn(v)[0]
        return [s.real,s.imag]
    minima=[]
    for i in idx:
        v=least_squares(obj,[x[i]],bounds=(x[i-1],x[i+1]),ftol=1e-14,xtol=1e-14,gtol=1e-14)
        assert v.success
        minima.append(v.x[0])
    return np.array(minima),fn(minima)
def main():
    inputs={key:input_data(key) for key in ['', '_up','_down']}
    data={k:synth(*v) for k,v in inputs.items()}
    make_netlist(*data[''])
    dips=[];pencils=[];tests=[]
    for key,g in data.items():
        name=key[1:] or 'base'
        zeros,poles=states(*g,.25)
        assert max(poles.real)<0
        for branch,q in [('zero',zeros),('pole',poles)]:
            for j in q[q.imag.argsort()]:
                pencils.append(dict(geometry=name,kind=branch,real=j.real,imag=j.imag,t=2*j.imag))
        for a in ([0.,.2,.24,.25,.26,.30] if key=='' else [.25]):
            parts=components(*g,a)
            fn=lambda x:circuit(parts,x)
            x=np.linspace(10.001,101.999,1111)
            discrepancy=np.max(abs(fn(x)-scalar(*inputs[key],x,a)))
            unitarity=max(abs(abs(fn(x))-1))
            tests.append(dict(geometry=name,a=a,h0=g[0][0],min_b=min(g[0]),max_real_pole_at_a025=max(poles.real),max_circuit_scalar_delta=discrepancy,max_modulus_deviation=unitarity))
            if a==0:continue
            z,r=minima(fn)
            for i,(t,y) in enumerate(zip(z,r),1):
                dips.append(dict(geometry=name,a=a,index=i,t=t,f_Hz=t*FC/2,real=y.real,imag=y.imag,magnitude=abs(y)))
            print(name,a,len(z),max(abs(r)),flush=True)
    pu,pd=[components(*data[key],.25) for key in ['_up','_down']]
    z,r=minima(lambda t:.5*(circuit(pu,t)+circuit(pd,t)))
    for i,(t,y) in enumerate(zip(z,r),1):
        dips.append(dict(geometry='balanced',a=.25,index=i,t=t,f_Hz=t*FC/2,real=y.real,imag=y.imag,magnitude=abs(y)))
    output('pencils',pencils);output('dips',dips);output('algebra',tests)
if __name__=='__main__':main()
