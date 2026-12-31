"""Smaller four-target prototype and a seeded tolerance check."""
from network import *
def check():
    m=Model(1,3.4,12,38)
    p=parts(m,17,4,1e-4)
    print('Branches:',len(p[0]))
    export(p,prefix='compact-')
    z=poles(matrix(*p))
    pick=lambda z: z[(z.imag>5)&(z.imag<16)&(-z.real>0)&(-z.real<1.5)]
    z=pick(z)
    import mpmath as mp
    target=np.array([float(mp.im(mp.zetazero(i))) for i in range(1,5)])
    print('Twice frequency',z.imag*2)
    print('Difference',z.imag*2-target)
    np.savetxt('compact.csv',np.c_[target,2*z.imag,-z.real,abs(target-2*z.imag)],delimiter=',',header='reference,twice_imag,decay,abs_error',comments='')
    with open('compact-tol.csv','w',newline='') as f:
        w=csv.writer(f);w.writerow(['uniform_fraction','trials','mean_matches','mean_extras','perfect_trials'])
        for sigma in [0,.00001,.0001,.001,.005,.01,.02,.05]:
            rng=np.random.default_rng(21073)
            data=[]
            for i in range(300):
                dev=lambda a:a*rng.uniform(1-sigma,1+sigma,np.shape(a))
                b=2*pick(poles(matrix(*map(dev,p),load=dev(1)))).imag
                n=sum(min(abs(t-b),default=1000)<=.05 for t in target)
                data.append([n,len(b)-n,int(n==len(b)==4)])
            a=np.array(data);w.writerow([sigma,len(a),*a.mean(0)[:2],int(sum(a[:,2]))])
if __name__=='__main__':check()
