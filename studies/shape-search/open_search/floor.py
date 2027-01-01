"""Post-hoc robustness check on the estimator's floor with the noiseless recordings."""
from listen import np,listen,csv,json,Path,sys,BANDS
if __name__=='__main__':
    folder=Path(sys.argv[1] if len(sys.argv)>1 else 'results')
    s=json.loads((folder/'locked.json').read_text())[0]['stages'][-1]['scale']
    target=np.loadtxt(folder/'extension.csv',delimiter=',',skiprows=1,usecols=2)
    traces=list(csv.DictReader((folder/'trace.csv').open()))
    with (folder/'floor.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow('grid,floor,rank,band,count,test_rmse_hz'.split(','))
        for name in ['medium','wide','wider']:
            y=np.array([float(x['velocity']) for x in traces if x['grid']==name])
            for eps in 10.**np.arange(-10,-2):
                rank,z=listen(y,eps)
                for band,n in zip(BANDS,[14,30]):
                    if name=='medium' and band>31: continue
                    a=np.array([x.imag*s for x in z if x.imag<band])
                    row=[name,eps,rank,band,len(a),np.mean((a[8:]-target[8:n])**2)**.5 if len(a)==n else None]
                    w.writerow(row)
