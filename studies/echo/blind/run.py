"""Regenerate raw candidate files outside the repository, without references."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from detector import detect


def jobs():
    for scheme in ('original', 'golden'):
        yield 'clean', scheme, {}
        for i in range(8):
            yield 'gain'+str(i), scheme, dict(gain=1e-4,seed=9100+i)
        yield 'dense',scheme,dict(grid='B')
        yield 'stress',scheme,dict(gain=1e-3,seed=9108)
        for i in range(2):
            for kind in ('shared','taps'):
                yield kind+str(i),scheme,dict(noise=1e-5,gain=1e-4,kind=kind,seed=9200+i)
        yield 'sharedonly',scheme,dict(noise=1e-5,kind='shared',seed=9300)
        yield 'tapsonly',scheme,dict(noise=1e-5,kind='taps',seed=9300)
    for scheme in ('spread','ratio'):
        yield 'clean',scheme,{}
        yield 'gain0',scheme,dict(gain=1e-4)
    for n,d in [(1,1),(1,2),(2,1),(2,2),(2,3)]:
        yield f'm{n}p{d}','original',dict(mode=n,probes=d)


def run(job):
    out, tag, scheme, config = job
    detect(out,tag,scheme,**config)


if __name__=='__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('out', type=Path)
    p.add_argument('--workers',type=int,default=1)
    p.add_argument('--resume',action='store_true')
    p.add_argument('--select',nargs='*',help='Optional full case names such as clean_original')
    a = p.parse_args()
    queue = []
    for tag, scheme, config in jobs():
        name = tag+'_'+scheme
        if a.select and name not in a.select:
            continue
        if a.resume and (a.out/(name+'_run.csv')).exists():
            continue
        queue.append((a.out,tag,scheme,config))
    with ProcessPoolExecutor(max_workers=a.workers) as pool:
        list(pool.map(run,queue))
