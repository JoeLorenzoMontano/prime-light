"""Exploratory follow-up designed after the first gain runs. Fresh seeded draws."""
import argparse
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
from detector import detect


def jobs():
    # Noise 10x that of the initial readout tests, balanced across noise models.
    for scheme in ('original','golden'):
        for i in range(4):
            for kind in ('shared','taps'):
                yield f'high{kind}{i}', scheme, dict(noise=1e-4,gain=1e-4,kind=kind,seed=10400+i)
    for scheme in ('ratio','spread'):
        for i in range(1,8):
            yield 'gain'+str(i),scheme,dict(gain=1e-4,seed=9100+i)


def execute(job):
    out,tag,scheme,config=job
    detect(out,tag,scheme,**config)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('out', type=Path)
    p.add_argument('--workers',type=int,default=1)
    a=p.parse_args()
    with ProcessPoolExecutor(max_workers=a.workers) as pool:
        list(pool.map(execute,[(a.out,*item) for item in jobs()]))
