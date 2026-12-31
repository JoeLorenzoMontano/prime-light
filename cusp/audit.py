"""Re-read generated SPICE values. Check dynamics and ideal pulse extraction.
The preset is an exact impulse. SPICE netlists instead provide a short rectangular pulse.
This is an independent assembly check on the netlist values, not a SPICE engine.
"""
from network import *
def read(name):
    R={};L={};C={}
    for line in Path(name).read_text().splitlines():
        term=line.split()
        if term[0]=='Rload':load=float(term[3])
        elif term[0][0] in 'RLC':
            i=int(term[0][1:]);typ=term[0][0]
            assert term[1:3]=={'R':['out',f'a{i}'],'L':[f'a{i}',f'b{i}' if i else '0'],'C':[f'b{i}','0']}[typ]
            {'R':R,'L':L,'C':C}[typ][i]=float(term[3])
    assert len(R)==len(L)==len(C)+1
    # energy coordinates sqrt(L) i and v sqrt(C), in SI units
    n=len(R);r,l,c=[np.array(list(d.values())) for d in (R,L,C)]
    B=np.eye(n)[:,1:]/np.sqrt(c[None,:]*l[:,None])
    A=np.block([[np.zeros((n-1,n-1)),B.T],[-B,-(np.diag(r)+load)/np.sqrt(np.outer(l,l))]])
    scale=2*np.pi*1000
    z=poles(A)/scale
    print(name,'highest real part',max(z.real),'longer-lived modes',band(z).imag)
    return A/scale,l,load,z
if __name__=='__main__':
    read('compact-modular.cir')
    A,l,load,z=read('modular.cir')
    samples=np.loadtxt('voltage.csv',delimiter=',',skiprows=1)
    S=expm(A*.04)
    # Convert the physical current kick to dimensionless voltage units
    state=np.r_[np.zeros(len(l)-1),1/np.sqrt(l)]
    test=[]
    for k in range(len(samples)):
        test.append(-load/6283.185307179586*sum(state[len(l)-1:]/np.sqrt(l)))
        state=S@state
    print('Maximum normalized sample difference',max(abs(test-samples[:,1])))
    assert max(abs(test-samples[:,1]))<1e-7
    print('Peak late amplitude vs initial',20*np.log10(max(abs(samples[150:,1]))/abs(samples[0,1])))
    from bench import score,truth10
    truth=truth10()
    with open('noise.csv','w',newline='') as f:
        w=csv.writer(f);w.writerow(['noise_rms_relative_to_late_peak','trials','mean_matches','no_extras_all_matched'])
        for amp in [0,1e-7,1e-6,1e-5,1e-4,1e-3,.01]:
            trial=[];rng=np.random.default_rng(654)
            for _ in range(100):
                y=samples[:,1]+amp*max(abs(samples[150:,1]))*rng.normal(size=len(samples))
                trial.append(score(pencil(y),truth)[:2])
            w.writerow([amp,100,np.mean(np.array(trial)[:,0]),sum(int(r[1]) for r in trial)])
