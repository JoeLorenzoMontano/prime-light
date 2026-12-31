"""Cross-platform check plus optional scalable compact-circuit experiment."""
import os
for k in ['OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS']:
    os.environ[k]='1'
from network import *
from pulse import smooth,rates
from scipy.interpolate import CubicSpline
def rate_file(path):
    t,y=np.loadtxt(path,skiprows=1,delimiter=',',unpack=True)
    target=np.arange(300)*.04/(2*np.pi*1000)
    if t[0]>0 or t[-1]<target[-1] or np.any(np.diff(t)<=0):
        raise ValueError('Need strictly increasing time in seconds covering t=0 through 1.904 ms.')
    return rates(CubicSpline(t,y)(target))
def batch(arg):
    start,count,p,tol,noise,ref=arg
    correct=0
    for i in range(start,start+count):
        rng=np.random.default_rng([100117,i])
        dev=lambda a:a*rng.uniform(1-tol,1+tol,np.shape(a))
        r,l,c=map(dev,p);load=dev(1)
        y=smooth((r/load,l/load,c*load))
        z=rates(y+noise*rng.normal(size=len(y))*max(abs(y)))
        correct+=int(len(z)==4 and max(abs(z-ref))<=.05)
    return correct
def main():
    import argparse
    from concurrent.futures import ProcessPoolExecutor
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument('--trials',type=int,default=0)
    a.add_argument('--workers',type=int,default=1)
    a.add_argument('--tolerance',type=float,default=.001)
    a.add_argument('--noise',type=float,default=.0001)
    a.add_argument('--trace',help='External trace for the smooth pulse only. CSV header and two columns, seconds and volts.')
    args=a.parse_args()
    if not(0<=args.tolerance<1 and 0<=args.noise and args.trials>=0 and args.workers>0):a.error('Invalid experiment settings')
    if args.trace:
        print('Doubled rate estimates from supplied trace',rate_file(args.trace))
        return
    ref=np.loadtxt('matched.csv',delimiter=',',skiprows=1)[:,0]
    for stem in ('smooth','compact-modular','modular'):
        t,y=np.loadtxt(stem+'-spice.csv',delimiter=',',skiprows=1,unpack=True)
        a=2*band(pencil(y)).imag if stem=='modular' else rates(y)
        print(stem, 'doubled rates',a)
        count=10 if stem=='modular' else 4
        if len(a)!=count:raise RuntimeError('Unexpected number of modes')
        err=max(abs(a-ref[:count]))
        print('Maximum absolute error',err)
        if err>=.05:raise RuntimeError('Outside tolerance')
    if args.trials:
        p=parts(Model(1,3.4,12,38),17,4,1e-4)
        param=[(i,min(25,args.trials-i),p,args.tolerance,args.noise,ref[:4]) for i in range(0,args.trials,25)]
        with ProcessPoolExecutor(max_workers=min(args.workers,len(param))) as pool:
            n=sum(pool.map(batch,param))
        print(n,'/',args.trials,'runs recovered all four with no extras.')
        with open('local_batch.csv','w',newline='') as f:
            w=csv.writer(f);w.writerow(['tolerance','noise','successes','trials']);w.writerow([args.tolerance,args.noise,n,args.trials])
if __name__=='__main__':main()
