"""Exploratory all-integer check using only the first 6,147 zeta heights."""
from spectral import np, ROOT, WEIGHTS, polynomial,kernel,save
from decode import solve, argparse
from pathlib import Path


def transform(n,t,cs,cap,width):
    vals=[]
    for j in range(0,len(n),128):
        x=n[j:j+128,None]
        theta=t/x
        v=np.clip((cap-theta)/width,0,1)
        w=v**3*(10+v*(-15+6*v))*polynomial(cs,2*np.cos(theta))
        phase=np.log(x)*t
        # For the cardinal window the central plateau is pi/2.
        vals.extend((sum(cs)*2-cs[0]-2*np.sum(np.cos(phase)*w,axis=1)/np.sqrt(x[:,0]))/np.log(x[:,0]))
    return np.array(vals)


def spectral_only(t):
    # Smoothstep with edge 3pi/2 and width pi has a 2pi-periodization of one.
    early=np.arange(2,1201)
    base=transform(early,t,[1],1.5*np.pi,np.pi)
    n=np.arange(1201,4601)
    methods=[]
    for name,stop,cap,h in [('forty',4600,1.4,.15),('six',3800,1.7,.21)]:
        x=n[n<=stop]
        cs=WEIGHTS[name]
        r=len(cs)-1
        y=transform(x,t,cs,cap,h)
        p=np.zeros(len(x))
        for k in early[base>.75]:
            a=int(k)**2
            while a<20000:
                u=x*np.log(a/x)
                sides=abs(u)<240
                p[sides]+=np.sqrt(x[sides]/a)*np.log(k)/np.log(x[sides])*kernel(u[sides],cs,cap,h)
                a*=int(k)
        z=y-p
        bits,num,loss=solve(z[r:-r],cs)
        methods.append((name,x,z,num,bits))
    return early,base,methods


def results(t):
    early,base,methods=spectral_only(t)
    from grade import sieve
    label=sieve(5000)
    rows=[]
    for name,x,z,num,bits in methods:
        c=WEIGHTS[name]
        target=sum(c[abs(j)]*label[x+j] for j in range(1-len(c),len(c)))
        r=len(c)-1
        rows.append(dict(group=name,heights=len(t),early_errors=int(sum((base>.75)!=label[early])),
                        start=int(x[0]),stop=int(x[-1]),primes=int(sum(label[x])),
                        max_error=float(max(abs(z-target))),
                        wrong_inner_totals=int(sum(abs(z-target)[r:-r]>=.5)),solutions=num,
                        wrong_labels=int(sum(bits!=label[x]))))
    return rows


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--ring',type=Path,help='Optional clean_original_1.csv from the blind ring study')
    p.add_argument('--check',action='store_true')
    a=p.parse_args()
    if a.ring:
        data=np.loadtxt(a.ring,delimiter=',',skiprows=1)
        t=data[(data[:,0]>0)&(data[:,0]<1),1]
    else:
        t=np.loadtxt(ROOT.parent/'echo/blind/reference.csv',skiprows=1)
    assert len(t)==6147
    out=results(t)
    for row in out:print(row)
    if a.check:
        import csv
        for old,new in zip(csv.DictReader((ROOT/'ordinary.csv').open()),out):
            assert old['group']==new['group']
            assert all(abs(float(old[k])-v)<1e-6 for k,v in new.items() if k!='group')
    elif not a.ring:
        save(ROOT/'ordinary.csv',out)
