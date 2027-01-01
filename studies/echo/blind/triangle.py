"""Exploratory comparison with two side detectors on a rigid support."""
from folded import capture, GRID, SCHEME, K, W, BIAS
from detector import PI, samples, mixes, readout, csv, np, Path
import argparse

CASES = [('tri6',1e-6,1e-6),('tri5',1e-5,1e-5),('tri4',1e-4,1e-4),
         ('split5',1e-5,-1e-5),('skew5',1e-5,9e-6)]


def triangle(out,tag,d1,d2):
    angles = [0., 2*PI/3+d1, 4*PI/3+d2]
    raw = sum(capture(angle,(1,2),0.) for angle in angles)/3.
    info = []
    for i,signal in enumerate(mixes(raw,K,W),1):
        z,bad,reject = readout(samples(GRID), GRID, signal)
        np.savetxt(out/f'{tag}_{SCHEME}_{i}.csv',np.c_[z.real,z.imag],
                   delimiter=',',header='real,height',comments='',fmt='%.13f')
        info.append([i,len(z),bad,reject])
    with (out/f'{tag}_{SCHEME}_run.csv').open('w',newline='') as f:
        w = csv.writer(f,lineterminator='\n')
        w.writerow(['tag','scheme','grid','seed','gain','noise','kind','mode','probes','bias',
                    'mix','found','nonunit','unresolved'])
        for row in info:
            w.writerow([tag,SCHEME,GRID,0,0.,0.,'triangle',12,3,BIAS,*row])
    print(tag,info,flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('out',type=Path)
    args=p.parse_args()
    args.out.mkdir(exist_ok=True,parents=True)
    for case in CASES:
        triangle(args.out,*case)
