"""Prime Light | independent spherical TE simulation. Python 3 with numpy and mpmath.
Run python shell.py in an empty folder. Writes results and references there.
Use python shell.py --full for the high-band layered runs (slower).
Convention exp(+i omega time), relative permeability 1. Ideal exit load by default.
All probe operations use complex fields, no thresholded zero data.
"""
import os
for var in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ[var]='1'
import numpy as np
import csv, argparse
def fields(t, size=64, layers=0, shift=0, vacuum=False):
    # TE, ell=1 in a shell from a to 2a, normalized at inner surface
    # rho=r/a. K=omega A/c with A=2a. Q+1 positions including both endpoints.
    Q=size//2
    q=1+np.arange(Q+1)/Q
    t=np.atleast_1d(t)
    if not layers:
        R=np.exp(-(.5+1j*t[:,None])*np.log(q))
    else:
        # Homogeneous layers, sampled at radial midpoints. 
        # Matched ideal shell continuation at rho=2. U=rho E.
        K=np.sqrt(t*t+2.25)
        u=np.ones(len(t),complex)
        v=-.5j*K+(.5j/K)/(1-1j/K) if vacuum else (.5-1j*t)/2
        R=np.empty((len(t),Q+1),complex)
        R[:,-1]=u/2
        def basis(r,b):
            z=b*r
            e=np.exp(1j*z)
            return e*(1+1j/z), e*(1j*b-1/r-1j/(z*r))
        S=max(layers,Q)
        assert S%layers==0 and S%Q==0
        for j in range(S-1,-1,-1):
            r=1+j/S
            b=K/(1+(j*layers//S+.5)/layers)
            f,g=basis(1+(j+1)/S,b)
            a1=(u*g.conj()-v*f.conj())/(-2j*b)
            a2=(v*f-u*g)/(-2j*b)
            f,g=basis(r,b)
            u=a1*f+a2*f.conj()
            v=a1*g+a2*g.conj()
            if j*Q%S==0:R[:,j*Q//S]=u/r
        R/=R[:,0:1].copy()
    n=np.arange(1,size+1)
    k=np.floor(np.log2(n)).astype(int)
    idx=(n-2**k)*Q//(2**k)
    return R[:,idx]*(R[:,-1:] * np.exp(1j*shift))**k
def response(t,size=64,read='taper',layers=0,shift=0,vacuum=False):
    n=np.arange(1,size+1)
    w=np.ones(size)
    if read not in ('raw','plain'): w=(1+np.cos(np.pi*np.maximum(0,2*n/size-1)))/2
    if read not in ('same','plain'):w[1::2]*=-1
    return abs((fields(t,size,layers,shift,vacuum)*w).sum(axis=1))**2
def sweep(low,high,size,read='taper',layers=0,shift=0,step=.01,vacuum=False):
    def intensity(t):return response(t,size,read,layers,shift,vacuum)
    x=np.linspace(low,high,round((high-low)/step)+1)
    y=np.concatenate([intensity(b) for b in np.array_split(x,len(x)//512+1)])
    idx=np.where((y[1:-1]<y[2:]) & (y[1:-1]<=y[:-2]))[0]+1
    a=x[idx-1];b=x[idx+1]
    for _ in range(43):
        l=(2*a+b)/3;r=(a+2*b)/3
        mask=intensity(l)<intensity(r)
        b=np.where(mask,r,b);a=np.where(mask,a,l)
    dips=(a+b)/2
    return x,y,dips,intensity(dips)
def evaluate(dips,depth,ref):
    used=set();errors=[]; pairs=[]
    for u,v in zip(dips,depth):
        j=np.argmin(abs(ref-u))
        ok=v<.01 and j not in used and abs(ref[j]-u)<=.05
        if ok:
            used.add(j);errors.append(abs(ref[j]-u))
        pairs.append([u,v,ref[j] if ok else None])
    return [len(ref),len(dips),int((depth<.01).sum()),len(errors),np.mean(errors) if errors else None,max(errors,default=None)],pairs
def check(lo,hi,sz,ref,read='taper',layers=0,shift=0,vacuum=False):
    x,y,d,z=sweep(lo,hi,sz,read,layers,shift,vacuum=vacuum)
    stat,pairs=evaluate(d,z,ref)
    print(lo,sz,read,layers,shift,*stat,flush=True)
    return x,y,stat,pairs
def reference(lo,hi):
    import mpmath as mp
    mp.mp.dps=17
    return np.array([float(mp.im(mp.zetazero(i))) for i in range(mp.nzeros(lo)+1,mp.nzeros(hi)+1)])

def repeatability(count=200,seed=731,refs=None):
    """Independent normal phase errors on measured field ratios except rho=1.
    One calibration per trial, held fixed across t. Errors on the endpoint
    accumulate by octave. Only this check uses parabolic sub-grid refinement.
    """
    x=np.linspace(10,100,9001)
    ref=reference(10,100) if refs is None else refs
    rng=np.random.default_rng(seed)
    n=np.arange(1,65)
    octave=np.floor(np.log2(n)).astype(int)
    idx=(n-2**octave)*32//(2**octave)
    w=(1+np.cos(np.pi*np.maximum(0,n/32-1)))/2
    w[1::2]*=-1
    amp=fields(x,64)*w
    noise=rng.normal(size=(33,count))
    noise[0]=0
    for sigma in [0,.001,.005,.01,.025,.05,.10]:
        y=abs(amp@np.exp(1j*sigma*(noise[idx]+octave[:,None]*noise[-1])))**2
        rows=[]
        for v in y.T:
            j=np.flatnonzero((v[1:-1]<v[:-2]) & (v[1:-1]<=v[2:]))+1
            a=(v[j-1]+v[j+1])/2-v[j]
            b=(v[j+1]-v[j-1])/2
            pos=x[j]-.01*b/(2*a)
            depths=v[j]-b*b/(4*a)
            stat,_=evaluate(pos,depths,ref)
            rows.append([stat[3],stat[2]-stat[3]])
        rows=np.asarray(rows)
        yield [sigma, np.mean(rows[:,0]),np.mean(rows[:,1]),sum((rows[:,0]==29)&(rows[:,1]==0)),len(rows)]

def generate(full=False):
    summary=[];dips=[];refs=[];exits=[]
    for lo,hi,N in [(10,100,64),(700,800,512)]:
        ref=reference(lo,hi)
        refs.extend([[lo,t] for t in ref])
        choices=[(N,r,0,0) for r in ('taper','raw','same','plain')]
        if lo==10:
            choices+= [(n,'taper',0,0) for n in [8,16,32,128]]
            choices+= [(N,'taper',0,s) for s in [.01,.05]]
            choices+= [(N,'taper',l,0) for l in [8,16,32,64,128]]
        elif full:choices+=[(N,'taper',l,0) for l in [256,512,1024]]
        for params in choices:
            _,_,stat,events=check(lo,hi,params[0],ref,*params[1:])
            summary.append([lo,hi,*params,*stat])
            dips.extend([[lo,hi,*params,*row] for row in events])
        if full:
            for L in ([8,32,64,128] if lo==10 else [512]):
                for r in (['taper','same'] if L in [64,512] else ['taper']):
                    _,_,stat,_=check(lo,hi,N,ref,r,L,vacuum=True)
                    exits.append([lo,hi,N,r,L,*stat])
    jitter=list(repeatability())
    def write(file,header,rows):
        with open(file,'w',newline='') as f:
            w=csv.writer(f);w.writerow(header.split());w.writerows(rows)
    cols='low high samples readout layers phase_rad'
    if exits:write('exits.csv','low high samples readout layers references minima deep_dips matches mean_abs_error max_abs_error',exits)
    write('summary.csv',cols+' references minima deep_dips matches mean_abs_error max_abs_error',summary)
    write('dips.csv',cols+' dip_t power matched_zero',dips)
    write('reference.csv','band_low zero_t',refs)
    write('jitter.csv','rms_rad mean_matches mean_extras perfect_trials trials',jitter)
def one_batch(params):
    return np.array(list(repeatability(*params)))
def scale(trials,workers):
    from concurrent.futures import ProcessPoolExecutor
    ref=reference(10,100)
    todo=[(min(trials-i,200),731+i//200,ref) for i in range(0,trials,200)]
    with ProcessPoolExecutor(max_workers=min(workers,len(todo))) as pool:
        result=np.stack(list(pool.map(one_batch,todo)))
    rows=[]
    for vals in result.transpose((1,0,2)):
        sig=vals[0,0]
        means=np.average(vals[:,1:3],axis=0,weights=vals[:,4])
        rows.append([sig,*means,int(sum(vals[:,3])),trials])
    with open('phase_batch.csv','w',newline='') as f:
        w=csv.writer(f)
        w.writerow('rms_rad mean_matches mean_extras perfect_trials trials'.split())
        w.writerows(rows)
    print('Finished',trials,'trials at each of 7 error levels. See phase_batch.csv.')
if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--full',action='store_true')
    parser.add_argument('--trials',type=int,help='Run phase trials instead of the reference sweep')
    parser.add_argument('--workers',type=int,default=1)
    args=parser.parse_args()
    if args.trials is not None:
        if args.trials<1 or args.workers<1: parser.error('Use positive trials and workers')
        scale(args.trials,args.workers)
    else:
        generate(args.full)
