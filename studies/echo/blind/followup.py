"""Fresh draws for the separate, post hoc filter-distance test."""
from run import run, argparse, Path, ProcessPoolExecutor


def jobs():
    for kind in ('shared','taps'):
        for i in range(4):
            yield f'new{kind}{i}','original',dict(noise=1e-4,gain=1e-4,kind=kind,seed=11700+i)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('out',type=Path)
    p.add_argument('--workers',type=int,default=1)
    a=p.parse_args()
    with ProcessPoolExecutor(max_workers=a.workers) as pool:
        list(pool.map(run,[(a.out,*item) for item in jobs()]))
