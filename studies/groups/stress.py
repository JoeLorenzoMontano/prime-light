"""Exploratory replay from the earlier blind detector. Takes full simulated scan outputs."""
from ordinary import spectral_only,save,np,ROOT,Path,argparse
from concurrent.futures import ProcessPoolExecutor


def cases():
    return ['clean','m1p1','m1p2','m2p1','m2p2','m2p3','fold5','tri5','split5','skew5'] + [
        f'{kind}{i}' for kind in ('newshared','newtaps') for i in range(4)]


def compute(job):
    folder,tag=job
    from sys import path
    path.insert(0,str(ROOT.parent/'echo'/'blind'))
    from distance import variants
    from score import positions
    from grade import sieve
    p=sieve(5000)
    a,b=[positions(folder/(tag+'_original_'+str(i)+'.csv')) for i in (1,2)]
    out=[]
    for rule,z in variants(a,b).items():
        if rule!='guarded_single' and not (rule=='paired' and tag.startswith('new')):
            continue
        early,base,signals=spectral_only(z.imag)
        for name,x,est,num,bits in signals:
            wrong=bits!=p[x]
            out.append(dict(case=tag,rule=rule,group=name,heights=len(z),early_errors=int(sum((base>.75)!=p[early])),
                            solutions=num,errors=int(sum(wrong)),first=int(x[wrong][0]) if wrong.any() else 0))
    print(tag,[(r['group'],r['errors']) for r in out],flush=True)
    return out


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('folder',type=Path)
    parser.add_argument('--workers',type=int,default=1)
    parser.add_argument('--out',type=Path,default=ROOT/'stress.csv')
    a=parser.parse_args()
    with ProcessPoolExecutor(max_workers=a.workers) as pool:
        out=[row for rows in pool.map(compute,[(a.folder,k) for k in cases()]) for row in rows]
    save(a.out,out)
