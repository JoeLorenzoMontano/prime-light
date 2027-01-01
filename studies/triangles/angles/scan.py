"""Successive split-prime angles. Offline, deterministic, no fitting outside the first range."""
import argparse
import csv
import importlib.util
import json
import math
from pathlib import Path
import numpy as np

BASE=Path(__file__).resolve().parent
WINDOWS=[12_000_000,60_000_000,120_000_000,240_000_000]
K=12
NSEED=20261231
STRIP=.03
LIMIT=576
SHELLS=sorted({(3*u*u+v*v)//4 for u in range(-8,9) for v in range(-14,15)
               if (u-v)%2==0 and 0<3*u*u+v*v<=192})


def coordinates(n):
    """Index odd integers 6r+1 and record one representative per norm."""
    odd=np.ones((n+1)//2,dtype=bool)
    odd[0]=False
    for v in range(3,math.isqrt(n)+1,2):
        if odd[v//2]:
            odd[v*v//2::v]=False
    prime=odd[::3].copy()
    del odd
    a=np.zeros(len(prime),np.int16)
    b=np.zeros_like(a)
    assert n<=240_000_000
    # Randomize B order to break ties among composite representations.
    rng=np.random.default_rng(NSEED)
    for y in rng.permutation(np.arange(1,math.isqrt(n//3)+1)).tolist():
        top=math.isqrt(n-3*y*y)
        x=np.arange(-top+(1+3*(y%2)+top)%6,top+1,6,dtype=np.int64)
        idx=(x*x+3*y*y)//6
        assert not np.any(prime[idx] & (b[idx]!=0))
        a[idx]=x
        b[idx]=y
    assert np.all(b[prime]!=0)
    return prime,a,b


def check_trace(prime,a,top):
    spec=importlib.util.spec_from_file_location('wave_counts',BASE.parent/'trace'/'trace.py')
    module=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    exact=module.exact_trace(top//6)
    pos=np.flatnonzero(prime[:len(exact)])
    assert np.array_equal(exact[pos],2*a[pos].astype(np.int64))
    print('Prior signed trace matches',len(pos),flush=True)


def samples(n,edges):
    prime,a,b=coordinates(n)
    check_trace(prime,a,edges[0])
    for stage,(lo,hi) in enumerate(zip(edges,edges[1:])):
        start,end=lo//6,hi//6
        rng=np.random.default_rng(NSEED+stage+1)
        here=prime[start:end]
        idx=start+np.flatnonzero(here)
        pool=np.flatnonzero((~here)&(b[start:end]!=0))
        alt=start+np.sort(rng.choice(pool,len(idx),replace=False))
        for kind,ix in [('prime',idx),('composite',alt)]:
            p=6*ix+1
            x=a[ix].astype(np.int64)
            y=b[ix].astype(np.int64)
            assert np.all(x*x+3*y*y==p) and np.all(x%3==1) and np.all(y>0)
            assert np.all(np.diff(p)>0) and p[0]>lo and p[-1]<=hi
            theta=np.arctan2(math.sqrt(3)*y,x)
            yield stage,kind,p,x,y,theta
            if kind=='prime':
                perm=np.arange(len(theta))
                for j in range(0,len(theta),4096):
                    rng.shuffle(perm[j:j+4096])
                yield stage,'shuffle',p,None,None,theta[perm]


def counts(x,y,n):
    t=1+np.bincount(x*n+y,minlength=(x.max()+1)*n).reshape(-1,n)
    return t/t.sum(axis=1,keepdims=True)


def fit(p,t):
    s=(t*K/np.pi).astype(np.int64)
    i,j=s[:-1],s[1:]
    freq=1+np.bincount(j,minlength=K)
    r=p[:-1]%35
    g=(np.diff(p)==6).astype(np.int64)
    # Pad residue table for residues or cells absent in smaller tests.
    def gap_table(a,size):
        m=1+np.bincount(a*2+g,minlength=size*2).reshape(size,2)
        return m/m.sum(axis=1,keepdims=True)
    return freq/freq.sum(),counts(i,j,K),gap_table(r,35),gap_table(r*K+i,35*K)


def dec(y):
    return round(float(y),11)


def coarse(p,t,model):
    freq,cond,gap,gapsector=model
    s=(t*K/np.pi).astype(np.int64)
    i,j=s[:-1],s[1:]
    r=p[:-1]%35
    g=(np.diff(p)==6).astype(np.int64)
    gain=np.log2(cond[i,j]/freq[j])
    g_gain=np.log2(gapsector[r*K+i,g]/gap[r,g])
    block=[dec(y.mean()) for y in np.array_split(gain,24)]
    u=np.cos(t)
    mat=np.bincount(i*K+j,minlength=K*K).reshape(K,K)
    stats=dict(pairs=len(i),corr=dec(np.corrcoef(u[:-1],u[1:])[0,1]),
               same=dec(np.mean(i==j)),accuracy=dec(np.mean(cond.argmax(1)[i]==j)),
               baseline_accuracy=dec(np.mean(j==freq.argmax())),bits_vs_marginal=dec(gain.mean()),
               bits_vs_uniform=dec(np.log2(K*cond[i,j]).mean()),
               blocks_won=sum(v>0 for v in block),gap6=int(g.sum()),gap6_bits_vs_residue=dec(g_gain.mean()))
    return stats,mat.tolist(),block


def width(p,t,z):
    """Exact angular length in [0,pi] satisfying 4p sin²(delta/2) < z."""
    h=2*np.arcsin(np.sqrt(z/(4*p)))
    return np.minimum(t,h)+np.minimum(np.pi-t,h)


def fine(p,x,y,t,quick):
    # Use only starting radius and angle to define the predictive density.
    totals=np.zeros(4)
    forbidden=tiny=near=fail=long=0
    gap_max=0
    hist=np.zeros(49,dtype=np.int64)
    expo=[None]*5
    first_short=first_candidates=0
    for j in range(0,len(p)-1,180000):
        s=slice(j,min(j+180000,len(p)-1))
        e=slice(s.start+1,s.stop+1)
        pp,qq=p[s],p[e]
        gap=qq-pp
        long+=int((gap>600).sum())
        gap_max=max(gap_max,int(gap.max()))
        d=t[e]-t[s]
        z=4*pp*np.sin(d/2)**2
        w=width(pp,t[s],LIMIT)
        out=w.copy()
        for h in SHELLS:
            out-=width(pp,t[s],12*h)-width(pp,t[s],12*h-STRIP)
        frac=out/np.pi
        assert np.all((frac>=0)&(frac<1))
        near_mask=z<LIMIT
        small=z[near_mask]
        bad=np.ones(len(small),bool)
        for h in SHELLS:
            bad&=(small<12*h-STRIP)|(small>12*h)
        near+=len(small)
        forbidden+=int(bad.sum())
        tiny+=int((small<9).sum())
        fail+=int((bad & (gap[near_mask]<=600)).sum())
        score=np.log2(.01+.99/(1-frac))
        score[np.flatnonzero(near_mask)[bad]]=math.log2(.01)
        totals+=np.array([frac.sum(),w.sum()/np.pi,width(pp,t[s],9).sum()/np.pi,score.sum()])
        if x is None:
            continue
        a,b=x[s],y[s]
        u,v=x[e]-a,y[e]-b
        r=u*u+3*v*v
        assert np.all(r%12==0) and np.all(r>=12)
        h=r//12
        assert np.all(h%3!=2)
        assert np.all(np.isin(h[h<=48],SHELLS))
        g=gap//6
        assert np.allclose((r-(np.sqrt(qq)-np.sqrt(pp))**2)*np.sqrt(pp/qq),z,rtol=0,atol=2e-6)
        if not quick:
            assert not np.any(bad & (gap[near_mask]<=600))
        hist+=np.bincount(h[h<=48],minlength=49)
        m=np.minimum(2*b,np.abs(np.abs(a)-b))
        short=(g-2<=0)|((g-2)**2*3<pp)
        prediction=(np.abs(g-2)==m)
        assert np.all(prediction[short & (h==1)])
        if s.start==0:
            expo[0]=[int(vv) for vv in (pp[0],a[0],b[0],qq[0],x[e][0],y[e][0])]
        for k,l in enumerate([1,3,4,7],1):
            if expo[k] is None:
                where=np.flatnonzero(h==l)
                if len(where):
                    i=where[0]
                    expo[k]=[int(vv[i]) for vv in (pp,a,b,qq,x[e],y[e])]
        first_short+=int(((h==1)&short).sum())
        first_candidates+=int((prediction&short).sum())
    stats=dict(max_gap=gap_max,over600=long,near=near,near_uniform=dec(totals[1]),
               below9=tiny,below9_uniform=dec(totals[2]),
               excluded=forbidden,excluded_uniform=dec(totals[0]),excluded_short=fail,
               fine_bits_vs_uniform=dec(totals[3]/(len(p)-1)),
               H1=hist[1].item() if x is not None else '',
               H1_short=first_short if x is not None else '',
               H1_rule_hits=first_candidates if x is not None else '')
    return stats,hist.tolist(),expo


def run(quick):
    edges=WINDOWS if not quick else [120000,600000,1200000,2400000]
    rows=[]
    details={}
    models={}
    for stage,kind,p,a,b,t in samples(edges[-1],edges):
        key=['train','test','repeat'][stage]+'_'+kind
        # For the transfer controls, fit their own baseline in the training
        # window. In particular, prime residue exclusions do not transfer
        # to the composite population. The fine-angle law has no fit.
        if stage==0:
            models[kind]=fit(p,t)
        head,mat,blocks=coarse(p,t,models[kind])
        stats,hist,examples=fine(p,a,b,t,quick)
        if kind=='prime':
            assert stats['H1_short']==stats['H1_rule_hits']
            if not quick:
                assert stats['H1']==stats['H1_short']
        rows.append(dict(sample=key,**head,**stats))
        details[key]=dict(transition=mat,blocks=blocks,hist=hist,examples=examples)
        print(key,head['pairs'],'coarse bits',head['bits_vs_marginal'],'gap6 bits',head['gap6_bits_vs_residue'],
              'near',stats['near'],'excluded',stats['excluded'],'uniform',round(stats['excluded_uniform']),
              'H1',stats['H1'],'fine bits',stats['fine_bits_vs_uniform'],flush=True)
    return rows,details


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--quick',action='store_true')
    parser.add_argument('--write',action='store_true')
    args=parser.parse_args()
    if not __debug__:
        raise RuntimeError("Run without -O")
    rows,details=run(args.quick)
    if args.quick:
        return
    out=BASE/'summary.csv'
    data=BASE/'details.json'
    if args.write:
        with out.open('w',newline='') as f:
            w=csv.DictWriter(f,rows[0],lineterminator='\n')
            w.writeheader()
            w.writerows(rows)
        data.write_text(json.dumps(details,indent=1)+'\n')
    else:
        with out.open() as f:
            assert list(csv.DictReader(f))==[{k:str(v) for k,v in row.items()} for row in rows]
        assert json.loads(data.read_text())==details
        print('All archived transitions, shells, controls and scores agree.')


if __name__=='__main__':
    main()
