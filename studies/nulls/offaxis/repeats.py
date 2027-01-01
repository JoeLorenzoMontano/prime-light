"""Fresh simulated phase errors on the same chamber, keeping all fit settings fixed."""
from infer import HERE,np,recover,agree,nearest,csv
from score import expected,TOL

def main():
    phases=np.loadtxt(HERE/'angles.txt')
    records=[]
    for seed in range(85000,85012):
        x=phases+1.e-3*np.random.default_rng(seed).normal(size=len(phases))
        a=recover(x,.25,7,20)
        b=recover(x,.25,6.5,18)
        ok,_=agree(a,b)
        records.append((seed,a,a[ok]))
    target=expected()
    with (HERE/'repeats.csv').open('w',newline='') as f:
        log=csv.writer(f,lineterminator='\n')
        log.writerow(['seed','selection','reported','matched','extra','missed'])
        for seed,a,k in records:
            for tag,v in [('raw',a),('agreement',k)]:
                d,j=nearest(target,v)
                matched=sum(d<=TOL)
                assert len(set(j[d<=TOL]))==matched
                log.writerow([seed,tag,len(v),matched,len(v)-matched,len(target)-matched])

if __name__=='__main__':
    main()
