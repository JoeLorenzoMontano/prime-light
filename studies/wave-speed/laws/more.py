"""Follow-up with four more training labels. Start locally from curved alternatives."""
from fit import *
def run(job):
    row,name=job
    t=np.loadtxt(root/'train12.txt')
    x=np.r_[row['heights'],row['law']]
    lower,upper=LIMITS.T
    stages=[]
    for g,n in [((6.,10,39,38,8),22),((6.,12,46,40,9),9)]:
        tries=[]
        def residual(c):
            r,k=evaluate(c,g,t)
            tries.append((np.mean(r*r)**.5,k,c.copy()))
            return r
        least_squares(residual,x,bounds=(lower,upper),x_scale='jac',max_nfev=n,ftol=1e-8,xtol=1e-10,diff_step=5.e-7)
        err,scale,x=min(tries,key=lambda r:r[0])
        stages.append(dict(**candidate(x,err,scale),calls=len(tries)))
    print('calibration',name,err,scale,x,flush=True)
    return dict(**stages[-1],seed=name,stages=stages)
if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('power',type=Path);ap.add_argument('family',type=Path);ap.add_argument('out',type=Path)
    a=ap.parse_args()
    a.out.mkdir(exist_ok=False)
    jobs=[(json.loads((a.power/'locked.json').read_text())[0],'power-start')]
    for sign in [-1,1]:
        sample=json.loads((a.family/('branch%d.json'%sign)).read_text())
        for j in [2,4]:
            jobs.append((sample[j],'q'+str(sample[j]['law'][1])))
    with ProcessPoolExecutor(max_workers=3) as pool:
        runs=list(pool.map(run,jobs))
    runs.sort(key=lambda r:r['objective'])
    (a.out/'locked.json').write_text(json.dumps(runs,indent=2))
