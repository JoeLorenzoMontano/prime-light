"""Compare completed FEM estimates with the separate Legendre solver."""
from verify_law import np,Path,csv,json,HERE
import importlib.util,sys,argparse
sys.dont_write_bytecode=True

def compare(root,source,out,kinds):
    spec=importlib.util.spec_from_file_location('search_guide',root/'guide.py')
    guide=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(guide)
    with source.open() as f:
        rows=list(csv.DictReader(f))
    settings=(6.,18,68,44,10)
    with out.open('w',newline='') as f:
        writer=csv.writer(f)
        writer.writerow('family,seed,mode,split,target_hz,nodal_hz,legendre_hz,nodal_minus_target_hz,legendre_minus_target_hz,nodal_minus_legendre_hz,nodal_decay,legendre_decay'.split(','))
        for name in kinds:
            params=(dict(seed='control',heights=None,scale=1000.,law=[1.,0.,0.]) if name=='circle' else
                    json.loads((root/name/'locked.json').read_text())[0])
            seed=str(params['seed'])
            data=[r for r in rows if r['seed']==seed and r['degree']=='7' and r['target_hz']]
            if len(data)!=14:raise ValueError('Missing fine results for '+name)
            z=guide.select(guide.spectrum(params['heights'],settings,params['law']))[:14]
            g=z.imag*params['scale']
            h=np.array([float(r['hz']) for r in data])
            target=np.array([float(r['target_hz']) for r in data])
            for i,row in enumerate(data):
                writer.writerow([name,seed,i+1,'train' if i<8 else 'test',target[i],h[i],g[i],
                                 h[i]-target[i],g[i]-target[i],h[i]-g[i],row['decay'],-z[i].real])
            print(name,seed,settings)
            for label,sl in [('train',slice(0,8)),('test',slice(8,14))]:
                error=(h-target)[sl]
                diff=(h-g)[sl]
                print(label,'RMSE',np.mean(error**2)**.5,'max',abs(error).max(),
                      'max nodal vs Legendre',abs(diff).max())
if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--root',type=Path,default=HERE.parent/'laws')
    ap.add_argument('--source',type=Path,default=HERE/'verification.csv')
    ap.add_argument('--out',type=Path,default=HERE/'comparison.csv')
    ap.add_argument('--families',nargs='+',default=['circle','power','flex'])
    args=ap.parse_args()
    compare(args.root,args.source,args.out,args.families)
