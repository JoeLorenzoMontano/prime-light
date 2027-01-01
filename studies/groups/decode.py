"""Infer a binary string from overlapping weighted totals. No anchors or prime labels."""
from spectral import np, WEIGHTS, Q, save
from generate import SETTINGS, FIRST
from pathlib import Path
import argparse,hashlib


def solve(series,half):
    # State numbers encode the last 2r bits, oldest in the most significant bit.
    d=2*(len(half)-1)
    weights=np.array(half[:0:-1]+half)
    states=np.arange(1<<d)
    base=((states[:,None] >> np.arange(d-1,-1,-1)) & 1) @ weights[:-1]
    assert weights[-1]==1
    # A rounded equation leaves at most one option for the newest bit.
    active=states.copy()
    for target in np.rint(series).astype(int):
        bit=target-base[active]
        ok=(bit==0)|(bit==1)
        active=((2*active[ok]+bit[ok]) & ((1<<d)-1))
        if not len(active):
            break
    # Separate least-squares path initialized with all states at the same cost.
    cost=np.zeros(len(states))
    parent=np.empty((len(series),len(states)),dtype=np.uint8)
    to=states//2
    bit=states&1
    halfsize=len(states)//2
    l=base[to]+bit
    r=base[to+halfsize]+bit
    for i,val in enumerate(series):
        cost0=cost[to]+(l-val)**2
        cost1=cost[to+halfsize]+(r-val)**2
        parent[i]=cost1<cost0
        cost=np.minimum(cost0,cost1)
    j=int(np.argmin(cost))
    out=np.zeros(len(series)+d,dtype=int)
    for i in range(len(series)-1,-1,-1):
        out[i+d]=j&1
        j=j//2+halfsize*int(parent[i,j])
    out[:d]=(j>>np.arange(d-1,-1,-1))&1
    return out,len(active),float(np.min(cost))


def reconstruct(n,est,half):
    r=len(half)-1
    bits=np.zeros(len(n),int)
    stats=[]
    for a in np.unique(n%Q):
        ids=np.flatnonzero(n%Q==a)
        assert np.all(np.diff(n[ids])==Q)
        raw=est[ids[r:-r]]
        z,num,cost=solve(raw,half)
        bits[ids]=z
        weights=half[:0:-1]+half
        check=np.convolve(z,weights,'valid')
        stats.append(dict(residue=int(a),slots=len(ids),equations=len(raw),solutions=num,
                          cost=cost,rounded_conflicts=int(sum(check!=np.rint(raw)))))
    return bits,stats


def decode(folder):
    records=[]
    for name in SETTINGS:
        src=np.genfromtxt(folder/(name+'.csv'),delimiter=',',names=True)
        n=src['n'].astype(int)
        assert n[0]>=FIRST
        results=[n]
        for column in ('estimate','grid_b','scrambled'):
            bits,stats=reconstruct(n,src[column],WEIGHTS[name])
            records.extend(dict(group=name,record=column,**r) for r in stats)
            results.append(bits)
            print(name,column,'unique',sum(t['solutions']==1 for t in stats),
                  'inconsistent',sum(t['solutions']==0 for t in stats),
                  'conflicts',sum(t['rounded_conflicts'] for t in stats),flush=True)
        results.extend([(src['point']>.5).astype(int),(src['hann']>.75).astype(int)])
        np.savetxt(folder/('bits_'+name+'.csv'),np.column_stack(results),delimiter=',',
                   header='n,path,grid_b,scrambled,point,hann',comments='',fmt='%d')
    save(folder/'paths.csv',records)
    (folder/'bits.sha256').write_text(''.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.name+'\n'
                                            for p in sorted(folder.glob('bits_*.csv'))))


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('out',type=Path)
    decode(p.parse_args().out)
