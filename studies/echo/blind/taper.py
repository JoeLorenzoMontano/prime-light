"""Exploratory check on changing the last 0.06 log units at either end."""
from run import run, argparse, Path, ProcessPoolExecutor


def jobs():
    for scheme in ('original','golden'):
        for i in range(8):
            yield f'smooth{i}',scheme,dict(gain=1e-4,seed=9100+i,smooth=True)
        yield 'smoothB',scheme,dict(gain=1e-4,seed=9100,grid='B',smooth=True)
        yield 'gainB',scheme,dict(gain=1e-4,seed=9100,grid='B')


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('out',type=Path)
    p.add_argument('--workers',type=int,default=1)
    a=p.parse_args()
    with ProcessPoolExecutor(max_workers=a.workers) as pool:
        list(pool.map(run,[(a.out,*item) for item in jobs()]))
