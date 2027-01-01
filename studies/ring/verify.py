"""Check both numerical grids, previous geometry, independent samples and readout tables."""
from evaluate import *
from forecast import neighbors
from summarize import summary
import hashlib,subprocess
def table(name):
    with (ROOT/(name+'.csv')).open() as f:return list(csv.DictReader(f))
def audit():
    assert hashlib.sha256((ROOT/'forecast.csv').read_bytes()).hexdigest()==(ROOT/'forecast.sha256').read_text().split()[0]
    benchmark={1:'shared',-3:'triangle_only',-4:'square_only',12:'p12',8:'p8',-8:'m8',24:'p24',-24:'m24'}
    n=candidates()
    assert len(n)==7999 and sum(n<=10000)==2665
    y=np.loadtxt(ROOT/'same_band.csv',delimiter=',',skiprows=1)
    assert np.array_equal(y[:,0],n)
    for m,pre,ch,count,col in [(24,'heights',channels(),11476,1),(60,'phase',complex_channels(),24793,2)]:
        a,b=[load(pre+'_'+g) for g in GRIDS]
        assert sum(map(len,a.values()))==count
        assert max(max(abs(a[k]-b[k])) for k in ch)<1e-8
        if m==24:
            for k,name in benchmark.items():
                grid=np.loadtxt(ROOT.parent/'lattice'/'spectra'/(name+'_A.csv'),skiprows=1)
                assert max(abs(grid-a[k]))<1e-8
        units=np.array([j for j in range(m) if math.gcd(j,m)==1])
        s=np.array([w[units%len(w)] for w in ch.values()])
        assert np.allclose(s.conj().T@s,np.eye(len(s))*len(s))
        sample=np.where((n%239==1)|np.isin(n,[10151,10091,10211,4153,419,421,5639,8093]))[0]
        assert max(abs(readout(ch,b,n[sample])-y[sample,col]))<1e-7
        rows=[x for x in table('transfer') if int(x['sites'])==m]
        assert len(rows)==23 and sum(int(x['match']) for x in rows)==(22 if m==24 else 23)
        assert all(int(x['predicted'])==neighbors(m,int(x['limit']))[-1]['first'] for x in rows)
        assert stats(n,y[:,col])['first']==int(rows[-1]['actual'])
        if '--full' in sys.argv:
            sig=signals(ch,'A',m)
            for k,(w,_) in sig.items():
                t=roots(response(w,len(ch[k]),'A'),'A')
                assert max(abs(t-a[k]))<1e-7
            from transfer import scores
            out=scores(ch,b,candidates(14000))
            tx=candidates(14000)
            assert all(tx[((v>.75)!=truth(14000)[tx])][0]==int(row['actual']) for row,v in zip(rows,out.T,strict=True))
    oracle=table('crosscheck')
    assert len(oracle)==48
    assert all(float(r['abs_L'])<1e-8 and float(r['Z_minus_1e6th'])*float(r['Z_plus_1e6th'])<0 for r in oracle)
    assert min(float(r['abs_L_conjugate_character']) for r in oracle if int(r['complex']))>.13
    assert max(float(r['shifted_relative_error']) for r in table('heat/response'))<1e-9
    equal=np.loadtxt(ROOT/'equal_count.csv',skiprows=1,delimiter=',')
    assert np.array_equal(equal[:,0],n) and np.array_equal(equal[:,3],y[:,2])
    prime=np.array([all(i%j for j in range(2,math.isqrt(i)+1)) for i in map(int,n)])
    for r in table('budget'):
        v=equal[:,{'ordinary':1,'ring24':2,'ring60':3}[r['method']]]
        err=(v>.75)!=prime
        assert int(r['tones'])==24793 and n[err][0]==int(r['first'])
        for cap in (5000,10000,15000,20000,30000):
            assert sum(err&(n<=cap))==int(r[f'errors_{cap}'])
    for name in ['probe','corners']:
        subprocess.run([sys.executable,'-B',name+'.py','--check'],cwd=ROOT/'routing',check=True)
    for m in [24,60]:
        noise=table('noise'+str(m))
        assert len(noise)==57
        assert all(int(r['detected'])==int(r['matched'])+int(r['unmatched_observed']) for r in noise)
    assert len(table('taper'))==26
    for r,b in zip(summary(),table('noise_summary'),strict=True):
        assert all(str(v)==b[k] for k,v in r.items())
    from view import source
    assert source()==(ROOT/'data.js').read_text()
    fresh=table('repeat')
    assert [int(r['seed']) for r in fresh]==list(range(9001,9013))
    assert sum(int(r['raw_errors_10000']) for r in fresh)==137
    assert sum(int(r['faded_errors_10000']) for r in fresh)==2
    assert all(int(r['faded_errors_10000'])<int(r['raw_errors_10000']) for r in fresh)
    if '--full' in sys.argv:
        import repeat
        repeat.setup(60)
        r=repeat.repeat(9001)
        assert all(int(v)==int(fresh[0][k]) for k,v in r.items())
    print('Verified both ring scans, height comparisons, forecast, equal-count table and noise summaries.')
if __name__=='__main__':audit()
