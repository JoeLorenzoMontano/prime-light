"""Single and ordered-pair flag budgets on nested meshes of the same raw trace."""
from collections import defaultdict
from fractions import Fraction as Q
from math import ceil, exp, log
from pathlib import Path
import sys

RES = 512
FORMS = [(1,-1),(1,1)] + [(m,r) for m in (5,25) for r in (-3,-1,1,3)]


def bin_index(v, p):
    # The log is only a proposed index. Certify it by integer comparisons.
    assert p > 997 and v % p == 0 and p*p <= v < p**3
    j = min(RES, max(1, ceil(RES*(6*log(p)/log(v)-2))))
    # A small interval of scaled integers suffices for most comparisons.
    def le(k):
        # Compare p^(6*RES) <= v^(2*RES+k) by repeated squaring with rounding.
        def power(x, n):
            lo, hi, e = x, x, 0
            for bit in bin(n)[3:]:
                lo, hi, e = lo*lo, hi*hi, 2*e
                if bit == '1':
                    lo, hi = lo*x, hi*x
                shift = max(0, hi.bit_length()-72)
                lo, hi, e = lo >> shift, ((hi-1) >> shift)+1, e+shift
            return lo, hi, e
        a,b,s = power(p,6*RES)
        c,d,t = power(v,2*RES+k)
        s,t = s-min(s,t),t-min(s,t)
        if b << s <= c << t:
            return True
        if a << s > d << t:
            return False
        return p**(6*RES) <= v**(2*RES+k)
    while not le(j):
        j += 1
    while le(j-1):
        j -= 1
    assert 1 <= j <= RES
    return j


def extract(path, base):
    steps, counts = {}, {}
    for line, witness in zip((base/'stages.txt').read_text().splitlines(),
                             (base/'witnesses.txt').read_text().splitlines(), strict=True):
        h,*stages = map(int, line.split())
        steps[h] = tuple(map(int, witness.split()[:2]))
        counts[h] = stages
    data = {h: [] for h in steps}
    with open(path) as stream:
        for line in stream:
            h,a,*tail = map(int,line.split())
            if not tail:
                continue
            b,*ps = tail
            c,d = steps[h]
            assert c*c+3*d*d == h and len(ps)==10
            marks = sorted(bin_index((m*a-3*r*d)**2+3*(m*b+r*c)**2,p)
                           for p,(m,r) in zip(ps,FORMS) if p)
            data[h].append(marks)
    for h, rows in data.items():
        assert counts[h] == [sum(not l or l[0] > i*RES//8 for l in rows) for i in range(9)]
    return data


def stats(data, n):
    width = RES//n
    totals = [[[0]*4 for _ in range(n)] for _ in range(2)]
    for rows in data.values():
        drops = defaultdict(list)
        for marks in rows:
            if marks:
                k = (marks[0]-1)//width
                drops[k].append(sum(p <= (k+1)*width for p in marks))
        m = len(rows)
        for i in range(n):
            z = drops.get(i, ())
            y, f, f2 = m-len(z), sum(z), sum(b*b for b in z)
            q = (f2-f)//2
            for bucket, vals in zip(totals, [
                    (m,y,f,q),
                    (m*(m-1),y*(y-1),2*(m-1)*f,2*(m-1)*q+f*f-f2)]):
                for j,x in enumerate(vals):
                    bucket[i][j] += x
            m = y
    return totals


def report(n, r, stages):
    m0 = m = stages[0][0]
    B = max(f for x,y,f,q in stages)
    prod, H, w, upper = Q(1), 0, Q(m0), Q(m0)
    for x,y,f,q in stages:
        assert m==x and x-f<=y<=min(x,x-f+q) and f<=10*r*(x-y)
        m = y
        keep = Q(x,x+f) if x else Q(1)
        H += f/x if x else 0
        prod *= keep
        w = (w+f)*keep-f
        upper = upper*keep+q
    floor = (m0+B)*prod-B
    assert floor<=w<=m<=upper
    print(n, r, m0, m, B, sum(q for x,y,f,q in stages),
          *(f'{float(v):.5f}' for v in (H,m0*exp(-H),floor,w,upper)))


if __name__ == '__main__':
    assert __debug__
    data = extract(sys.argv[1], Path(sys.argv[2] if len(sys.argv)>2 else '.'))
    print('bins r initial final max_flags total_flag_pairs H exp_estimate global_floor weighted_floor upper')
    for n in (8,32,128,512):
        for r, stages in enumerate(stats(data,n),1):
            report(n,r,stages)
