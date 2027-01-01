"""Verify the archived comparisons and run local physics checks, without repeating training."""
from pathlib import Path
import csv, os, json, subprocess, sys
for key in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):os.environ[key]='1'
import numpy as np
root=Path(__file__).resolve().parent
O=root/'open_search'
R=O/'results'
def read(f):
    with (root/f).open() as fp:return list(csv.DictReader(fp))
def load(f):return json.loads((root/f).read_text())
def rms(a):return np.mean(a**2)**.5
def col(t,k,**where):return np.array([float(r[k]) for r in t if all(r[a]==str(b) for a,b in where.items())])
def check():
    src=col(read('cusp/extended.csv'),'reference')[:14]*500
    assert np.allclose(np.r_[np.loadtxt(O/'train.txt'),np.loadtxt(O/'test.txt')],src,rtol=0,atol=1.e-7)
    assert np.allclose(np.loadtxt(root/'drums/heights.csv',skiprows=1)*500,src,rtol=0,atol=1.e-7)
    x=read(R/'extension.csv')
    assert len(x)==30
    assert max(abs(col(x,'target_hz')[:14]-src))<1.e-7
    assert max(abs(col(x,'exact_arc_error_hz')))<1.e-5
    assert max(abs(col(x,'grid_shift_hz')))<1.e-5
    a=load(R/'locked.json')
    assert a[0]['seed']==1032 and len(a)==12
    assert a==sorted(a,key=lambda m:m['stages'][-1]['train_rmse'])
    files=[np.loadtxt(R/('seed-%s.csv'%s['seed']),delimiter=',',skiprows=1) for s in a]
    assert sum(len(f) for f in files)==14679
    assert len(np.unique(np.vstack(files)[:,4:],axis=0))==14456
    scores=load(R/'scores.json')
    assert sum(r['max_wall_distance']<1.e-4 for r in scores['starts'])==11
    scrambled=read('open_search/scrambled/compare.csv')
    assert len(scrambled)==12 and min(col(scrambled,'arc_distance'))>.05
    for row in load(O/'scrambled/locked.json'):
        assert np.allclose(np.diff(src[:8])[row['order']],np.diff(row['target_hz']))
    h=col(read(R/'predictions.csv'),'prediction_hz',seed=1032,resolution='high')
    v=col(read(R/'predictions.csv'),'prediction_hz',seed=1032,resolution='include_weak')
    q=col(read('crosscheck/verification.csv'),'hz',seed=1032,degree=7)[:14]
    assert len(h)==len(q)==14 and max(abs(q-h))<.000029
    assert abs(rms(v[8:]-src[8:])-5757.47725)<.001
    e=col(x,'predicted_hz')-col(x,'target_hz')
    np.testing.assert_allclose([rms(e[:8]),rms(e[8:14]),rms(e[14:]),rms(e[8:]),max(abs(e[8:]))],[.040497,.141107,.189198,.177380,.321185],atol=.000001)
    for file,k,m,fit,test in [('volume/predictions.csv','model','43202',50.05,3171.02),('drums/results/frequencies.csv','shape','drum_1',693.83,3305.11)]:
        a=col(read(file),'predicted_hz',**{k:m})-src
        assert abs(rms(a[:8])-fit)<.005 and abs(rms(a[8:])-test)<.005
    assert load('drums/control/metrics.json')['models']['drum_1']['test_rmse_hz']<.001
    assert len(read('volume/screen.csv'))==8192 and load('drums/results/frozen.json')['unique']==5417
    b=read(R/'microphone.csv')
    for name,score in [('wide',2.2278),('wider',1.88519)]:
        z=col(b,'count',grid=name,upper_imag=51,noise='0.0001')
        assert len(z)==16 and np.all(z==30)
        assert abs(np.median(col(b,'test_rmse_hz',grid=name,upper_imag=51,noise='0.0001'))-score)<.001
        assert max(col(b,'count',grid=name,upper_imag=51,noise='0.001'))<30
        assert min(col(b,'count',grid=name,upper_imag=51,noise='0'))>30
    a=col(read(R/'tolerance.csv'),'test_rmse_hz',max_wall_offset='0.001')
    assert len(a)==32 and abs(np.median(a)-9.53133)<.001
    print('Archived frequencies, independent solver, shapes, shuffles, sensitivity and recordings agree.',flush=True)
def run(folder,*args):subprocess.run([sys.executable,*args],cwd=root/folder,check=True)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Run without -O')
    check()
    for path,mod in [('volume','test_solver'),('crosscheck','test_nodal'),('open_search/visibility','test_port')]:
        run(path,'-m','unittest','-v',mod)
    run('drums','planar.py','check')
    print('PASS')
