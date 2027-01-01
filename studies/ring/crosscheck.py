"""Independent 30-digit Hurwitz zeta spot checks of the 60-site crossing archive.

Run next to phase.py. Positive heights test L(1/2+it,chi). Conjugating the
character tests the opposite direction since L(s,conj chi)=conj L(conj s,chi).
A centered bracket checks an actual sign change of the real, phase-corrected
function. No ring samples or Fourier transforms enter this calculation.
"""
import csv
from pathlib import Path
from mpmath import mp
from phase import complex_channels

ROOT = Path(__file__).resolve().parent
SOURCE = Path(complex_channels.__code__.co_filename).resolve().parent / 'phase_A.csv'


def oracle(w):
    q = len(w)
    a = int(w[-1].real < 0)
    entries = [(mp.mpf(r)/q, mp.mpc(complex(w[r % q])))
               for r in range(1,q+1) if w[r % q]]
    eps = mp.fsum(c*mp.expjpi(2*u) for u,c in entries) / ((1j**a)*mp.sqrt(q))
    assert abs(abs(eps)-1) < mp.mpf('1e-25')
    phase = mp.arg(eps)/2

    def evaluate(t):
        s = mp.mpc('0.5',t)
        values = [(c,mp.zeta(s,u)) for u,c in entries]
        direct = mp.fsum(c*h for c,h in values)*mp.power(q,-s)
        reversed_ = mp.fsum(mp.conj(c)*h for c,h in values)*mp.power(q,-s)
        # Divide out the modulus of the completed function's gamma factor.
        b = (s+a)/2
        rotation = mp.im(mp.loggamma(b)+b*mp.log(q/mp.pi))-phase
        z = mp.expj(rotation)*direct
        assert abs(z.imag) < mp.mpf('1e-20')
        return abs(direct),abs(reversed_),z.real
    return evaluate


def rows():
    mp.dps = 30
    step = mp.mpf('0.000001')
    channels = complex_channels()
    assert len(channels) == 16
    heights = {k:[] for k in channels}
    with SOURCE.open() as src:
        for row in csv.DictReader(src):
            heights[int(row['channel'])].append(row['height'])
    for k,w in channels.items():
        values = heights[k]
        evaluate = oracle(w)
        complex_ = bool(any(x.imag for x in w))
        for ix in (0,len(values)//2,len(values)-1):
            t = mp.mpf(values[ix])
            direct,reverse,_ = evaluate(t)
            assert direct < mp.mpf('1e-7')
            if complex_:
                assert reverse > mp.mpf('1e-5')
            left,right = evaluate(t-step)[2],evaluate(t+step)[2]
            assert left*right < 0
            yield dict(channel=k,conductor=len(w),complex=int(complex_),rank=ix+1,
                       height=values[ix],abs_L=mp.nstr(direct,12),
                       abs_L_conjugate_character=mp.nstr(reverse,12),
                       Z_minus_1e6th=mp.nstr(left,12),Z_plus_1e6th=mp.nstr(right,12),
                       direction='rising' if right>left else 'falling')


if __name__=='__main__':
    result = list(rows())
    assert len(result)==48 and sum(r['complex'] for r in result)==24
    with (ROOT/'crosscheck.csv').open('w',newline='') as out:
        f = csv.DictWriter(out,fieldnames=result[0],lineterminator='\n')
        f.writeheader()
        f.writerows(result)
    print('48 checked, max |L|',max(float(r['abs_L']) for r in result),
          'min opposite direction for complex channels',
          min(float(r['abs_L_conjugate_character']) for r in result if r['complex']))
