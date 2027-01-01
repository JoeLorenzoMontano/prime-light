"""Exploratory source plus 120-degree measurement. Score only after detection."""
from detector import D, PI, SCHEMES, samples, field, mixes, readout, np, csv, Path
from functools import lru_cache
from time import monotonic
import argparse

GRID, SCHEME = 'A', 'original'
K, W = SCHEMES[SCHEME]
TAPS = (1., 2., .5, K, 1/K)
BIAS = .01

# tag, bad cosine modes, offset in radians, second gain error, extra sine n=1
CASES = [
    ('fold12', (1, 2), 0., 0., 0.),
    ('fold3', (3,), 0., 0., 0.),
    ('fold6', (1, 2), 1e-6, 0., 0.),
    ('fold5', (1, 2), 1e-5, 0., 0.),
    ('fold4', (1, 2), 1e-4, 0., 0.),
    ('foldgain', (1, 2), 0., 1e-4, 0.),
    ('foldsine', (1, 2), 0., 0., .01),
]


@lru_cache(maxsize=5)
def traces(angle):
    # field() subtracts the constant spatial mode. Normalize the time by 3^2
    # so the surviving multiples of three have the original signal's time scale.
    return np.stack([field(samples(GRID)-np.log(3*k), angle) for k in TAPS])


def capture(angle, modes, sine):
    y = traces(angle).copy()
    t = PI*np.exp(2*samples(GRID)[None, :])/(3*np.array(TAPS)[:, None])**2
    for n in modes:
        y += 2*BIAS*np.cos(angle*n)*np.exp(-D*n*n*t)
    if sine:
        y += 2*sine*np.sin(angle)*np.exp(-D*t)
    return y


def detect_fold(out, tag, modes, offset, gain, sine):
    start = monotonic()
    one = capture(0., modes, sine)
    two = capture(2*PI/3+offset, modes, sine)
    raw = (one+2*(1+gain)*two)/3
    info = []
    name = tag+'_'+SCHEME
    for i, signal in enumerate(mixes(raw,K,W), 1):
        roots, bad, reject = readout(samples(GRID), GRID, signal)
        np.savetxt(out/(name+'_'+str(i)+'.csv'), np.c_[roots.real, roots.imag],
                   delimiter=',', header='real,height', comments='', fmt='%.13f')
        info.append([i, len(roots), bad, reject])
    with (out/(name+'_run.csv')).open('w', newline='') as f:
        writer = csv.writer(f, lineterminator='\n')
        writer.writerow(['tag','scheme','grid','seed','gain','noise','kind','mode','probes','bias',
                         'mix','found','nonunit','unresolved'])
        for row in info:
            writer.writerow([tag, SCHEME, GRID, 0, gain, 0., 'folded', 12 if modes==(1,2) else 3,
                             2, BIAS, *row])
    print(name, info, round(monotonic()-start, 2), 's', flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('out', type=Path)
    parser.add_argument('cases', nargs='*')
    args = parser.parse_args()
    if set(args.cases)-{case[0] for case in CASES}:
        parser.error('Unknown case name')
    args.out.mkdir(exist_ok=True, parents=True)
    for case in CASES:
        if not args.cases or case[0] in args.cases:
            detect_fold(args.out, *case)
