from base import *
rows=read()
js=np.array([r[0] for r in rows],int)
c=np.array([r[4] for r in rows],int)
steps=np.array([r[1:4] for r in rows],int)
x=np.array([len(r[-1]) for r in rows],int)
hit=np.repeat(np.arange(len(x)),x)
rs=np.array([t for r in rows for t in r[-1]],int)
idx=np.r_[np.arange(len(x)),hit]
for order in (32,64,96):
    lam=rates(steps[idx],np.r_[c,rs],0,order)
    caps,labels=lam[:len(x)],lam[len(x):]
    first=labels[np.r_[True,np.diff(hit)!=0]]
    assert (labels<=caps[hit]+1e-12).all()
    u=-np.expm1(-caps)
    print(order, 'obs hits',x.sum(),'expected',caps.sum(),'coverage',(x>0).sum(),'expected',u.sum(),'time min/max',u.min(),u.max(),flush=True)
    for j in (18,19):
        filt=js==j
        print(j, 'obs hits',x[filt].sum(),'expected',caps[filt].sum(),'coverage',(x[filt]>0).sum(),'expected',u[filt].sum(),flush=True)
    np.savez(Path(__file__).with_name(f'curve{order}.npz'),caps=caps,labels=labels,first=first,js=js,x=x,hit=hit,rs=rs)
