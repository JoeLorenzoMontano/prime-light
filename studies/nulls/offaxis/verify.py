"""Archive checks with one independent analytic continuation sanity check."""
from score import HERE,result,expected,score,np,csv,sources
from infer import recover,agree,nearest

def main():
    p=np.loadtxt(HERE/'angles.txt')
    assert p.shape==(4001,) and np.all(np.abs(p)<=np.pi)
    assert np.allclose(abs(np.exp(1j*p)),1,atol=1e-14)
    a,kept=result('fine')
    target=expected()
    assert len(kept)==len(target)==640
    assert np.max(abs(kept-target))<2.e-8
    assert np.max(abs(kept.imag+.5))<2.e-8
    poles,flag=np.loadtxt(HERE/'pole_check.csv',skiprows=1,delimiter=',').T
    assert len(poles)==len(a)
    assert min(poles[flag==1])>.25 and max(poles[flag==0])<1.e-8
    z,w=result('injected')
    assert len(w)==656 and max(nearest(sources(),w)[0])<1e-5
    # The no-target fit should also work for an all-pass test with *unequal* depths.
    t=np.arange(4001)/4
    v=sources()
    angles=np.angle(np.prod((t[:,None]-v)/(t[:,None]-v.conj()),axis=1))
    aa=recover(angles,.25,7,7)
    bb=recover(angles,.25,6.5,6)
    pick,_=agree(aa,bb)
    assert max(nearest(v,aa[pick])[0])<1e-5
    with (HERE/'summary.csv').open() as f:
        rows=list(csv.DictReader(f))
    check=score()
    assert len(check)==len(rows)==12
    for row,test in zip(rows,check):
        for key,x in row.items():
            if key in ('test','selection'):assert x==test[key]
            else:assert np.isclose(float(x),test[key],rtol=1e-8,atol=1e-12)
    with (HERE/'repeats.csv').open() as f:
        trials=list(csv.DictReader(f))
    for choice in ('raw','agreement'):
        group=[r for r in trials if r['selection']==choice]
        assert len(group)==12 and len({row['seed'] for row in group})==12
        for r in group:
            assert int(r['reported'])==int(r['matched'])+int(r['extra'])
            assert len(target)==int(r['matched'])+int(r['missed'])
        a,b,c=[sum(int(r[k]) for r in group) for k in ('reported','matched','extra')]
        print(choice, b,'matched,',c,'extra, recall',b/(12*len(target)),'precision',b/a)
    print('Off-axis archive checks passed')

if __name__=='__main__':
    main()
