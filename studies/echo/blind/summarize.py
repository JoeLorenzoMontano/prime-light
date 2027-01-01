"""Threshold sensitivity after seeing the initial gain runs. Score tolerance stays fixed."""
from score import ROOT, rows, save, positions, select, nearest, TOL
from pathlib import Path
import argparse
import numpy as np

STEPS = [1,3,10,20,25,30,40,50,75,100,150,200,300,500,750,1000,1500,2000,2500,3000,5000,10000]
SCHEMES = ['original','spread','ratio','golden']


def cases():
    for scheme in SCHEMES:
        for i in range(8):
            yield 'gain',f'gain{i}_{scheme}',scheme
        if scheme in ('original','golden'):
            for kind in ('highshared','hightaps'):
                for i in range(4):
                    yield kind,f'{kind}{i}_{scheme}',scheme


def run(folder):
    reference=.5+1j*np.loadtxt(ROOT/'reference.csv',skiprows=1,delimiter=',')
    table, gaps = [], []
    for category,name,scheme in cases():
        a,b = [positions(folder/(name+'_'+i+'.csv')) for i in '12']
        first, distance, mutual = select(a,b,np.inf)
        d,idx = nearest(first,reference)
        within = d<TOL
        # No reference can qualify twice in the data used for this sweep.
        assert len(np.unique(idx[within]))==sum(within)
        edge = (first.real<.1)|(first.real>.9)
        assert not np.any(edge&within)
        for cutoff in STEPS:
            keep = mutual & (distance<cutoff/1e6)
            table.append(dict(group=category,case=name,scheme=scheme,millionths=cutoff,
                              matched=int(sum(keep & within)),edge=int(sum(keep & edge)),
                              displaced=int(sum(keep & ~within & ~edge))))
        ok = within & mutual
        false = edge & mutual
        gaps.append(dict(group=category,case=name,scheme=scheme,
                         max_correct_gap=max(distance[ok],default=''),
                         min_edge_gap=min(distance[false],default=''),
                         unpaired_correct=int(sum(within & ~mutual))))
    save(folder/'sweep.csv',table)
    save(folder/'gaps.csv',gaps)


def compare(folder):
    data=rows(folder/'sweep.csv')
    for group in ('gain','highshared','hightaps'):
        for scheme in SCHEMES:
            sub=[r for r in data if r['group']==group and r['scheme']==scheme]
            if not sub:
                continue
            print(group,scheme)
            for threshold in (30,1000):
                part = [r for r in sub if int(r['millionths'])==threshold]
                a,b,c=[sum(int(r[k]) for r in part) for k in ('matched','edge','displaced')]
                print(' ',threshold,'matched',a,'missed',len(part)*6147-a,'edge',b,'other',c)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('out',type=Path)
    folder=p.parse_args().out
    run(folder)
    compare(folder)
