from network import *
def smooth(p):
 A=matrix(*p)
 v=np.r_[np.zeros(len(p[2])),1/p[1]]
 # Sine-squared unit-height pulse length 0.32 units. Augmented oscillator.
 tau=.32; omega=2*np.pi/tau
 G=np.block([[A,v[:,None]*np.array([[.5,-.5,0]])],[np.zeros((3,len(v))),np.array([[0,0,0],[0,0,-omega],[0,omega,0]])]])
 x=np.r_[np.zeros(len(v)),1,1,0]
 y=[]
 M=expm(G*.04)
 for i in range(8):
    y.append(.5*(x[-3]-x[-2])-sum(x[len(p[2]):-3]))
    x=M@x
 x=x[:-3];M=expm(A*.04)
 for _ in range(292):
    y.append(-sum(x[len(p[2]):]))
    x=M@x
 return np.array(y)
def rates(y):
    z=pencil(y,start=80,rank=16,dim=80)
    return 2*z[(z.real<0)&(z.real>-1.5)&(z.imag>=5)&(z.imag<=16)].imag
def main():
    p=parts(Model(1,3.4,12,38),17,4,1e-4)
    y=smooth(p)
    nominal=rates(y)
    np.savetxt('short-trace.csv',np.c_[np.arange(300)*.04,y],delimiter=',',header='dimensionless_time,normalized_voltage',comments='')
    import mpmath as mp
    ref=np.array([float(mp.im(mp.zetazero(i))) for i in range(1,5)])
    np.savetxt('short-rates.csv',np.c_[ref,nominal,abs(nominal-ref)],delimiter=',',header='reference,pulse_estimate,abs_error',comments='')
    # SPICE source approximates the exact smooth drive with 128 PWL segments.
    text=Path('compact-modular.cir').read_text()
    vals=['Ihit 0 out PWL(0 0']+['+ %.12g %.12g'%(.32*j/128/(2*np.pi*1000),1.e-3*np.sin(j*np.pi/128)**2) for j in range(1,129)]
    vals[-1]='+ %.12g 0)'%(.32/(2*np.pi*1000))
    Path('smooth.cir').write_text(text.replace('Ihit 0 out PULSE(0 1m 1u 1n 1n 100n 1)','\n'.join(vals)))
    with open('short-noise.csv','w',newline='') as f:
        w=csv.writer(f);w.writerow(['component_fraction','noise_over_peak','all_four_no_extras','trials'])
        for tol in (0,.001,.005):
            rng=np.random.default_rng(405548)
            amps=np.array([0,1e-5,5e-5,1e-4,.0005])
            ok=np.zeros(len(amps),int)
            for _ in range(200):
                dev=lambda a:a*rng.uniform(1-tol,1+tol,np.shape(a))
                # Normalize by perturbed load resistance to return to a unit load.
                r,l,c=map(dev,p);load=dev(1)
                signal=smooth((r/load,l/load,c*load))
                noise=rng.normal(size=len(y))*max(abs(signal))
                for k,amp in enumerate(amps):
                    vals=rates(signal+amp*noise)
                    ok[k]+=int(len(vals)==4 and max(abs(vals-ref))<=.05)
            for a,n in zip(amps,ok):w.writerow([tol,a,n,200])
if __name__=='__main__':main()
