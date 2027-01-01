"""Shuffle only the seven training spacings, pairing each scramble with a real search seed."""
import evolve
from evolve import np,Path,ProcessPoolExecutor,json,argparse
def shuffle(arg):
    seed,out=arg
    saved=evolve.Y.copy()
    rng=np.random.default_rng(624800+seed)
    ix=rng.permutation(7)
    evolve.Y=saved[0]+np.r_[0.,np.cumsum(np.diff(saved)[ix])]
    try:
        res=evolve.run((seed,out,64,16))
        res.update(order=ix.tolist(),target_hz=evolve.Y.tolist())
        return res
    finally:
        evolve.Y=saved
if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--workers',type=int,default=4)
    parser.add_argument('--out',default='new_scramble')
    a=parser.parse_args()
    folder=Path(a.out);folder.mkdir(exist_ok=False)
    with ProcessPoolExecutor(max_workers=a.workers) as pool:
        res=list(pool.map(shuffle,[(1021+i,a.out) for i in range(12)]))
    (folder/'locked.json').write_text(json.dumps(res,indent=2))
