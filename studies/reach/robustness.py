"""Integer audit of every competing binary path under bounded changes to totals."""
import numpy as np

S=10**8
INF=1<<60


def competitor(y, bits, w, epsilon):
    """Minimize the worst-case excess squared cost of every DIFFERENT path.

    y and epsilon are scaled integers. The returned difference is scaled by S.
    A positive result proves strict optimality for the entire measurement box.
    """
    m=len(w)-1
    assert len(bits)==len(y)+m and m<=14 and len(y)<=300
    assert m>=1 and w[-1]==1 and w==w[::-1]
    assert sum(w)<=720 and min(w)>=0 and max(abs(y))<=800*S and 0<=epsilon<=2*S
    assert set(bits).issubset({0,1})
    states=np.arange(1<<m,dtype=np.int64)
    prefix=((states[:,None]>>np.arange(m-1,-1,-1))&1)@w[:-1]
    target=np.convolve(bits,w,'valid')
    code=int(bits[:m]@(1<<np.arange(m-1,-1,-1)))
    # For each suffix state, keep only paths that have already diverged.
    cost=np.zeros(len(states),dtype=np.int64)
    cost[code]=INF
    lo=states//2
    hi=lo+len(states)//2
    sums=(prefix[lo]+(states&1),prefix[hi]+(states&1))
    def delta(diff,residual):
        return diff*(diff*S+residual)-2*epsilon*abs(diff)
    for i,a in enumerate(target):
        residual=2*(a*S-y[i])
        left=cost[lo]+delta(sums[0]-a,residual)
        right=cost[hi]+delta(sums[1]-a,residual)
        cost=np.minimum(left,right)
        b=bits[m+i]
        code=(2*code+b) % len(states)
        # Extend the equal prefix with the opposite bit for its first mismatch.
        cost[code^1]=min(cost[code^1],delta(1-2*b,residual))
    return int(min(cost))


def brute_check():
    """Compare the dynamic program to a literal enumeration on small words."""
    from itertools import product
    rng=np.random.default_rng(2049)
    for w in [[1,2,1],[1,3,4,3,1],[1,3,5,6,5,3,1]]:
        for n in [len(w),len(w)+2]:
            words=np.array(list(product((0,1),repeat=n)))
            totals=np.array([np.convolve(row,w,'valid') for row in words])
            for index in [0,1,len(words)//3,len(words)-1]:
                b=words[index]
                y=totals[index]*S+rng.integers(-S,S,size=totals.shape[1])
                e=9261777
                costs=(totals*S-y)
                # Enumerate all other binary paths directly.
                d=totals-totals[index]
                gap=((costs+costs[index])*d-2*e*abs(d)).sum(axis=1)
                assert min(np.delete(gap,index))==competitor(y,b,w,e)


def verify(folder,full=True):
    from math import gcd,isqrt
    import csv,hashlib
    plan=(folder/'plan.md').read_text().encode()
    assert hashlib.sha256(plan).hexdigest()==(folder/'plan.sha256').read_text().split()[0]
    brute_check()
    w=[1,5,15,33,58,85,106,114,106,85,58,33,15,5,1]
    assert list(np.convolve([1,4,10,19,29,37,40,37,29,19,10,4,1],[1,1,1]))==w
    e=9261777
    with (folder/'records.csv').open() as f:
        rows=list(csv.DictReader(f))
    residues=[k for k in range(60) if gcd(k,60)==1]
    assert [(r['grid'],int(r['residue'])) for r in rows]==[(g,a) for g in 'AB' for a in residues]
    with (folder/'results.csv').open() as f:
        results=list(csv.DictReader(f))
    with (folder/'blocks.csv').open() as f:
        blocks=list(csv.DictReader(f))
    assert len(results)==10 and len(blocks)==60
    for grid in 'AB':
        gaps=[]
        total_primes=0
        bad=[]
        for row in rows:
            if row['grid']!=grid:
                continue
            a=int(row['residue'])
            n=[60000+a+i*60 for i in range(300)]
            b=np.array([int(c) for c in row['bits']],dtype=np.int64)
            y=np.array(row['scaled_totals'].split(),dtype=np.int64)
            assert len(b)==300 and len(y)==286
            assert list(b)==[int(all(k%p for p in range(2,isqrt(k)+1))) for k in n]
            total_primes+=sum(b)
            true=np.convolve(b,w,'valid')
            bad.extend(k for k,v in zip(n[7:-7],abs(y-true*S)) if 2*v>=S)
            if full:
                gaps.append(competitor(y,b,w,e))
            if a==59:
                assert b[0]==0 and true[0]==213 and y[0]+e==213*S+S//2
                flip=b.copy()
                flip[0]=1
                assert np.array_equal(np.convolve(flip,w,'valid')-true,[1]+[0]*285)
        assert total_primes==1605 and len(bad)==450 and min(bad)==68807
        if full:
            assert min(gaps)==0
            # No two paths can have identical totals here. Check every path at epsilon 0.
            for row in rows:
                if row['grid']==grid:
                    b=np.array(list(row['bits']),dtype=np.int64)
                    y=np.array(row['scaled_totals'].split(),dtype=np.int64)
                    assert competitor(y,b,w,0)>0
        summaries=[row for row in results if row['grid']==grid]
        assert [s['method'] for s in summaries]==['point','forty','forty_shift','wide','wide_shift']
        assert [int(s['errors']) for s in summaries]==[1041,2,1,0,0]
        for s in summaries:
            sub=[block for block in blocks if block['grid']==grid and block['method']==s['method']]
            assert len(sub)==6
            for field in ('slots','primes','totals','bad_totals','errors'):
                assert sum(int(t[field]) for t in sub)==int(s[field])
        print(grid,'verified 4,800 labels, 1,605 primes and 450 rounding failures.')
    if full:
        print('Both grids have sharp perturbation radius 0.09261777 on the stored measurements.')


if __name__=='__main__':
    import argparse
    from pathlib import Path
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--quick',action='store_true',help='Skip the large competing-path audit')
    if not __debug__:
        raise RuntimeError('Run with assertions enabled')
    verify(Path(__file__).resolve().parent,not parser.parse_args().quick)
